import SwiftUI
import PencilKit

private enum Panel: Int, Identifiable {
    case hints, success, recap, notes
    var id: Int { rawValue }
}

struct PlayView: View {
    let book: Book
    let puzzle: Puzzle
    @State private var game: GameState
    @State private var panel: Panel?
    @State private var feedback = ""
    @State private var success = false
    @State private var secondHint = false
    @State private var showScene = true

    init(book: Book, puzzle: Puzzle) {
        self.book = book
        self.puzzle = puzzle
        _game = State(initialValue: puzzle.restore(book.saved(puzzle.id)))
    }

    var body: some View {
        GeometryReader { geo in
            let wide = geo.size.width >= 600
            VStack(spacing: 0) {
                HStack(spacing: 9) {
                    RoundButton(title: "Volver al índice", icon: "chevron.left") { book.path = [] }
                    VStack(alignment: .leading,spacing: 2) {
                        Text("PUZLE  \(puzzle.number)").font(.caption.bold()).tracking(1.3).foregroundStyle(Color.gold)
                        Text("Nivel \(puzzle.level+1) · \(puzzle.kind.name)").font(.caption).foregroundStyle(Color.dim)
                    }
                    Spacer()
                    RoundButton(title: "Bloc de notas",icon: "pencil.and.scribble") { panel = .notes }
                    RoundButton(title: "Pistas",icon: "lightbulb",tint:.gold) { panel = .hints }
                }.padding(.horizontal,16).padding(.vertical,7)
                if wide {
                    HStack(alignment: .top,spacing: 0) {
                        ScrollView { prompt(height: geo.size.height, wide: true).padding(20) }.frame(width: geo.size.width * 0.43)
                        Divider()
                        ScrollView { controls.padding(18) }
                    }
                } else {
                    ScrollView {
                        VStack(spacing: 19) {
                            prompt(height: geo.size.height, wide: false)
                            controls
                        }.padding(.horizontal,18).padding(.vertical,12)
                    }
                }
                bottom
            }.frame(maxWidth: 1050).frame(maxWidth: .infinity)
        }
        .background(Color.ink.ignoresSafeArea()).foregroundStyle(Color.paper)
        .toolbar(.hidden, for: .navigationBar)
        .sheet(item: $panel) { item in
            Group {
                if item == .notes { Notes(puzzle: puzzle) }
                else if item == .hints { details(item).presentationDetents([.medium,.large]) }
                else { details(item) }
            }
            .foregroundStyle(Color.paper).presentationBackground(Color.panel)
            .presentationDragIndicator(.visible)
        }
        .sensoryFeedback(.success, trigger: success) { _, value in value }
        .sensoryFeedback(.warning, trigger: feedback) { _, value in !value.isEmpty }
    }

    private func prompt(height: CGFloat, wide: Bool) -> some View {
        let illustrated = showScene && (puzzle.kind == .number || puzzle.kind == .choice || wide) && height > 560
        let imageHeight = max(78, min(145, (height - 520) * 0.46))
        return VStack(alignment: .leading,spacing: 10) {
            if illustrated {
                if puzzle.id == 1 {
                    Color.panel.frame(height: imageHeight)
                        .overlay { Image("Bahia").resizable().scaledToFill() }
                        .clipShape(RoundedRectangle(cornerRadius: 18))
                        .accessibilityHidden(true)
                } else {
                    Emblem(symbol: puzzle.symbol).frame(height: imageHeight)
                }
            }
            HStack(spacing: 12) {
                if !illustrated { Image(systemName: puzzle.symbol).font(.title2).foregroundStyle(Color.gold) }
                Text(puzzle.title).font(.system(.title, design:.serif, weight:.bold))
            }
            HStack {
                Button {
                    withAnimation(.easeInOut(duration: 0.2)) { showScene.toggle() }
                } label: {
                    Label("El misterio", systemImage: showScene ? "chevron.up" : "chevron.down")
                        .frame(minHeight: 36).contentShape(Rectangle())
                }.foregroundStyle(Color.gold)
                    .accessibilityValue(showScene ? "Expandido" : "Contraído")
                Spacer()
                if book.finished.contains(puzzle.id) {
                    Button { panel = .recap } label: {
                        Label("Leer desenlace",systemImage:"book.closed").frame(minHeight: 36)
                    }.foregroundStyle(Color.sea)
                }
            }.font(.subheadline.bold())
            if showScene {
                Text(puzzle.scene).font(.system(.body,design:.serif)).lineSpacing(4)
                    .padding(.leading,13)
                    .overlay(alignment:.leading) { Capsule().fill(Color.gold.opacity(0.65)).frame(width:2) }
            }
            Text(puzzle.question).font(.body).lineSpacing(4).textSelection(.enabled)
        }.fixedSize(horizontal: false,vertical:true).frame(maxWidth:.infinity,alignment:.leading)
    }

