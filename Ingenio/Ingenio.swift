import SwiftUI

extension Color {
    static let ink = Color(red: 0.035, green: 0.093, blue: 0.13)
    static let panel = Color(red: 0.074, green: 0.158, blue: 0.20)
    static let tile = Color(red: 0.115, green: 0.216, blue: 0.26)
    static let gold = Color(red: 1, green: 0.81, blue: 0.49)
    static let paper = Color(red: 1, green: 0.96, blue: 0.87)
    static let sea = Color(red: 0.48, green: 0.87, blue: 0.79)
    static let dim = Color(red: 0.67, green: 0.76, blue: 0.78)
    static let coral = Color(red: 1, green: 0.59, blue: 0.47)
}

struct GoldButton: ButtonStyle {
    func makeBody(configuration: Configuration) -> some View {
        configuration.label.font(.headline).foregroundStyle(Color.ink)
            .padding(.horizontal, 20).frame(minHeight: 48)
            .background(Color.gold, in: Capsule())
            .scaleEffect(configuration.isPressed ? 0.96 : 1)
    }
}

struct RoundButton: View {
    let title: String
    let icon: String
    var tint: Color = .paper
    let action: () -> Void
    var body: some View {
        Button(action: action) {
            Image(systemName: icon).font(.system(size: 17, weight: .semibold))
                .foregroundStyle(tint).frame(width: 44, height: 44)
                .background(Color.panel, in: Circle())
        }.accessibilityLabel(title)
    }
}

@Observable final class Book {
    let puzzles: [Puzzle]
    private let defaults = UserDefaults.standard
    private(set) var finished: Set<Int>
    private(set) var last: Int
    var level: Int
    var path: [Int] = []

    init() {
        let url = Bundle.main.url(forResource: "Puzzles", withExtension: "json")!
        puzzles = try! JSONDecoder().decode([Puzzle].self, from: Data(contentsOf: url))
        finished = Set(UserDefaults.standard.array(forKey: "finished") as? [Int] ?? [])
        let saved = UserDefaults.standard.integer(forKey: "last")
        last = max(1,min(100,saved))
        level = (max(1,min(100,saved))-1)/10
    }

    var suggested: Puzzle {
        if !finished.contains(last) { return puzzles[last-1] }
        return puzzles.dropFirst(last).first { !finished.contains($0.id) }
            ?? puzzles.first { !finished.contains($0.id) } ?? puzzles[0]
    }

    func open(_ id: Int) {
        path = [id]
        level = (id-1)/10
        last = id
        defaults.set(id, forKey: "last")
    }

    func complete(_ id: Int) {
        finished.insert(id)
        defaults.set(Array(finished), forKey: "finished")
        defaults.removeObject(forKey: "moves.\(id)")
    }

    func saved(_ id: Int) -> [Int] { defaults.array(forKey: "moves.\(id)") as? [Int] ?? [] }
    func save(_ game: GameState, id: Int) {
        defaults.set(game.moves, forKey: "moves.\(id)")
    }
}

@main struct IngenioApp: App {
    @State private var book = Book()

    var body: some Scene {
        WindowGroup {
            NavigationStack(path: $book.path) {
                Library(book: book)
                    .navigationDestination(for: Int.self) { id in
                        PlayView(book: book, puzzle: book.puzzles[id-1]).id(id)
                    }
            }
            .preferredColorScheme(.dark)
            .tint(.gold)
            .buttonStyle(.plain)
        }
    }
}

struct Library: View {
    let book: Book
    let levels = ["Primeros pasos", "Curiosidad", "Observación", "Intuición", "Perspicacia",
                  "Estrategia", "Agudeza", "Ingenio", "Maestría", "Gran desafío"]
    var body: some View {
        GeometryReader { geo in
            let wide = geo.size.width >= 600
            ScrollView {
                VStack(spacing: 21) {
                    HStack {
                        Text("Ingenio").font(.system(size: 37, weight: .bold, design: .serif))
                        Spacer()
                        VStack(alignment: .trailing, spacing: 2) {
                            Text("\(book.finished.count) de 100").font(.headline)
                            Text("Resueltos").font(.caption).foregroundStyle(Color.dim)
                        }
                        ZStack {
                            Circle().stroke(Color.tile, lineWidth: 4)
                            Circle().trim(from: 0, to: Double(book.finished.count)/100)
                                .stroke(Color.sea, style: .init(lineWidth: 4, lineCap: .round)).rotationEffect(.degrees(-90))
                            Image(systemName: "sparkle").foregroundStyle(Color.gold)
                        }.frame(width: 40,height: 40).padding(.leading,4)
                    }
                    if wide {
                        HStack(alignment: .top, spacing: 26) {
                            VStack(spacing: 18) {
                                cover
                                LazyVGrid(columns: Array(repeating: GridItem(.flexible()), count: 2)) {
                                    ForEach(0..<10) { tab($0) }
                                }
                            }.frame(width: min(460,geo.size.width*0.43))
                            list
                        }
                    } else {
                        cover
                        ScrollViewReader { reader in
                            ScrollView(.horizontal) {
                                HStack(spacing: 8) { ForEach(0..<10) { tab($0).id($0) } }
                            }.scrollIndicators(.hidden)
                            .onAppear { reader.scrollTo(book.level, anchor: .center) }
                            .onChange(of: book.level) { _, value in
                                withAnimation { reader.scrollTo(value, anchor: .center) }
                            }
                        }
                        list
                    }
                }.frame(maxWidth: 1024).padding(.horizontal, 19).padding(.vertical, 16)
                    .frame(maxWidth:.infinity)
            }
        }
        .background(Color.ink.ignoresSafeArea()).foregroundStyle(Color.paper)
        .toolbar(.hidden, for: .navigationBar)
    }

