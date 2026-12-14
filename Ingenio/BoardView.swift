import SwiftUI

struct BoardView: View {
    let p: Puzzle
    let game: GameState
    let play: (Int) -> Void
    private var values: [Int] { game.values }
    private var n: Int { p.size }

    var body: some View {
        VStack(spacing: 14) {
            switch p.kind {
            case .number:
                Text(values.isEmpty ? "Tu respuesta" : values.map(String.init).joined())
                    .font(values.isEmpty ? .headline : .system(.title,design:.rounded,weight:.bold))
                    .foregroundStyle(values.isEmpty ? Color.dim : Color.gold)
                    .frame(maxWidth:.infinity,minHeight:52).background(Color.panel,in:RoundedRectangle(cornerRadius:15))
                keys(Array(1...9)+[0], columns: 5)
            case .choice:
                ForEach(p.options.indices,id:\.self) { i in
                    Button { play(i) } label: {
                        HStack {
                            Text(p.options[i]).font(.headline)
                            Spacer()
                            Image(systemName: values == [i] ? "checkmark.circle.fill" : "circle")
                        }.padding(.horizontal,18).frame(minHeight:52).contentShape(Rectangle())
                    }.surface(values == [i])
                }
            case .line:
                Text(values.isEmpty ? "Toca los nombres en orden" : values.map { p.options[$0] }.joined(separator:"  →  "))
                    .font(.headline).foregroundStyle(values.isEmpty ? Color.dim : Color.gold)
                    .multilineTextAlignment(.center).frame(minHeight:44)
                LazyVGrid(columns: Array(repeating:GridItem(.flexible()),count:3)) {
                    ForEach(p.options.indices,id:\.self) { i in
                        Button { play(i) } label: {
                            Text(p.options[i]).font(.headline).frame(maxWidth:.infinity,minHeight:49).contentShape(Rectangle())
                        }.surface(false).disabled(values.contains(i)).opacity(values.contains(i) ? 0.35 : 1)
                    }
                }
            case .coins:
                HStack {
                    Text("Fichas  \(values.count)/\(p.target[0])")
                    Spacer()
                    Text("Suma  \(values.reduce(0) { $0 + p.data[$1] })/\(p.target[1])")
                }.font(.headline.monospacedDigit()).foregroundStyle(Color.gold)
                keys(Array(p.data.indices),columns:p.data.count.isMultiple(of:3) ? 3 : 4)
            case .jars: jars
            case .code: code
            default:
                if let limit = p.limit { caption("Movimientos  ·  \(game.moves.count) / \(limit)") }
                if p.kind == .pegs { caption(game.source == nil ? "Selecciona una ficha" : "Elige dónde caer") }
                if p.kind == .queens { caption("Reinas  ·  \(values.count) / \(n)") }
                if p.kind == .trail { caption("Casillas  ·  \(values.count) / \(n*n-p.data.count)") }
                grid.frame(maxWidth: min(460, CGFloat(n*77+24)))
            }
        }
    }

    private func caption(_ text: String) -> some View {
        Text(text).font(.subheadline.bold().monospacedDigit()).foregroundStyle(Color.gold)
    }

    private func keys(_ items: [Int],columns: Int) -> some View {
        LazyVGrid(columns:Array(repeating:GridItem(.flexible()),count:columns),spacing:9) {
            ForEach(items,id:\.self) { i in
                let used = values.contains(i)
                Button { play(i) } label: {
                    Text(String(p.kind == .coins ? p.data[i] : i))
                        .font(.system(.title3,design:.rounded,weight:.semibold))
                        .frame(maxWidth:.infinity,minHeight:52).contentShape(Rectangle())
                }.surface(p.kind == .coins && used)
                    .disabled(p.kind == .code && used)
                    .opacity(p.kind == .code && used ? 0.3 : 1)
            }
        }
    }

    private var jars: some View {
        VStack(spacing:17) {
            caption(game.source == nil ? "Elige la jarra de origen" : "Elige la jarra de destino")
            HStack(alignment:.bottom, spacing:14) {
                ForEach(0..<3) { i in
                    let selected = game.source == i
                    Button { play(i) } label: {
                        VStack(spacing:10) {
                            Text("\(p.data[i]) L").font(.subheadline.bold()).foregroundStyle(Color.dim)
                            ZStack(alignment:.bottom) {
                                Rectangle().fill(Color.panel)
                                Rectangle().fill(LinearGradient(colors:[.sea,.teal],startPoint:.top,endPoint:.bottom))
                                    .frame(height:CGFloat(values[i])/CGFloat(p.data[i])*146)
                                Text("\(values[i]) L").font(.title3.bold())
                                    .foregroundStyle(Color.paper).padding(.horizontal,8).padding(.vertical,4)
                                    .background(Color.ink.opacity(0.85),in:Capsule()).padding(.bottom,10)
                            }.frame(height:146).clipShape(RoundedRectangle(cornerRadius:17))
                                .overlay(RoundedRectangle(cornerRadius:17).stroke(selected ? Color.gold : Color.dim,lineWidth:selected ? 3 : 1))
                            Text(["A","B","C"][i]).font(.headline).foregroundStyle(selected ? Color.gold : Color.paper)
                        }
                    }
                }
            }
        }
    }