    private var controls: some View {
        BoardView(p: puzzle, game: game) { i in
            feedback = ""
            if !game.play(i,on:puzzle) {
                feedback = puzzle.limit == game.moves.count ? "Sin movimientos. Deshaz o reinicia." : "Movimiento no permitido."
            } else {
                book.save(game,id:puzzle.id)
            }
        }.frame(maxWidth: 460).frame(maxWidth: .infinity)
    }

    private var bottom: some View {
        VStack(spacing: 8) {
            if !feedback.isEmpty {
                Text(feedback).font(.subheadline.bold()).foregroundStyle(Color.coral).multilineTextAlignment(.center)
            }
            HStack(spacing: 10) {
                RoundButton(title: "Reiniciar",icon:"arrow.counterclockwise") {
                    game = puzzle.start()
                    feedback = ""
                    book.save(game,id:puzzle.id)
                }
                RoundButton(title: "Deshacer",icon:"arrow.uturn.backward") {
                    game.undo(puzzle)
                    feedback = ""
                    book.save(game,id:puzzle.id)
                }.disabled(game.moves.isEmpty).opacity(game.moves.isEmpty ? 0.45 : 1)
                Spacer()
                Button {
                    if game.solved(puzzle) {
                        feedback = ""
                        success = true
                        book.complete(puzzle.id)
                        panel = .success
                    } else {
                        feedback = "Aún no encaja. Inténtalo otra vez."
                    }
                } label: {
                    Label("Comprobar",systemImage:"checkmark")
                }.buttonStyle(GoldButton())
            }
        }.padding(.horizontal,17).padding(.vertical,9)
            .background(Color.ink.shadow(.drop(color:.black.opacity(0.23),radius:10)))
    }

    private func details(_ item: Panel) -> some View {
        let won = item == .success || item == .recap
        return ScrollView {
            VStack(alignment:.leading,spacing:18) {
                HStack {
                    Image(systemName:won ? "checkmark.seal.fill" : "lightbulb.fill")
                        .foregroundStyle(won ? Color.sea : Color.gold).font(.largeTitle)
                    Text(won ? "Caso resuelto" : "Primera pista").font(.system(.title,design:.serif,weight:.bold))
                    Spacer()
                    Button { panel = nil } label: {
                        Image(systemName:"xmark.circle.fill").font(.title).foregroundStyle(Color.dim).frame(width:44,height:44)
                    }.accessibilityLabel("Cerrar")
                }
                if won {
                    Text(puzzle.ending).font(.system(.title3,design:.serif)).lineSpacing(5)
                    Divider()
                    Text("La solución").font(.headline).foregroundStyle(Color.gold)
                    Text(puzzle.explanation).lineSpacing(4)
                } else {
                    Text(puzzle.hints[0]).lineSpacing(4)
                }
                if item == .recap {
                    Button("Volver al puzle") { panel = nil }.buttonStyle(GoldButton())
                } else if won {
                    let done = book.finished.count == 100
                    if done { Text("Has resuelto los 100 puzles.").foregroundStyle(Color.sea).bold() }
                    Button {
                        panel = nil
                        if done { book.path = [] }
                        else { book.open(book.suggested.id) }
                    } label: {
                        Label(done ? "Volver al índice" : "Siguiente puzle",systemImage:done ? "list.bullet" : "arrow.right")
                    }.buttonStyle(GoldButton())
                } else if secondHint {
                    Text("Segunda pista").font(.headline).foregroundStyle(Color.gold)
                    Text(puzzle.hints[1]).lineSpacing(4)
                } else {
                    Button("Ver segunda pista") { secondHint = true }.buttonStyle(GoldButton())
                }
            }.frame(maxWidth:.infinity,alignment:.leading).padding(25)
        }
    }
}

private struct Notes: View {
    let puzzle: Puzzle
    @Environment(\.dismiss) private var dismiss
    @State private var canvas = PKCanvasView()