    private var cover: some View {
        let p = book.suggested
        let allDone = book.finished.count == 100
        return Button { book.open(p.id) } label: {
            VStack(alignment: .leading, spacing: 9) {
                Text(allDone ? "100 DE 100" : "PUZLE   \(p.number)")
                    .font(.caption.bold()).tracking(1.7).foregroundStyle(Color.gold)
                Text(allDone ? "¡Colección completa!" : p.title)
                    .font(.system(size: 26, weight: .bold, design: .serif))
                    .fixedSize(horizontal: false, vertical: true)
                    .shadow(radius: 3)
                HStack(spacing: 10) {
                    Text(allDone ? "Repetir" : (book.finished.isEmpty && book.saved(p.id).isEmpty ? "Empezar" : "Continuar"))
                    Image(systemName: "arrow.right")
                }.font(.subheadline.bold()).padding(.horizontal, 17).frame(height: 43)
                    .background(Color.gold, in: Capsule()).foregroundStyle(Color.ink)
                    .padding(.top, 6)
            }.padding(.vertical,18).padding(.leading,20)
                .containerRelativeFrame(.horizontal) { width,_ in min(224, width * (width > 570 ? 0.235 : 0.51)) }
                .frame(maxWidth: .infinity, minHeight: 193, alignment: .leading)
                .background {
                    GeometryReader { g in
                        Image("Bahia").resizable().scaledToFill()
                            .frame(width: g.size.width,height: g.size.height,alignment:.trailing).clipped()
                        LinearGradient(colors: [.ink.opacity(0.94),.ink.opacity(0.64),.clear], startPoint: .leading, endPoint: .init(x: 0.77,y: 0.5))
                    }
                }
                .clipShape(RoundedRectangle(cornerRadius: 22))
                .overlay(RoundedRectangle(cornerRadius: 22).stroke(.white.opacity(0.12)))
        }
    }

    private func tab(_ i: Int) -> some View {
        let selected = i == book.level
        return Button { book.level = i } label: {
            Text("Nivel \(i+1)").font(.subheadline.bold()).lineLimit(1)
                .padding(.horizontal,16).frame(maxWidth:.infinity, minHeight:44)
                .foregroundStyle(selected ? Color.ink : Color.dim)
                .background(selected ? Color.gold : Color.panel,in: Capsule())
        }.accessibilityAddTraits(selected ? .isSelected : [])
    }

    private var list: some View {
        let first = book.level*10
        let section = book.puzzles[first..<first+10]
        let count = section.filter { book.finished.contains($0.id) }.count
        return VStack(spacing: 12) {
            HStack {
                Text(levels[book.level]).font(.system(.title2,design:.serif,weight:.bold))
                Spacer()
                Text("\(count) / 10").font(.subheadline.monospacedDigit()).foregroundStyle(Color.dim)
            }
            VStack(spacing: 0) {
                ForEach(section) { p in
                    let done = book.finished.contains(p.id)
                    Button { book.open(p.id) } label: {
                        HStack(spacing: 13) {
                            Image(systemName: p.symbol).font(.system(size: 19,weight:.medium))
                                .frame(width:44,height:44)
                                .foregroundStyle(done ? Color.sea : Color.gold)
                                .background(Color.tile,in: RoundedRectangle(cornerRadius: 14))
                            VStack(alignment: .leading, spacing: 4) {
                                Text("\(p.number)   ·   \(p.kind.name)").font(.caption.weight(.medium)).foregroundStyle(Color.dim)
                                Text(p.title).font(.headline)
                            }
                            Spacer()
                            Image(systemName: done ? "checkmark.circle.fill" : "chevron.right")
                                .font(done ? .title3 : .footnote.bold()).foregroundStyle(done ? Color.sea : Color.dim)
                        }.padding(.horizontal,15).padding(.vertical,13).contentShape(Rectangle())
                    }.accessibilityValue(done ? "Resuelto" : "Pendiente")
                    if p.id != first+10 { Divider().padding(.leading,72) }
                }
            }.background(Color.panel,in: RoundedRectangle(cornerRadius: 21))
        }
    }
}