    private var code: some View {
        VStack(spacing:12) {
            Grid(horizontalSpacing:21,verticalSpacing:6) {
                GridRow { Text("Intento"); Text("Bien"); Text("Fuera") }.font(.caption.bold()).foregroundStyle(Color.dim)
                ForEach(Array(stride(from:0,to:p.data.count,by:n+2)),id:\.self) { i in
                    GridRow {
                        Text(p.data[i..<i+n].map(String.init).joined(separator:"  "))
                        Text(String(p.data[i+n])).foregroundStyle(Color.sea)
                        Text(String(p.data[i+n+1])).foregroundStyle(Color.gold)
                    }.font(.body.bold().monospacedDigit())
                }
            }.padding(14).frame(maxWidth:.infinity).background(Color.panel,in:RoundedRectangle(cornerRadius:16))
            HStack {
                ForEach(0..<n,id:\.self) { i in
                    Text(i < values.count ? String(values[i]) : "–")
                        .font(.title2.bold()).foregroundStyle(Color.gold).frame(width:40,height:44)
                        .background(Color.tile,in:RoundedRectangle(cornerRadius:10))
                }
            }
            keys(Array(1...p.target[0]),columns:p.target[0] <= 6 ? p.target[0] : 5)
        }
    }

    private var grid: some View {
        let mosaic = p.kind == .mosaic
        let totals = mosaic ? game.sums(p) : []
        let slides = p.kind == .ice ? game.slides(p) : []
        let spacing: CGFloat = n > 5 ? 3 : 5
        return VStack(spacing:spacing) {
            HStack(spacing:spacing) {
                Color.clear.frame(width:15)
                ForEach(0..<n,id:\.self) { i in
                    Text(p.coordinate(i).prefix(1)).frame(maxWidth:.infinity)
                }
                if mosaic { Color.clear.frame(width:31) }
            }.frame(height:15)
            ForEach(0..<n,id:\.self) { row in
                HStack(spacing:spacing) {
                    Text(String(row+1)).frame(width:15)
                    ForEach(0..<n,id:\.self) { col in
                        let i = row*n+col
                        cell(i, slide:slides.contains(i))
                    }
                    if mosaic { total(row,totals).frame(width:31) }
                }
            }
            if mosaic {
                HStack(spacing:spacing) {
                    Color.clear.frame(width:15)
                    ForEach(0..<n,id:\.self) { col in total(n+col,totals).frame(maxWidth:.infinity) }
                    Color.clear.frame(width:31)
                }.frame(height:28)
            }
        }.font(.caption.bold()).foregroundStyle(Color.dim)
    }

    private func total(_ index: Int, _ sums: [Int]) -> some View {
        let goal = p.target[index]
        return Text(String(goal)).font(.callout.bold())
            .foregroundStyle(sums[index] == goal ? Color.sea : sums[index] > goal ? Color.coral : Color.gold)
            .accessibilityLabel("Objetivo \(goal), suma \(sums[index])")
    }

    private func cell(_ i: Int, slide: Bool) -> some View {
        let used = values.contains(i)
        let wall = [.ice,.trail,.queens].contains(p.kind) && p.data.contains(i)
        let lit = p.kind == .lights && values[i] == 1
        let marked = (p.kind == .mosaic || p.kind == .trail) && used
        let jump = p.kind == .pegs && game.source.map { game.jump(from:$0,to:i,on:p) } == true
        let fill: Color = wall ? .ink : (lit || game.source == i) ? .gold : marked ? .sea : .tile
        let shape = RoundedRectangle(cornerRadius: n >= 6 ? 7 : 12)
        return Button { play(i) } label: {
            shape.fill(fill).aspectRatio(1,contentMode:.fit)
                .overlay {
                    if wall {
                        Image(systemName:"xmark").foregroundStyle(Color.dim.opacity(0.6))
                    } else {
                        token(i,used:used,lit:lit,slide:slide,jump:jump)
                            .font(.system(size:n >= 7 ? 17 : 21,weight:.semibold,design:.rounded))
                            .foregroundStyle(lit || marked || game.source == i ? Color.ink : Color.paper)
                    }
                }
                .overlay(shape.stroke(slide || jump ? Color.sea : .clear,lineWidth:2))
                .contentShape(Rectangle())
        }.disabled(wall)
            .accessibilityLabel(p.coordinate(i))
            .accessibilityValue(wall ? "Bloqueada" : p.kind == .lights ? (lit ? "Encendida" : "Apagada") : used ? "Marcada" : "Libre")
    }

    @ViewBuilder private func token(_ i:Int,used:Bool,lit:Bool,slide:Bool,jump:Bool) -> some View {
        switch p.kind {
        case .lights: Image(systemName:lit ? "lightbulb.fill" : "lightbulb").opacity(lit ? 1 : 0.38)
        case .mosaic: Text(String(p.data[i]))
        case .queens:
            if used { Image(systemName:"crown.fill").foregroundStyle(Color.gold) }
            else if game.attacks(i,size:n) { Circle().fill(Color.dim.opacity(0.6)).frame(width:5,height:5) }
        case .trail:
            if let index = values.firstIndex(of:i) {
                if index == values.count-1 { Image(systemName:"circle.inset.filled") }
                else { Text(String(index+1)).font(.caption.bold()) }
            } else if i == p.target[1] { Image(systemName:"flag.fill").foregroundStyle(Color.gold) }
        case .ice:
            if i == values.last { Image(systemName:"snowflake").foregroundStyle(Color.sea) }
            else if i == p.target[1] { Image(systemName:"flag.fill").foregroundStyle(Color.gold) }
            else if slide { Image(systemName:"smallcircle.filled.circle").foregroundStyle(Color.sea) }
        case .pegs:
            if i == p.target[0] {
                Image(systemName:used ? "star.circle.fill" : "star").foregroundStyle(used ? Color.paper : Color.gold)
            } else if used { Image(systemName:"circle.fill") }
            else if jump { Image(systemName:"circle").foregroundStyle(Color.sea) }
        default: EmptyView()
        }
    }
}

private extension View {
    func surface(_ selected: Bool) -> some View {
        foregroundStyle(selected ? Color.ink : Color.paper)
            .background(selected ? Color.gold : Color.tile,in:RoundedRectangle(cornerRadius:14))
    }
}