    var body: some View {
        VStack(spacing: 14) {
            HStack {
                Text("Bloc · \(puzzle.number)").font(.headline)
                Spacer()
                Button("Deshacer") { canvas.undoManager?.undo() }
                Button("Borrar") { canvas.drawing = PKDrawing() }
                Button("Listo") { dismiss() }.bold().foregroundStyle(Color.gold)
            }.frame(minHeight: 44)
            ScrollView { Text(puzzle.question).font(.callout).frame(maxWidth:.infinity,alignment:.leading) }
                .frame(maxHeight: 130)
            Paper(canvas:canvas, id:puzzle.id).clipShape(RoundedRectangle(cornerRadius: 16))
        }.padding(18)
    }
}

private struct Paper: UIViewRepresentable {
    let canvas: PKCanvasView
    let id: Int
    var url: URL { URL.documentsDirectory.appending(path:"Notas-\(id).drawing") }
    func makeUIView(context: Context) -> PKCanvasView {
        canvas.overrideUserInterfaceStyle = .light
        canvas.backgroundColor = UIColor(red:1,green:0.97,blue:0.88,alpha:1)
        canvas.drawingPolicy = .anyInput
        canvas.tool = PKInkingTool(.pen,color:.black,width:3)
        if let data = try? Data(contentsOf:url), let drawing = try? PKDrawing(data:data) {
            canvas.drawing = drawing
        }
        canvas.delegate = context.coordinator
        return canvas
    }
    func updateUIView(_ uiView: PKCanvasView, context: Context) {}
    func makeCoordinator() -> Saver { Saver(url:url) }
    final class Saver: NSObject, PKCanvasViewDelegate {
        let url: URL
        init(url: URL) { self.url = url }
        func canvasViewDrawingDidChange(_ canvasView: PKCanvasView) {
            try? canvasView.drawing.dataRepresentation().write(to:url,options:.atomic)
        }
    }
}

private struct Emblem: View {
    let symbol: String

    var body: some View {
        GeometryReader { geo in
            let radius = min(geo.size.height, geo.size.width) * 0.41
            ZStack {
                Canvas { context, size in
                    let center = CGPoint(x:size.width/2,y:size.height/2)
                    context.translateBy(x:center.x,y:center.y)
                    for i in 0..<72 {
                        let long = i.isMultiple(of:6)
                        var mark = Path()
                        mark.move(to:CGPoint(x:radius*0.9,y:0))
                        mark.addLine(to:CGPoint(x:radius * (long ? 1.07 : 0.97),y:0))
                        context.stroke(mark,with:.color(.gold.opacity(long ? 0.8 : 0.36)),lineWidth:1)
                        context.rotate(by:.degrees(5))
                    }
                    for side in [-1.0,1.0] {
                        var bar = Path()
                        bar.move(to:CGPoint(x:side*radius*1.1,y:0))
                        bar.addLine(to:CGPoint(x:side*size.width*0.46,y:0))
                        context.stroke(bar,with:.color(.gold.opacity(0.35)),lineWidth:1)
                        for i in 0..<5 {
                            let x = side * (radius*1.15 + (size.width*0.45-radius*1.15) * CGFloat(i)/4)
                            let y = radius * [0.0,0.42,-0.6,0.0,-0.27][i]
                            let s: CGFloat = i == 3 ? 5 : 2.5
                            var star = Path()
                            for j in 0..<8 {
                                let angle = Double(j)*Double.pi/4
                                let r = j.isMultiple(of:2) ? s : s*0.32
                                let point = CGPoint(x:x+r*cos(angle),y:y+r*sin(angle)*1.5)
                                if j == 0 { star.move(to:point) } else { star.addLine(to:point) }
                            }
                            context.fill(star,with:.color(.gold))
                        }
                    }
                }
                Circle().fill(RadialGradient(colors:[.tile,.panel],center:.center,startRadius:0,endRadius:radius))
                    .overlay(Circle().stroke(Color.gold.opacity(0.6),lineWidth:1))
                    .frame(width:radius*1.71,height:radius*1.71)
                Image(systemName:symbol).resizable().scaledToFit().symbolRenderingMode(.hierarchical)
                    .foregroundStyle(Color.gold).frame(width:radius,height:radius)
            }
        }.accessibilityHidden(true)
    }
}
