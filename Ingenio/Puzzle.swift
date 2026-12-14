import Foundation

enum Kind: String, Codable {
    case number, choice, lights, coins, line, trail, jars, code, mosaic, queens, ice, pegs

    var name: String {
        switch self {
        case .number: "Ingenio"
        case .choice: "Deducción"
        case .lights: "Luces"
        case .coins: "Sumas"
        case .line: "Orden"
        case .trail: "Recorrido"
        case .jars: "Trasvases"
        case .code: "Clave"
        case .mosaic: "Mosaico"
        case .queens: "Ajedrez"
        case .ice: "Deslizamiento"
        case .pegs: "Saltos"
        }
    }

    var paired: Bool { self == .jars || self == .pegs }
}

struct Puzzle: Decodable, Identifiable {
    let id: Int
    let title, symbol, question, explanation: String
    let scene, ending: String
    let hints, options: [String]
    let kind: Kind
    let size: Int
    let data, target, solution: [Int]

    var level: Int { (id - 1) / 10 }
    var number: String { String(format: "%03d", id) }
    var limit: Int? {
        switch kind {
        case .lights, .ice: target.last
        default: nil
        }
    }

    func coordinate(_ i: Int) -> String {
        String("ABCDEFGH".dropFirst(i % size).first!) + String(i / size + 1)
    }

    func adjacent(_ i: Int, _ j: Int) -> Bool {
        guard (0..<size*size).contains(j) else { return false }
        return abs(i/size - j/size) + abs(i%size - j%size) == 1
    }

    func start() -> GameState {
        var state = GameState()
        switch kind {
        case .lights, .pegs: state.values = data
        case .jars: state.values = [data[0], 0, 0]
        case .trail, .ice: state.values = [target[0]]
        default: break
        }
        return state
    }

    func restore(_ moves: [Int]) -> GameState {
        var state = start()
        for move in moves {
            guard state.play(move, on: self) else { return start() }
        }
        return state
    }
}

struct GameState {
    private(set) var moves: [Int] = []
    fileprivate(set) var values: [Int] = []
    private(set) var source: Int?

    func slides(_ p: Puzzle) -> [Int] {
        let start = values.last!
        return [-p.size, p.size, -1, 1].compactMap { step in
            var i = start
            while p.adjacent(i, i + step), !p.data.contains(i + step) { i += step }
            return i == start ? nil : i
        }
    }

    func attacks(_ i: Int, size n: Int) -> Bool {
        values.contains { j in
            let dx = abs(i%n - j%n), dy = abs(i/n - j/n)
            return i != j && (dx == 0 || dy == 0 || dx == dy)
        }
    }

    func jump(from: Int, to: Int, on p: Puzzle) -> Bool {
        let mid = (from + to) / 2
        return from != to && (from + to).isMultiple(of: 2)
            && p.adjacent(from, mid) && p.adjacent(mid, to)
            && values.contains(mid) && !values.contains(to)
    }

    func sums(_ p: Puzzle) -> [Int] {
        var result = [Int](repeating: 0, count: 2*p.size)
        for i in values {
            result[i/p.size] += p.data[i]
            result[p.size + i%p.size] += p.data[i]
        }
        return result
    }

    mutating func undo(_ p: Puzzle) {
        let count = p.kind.paired && source == nil ? 2 : 1
        self = p.restore(Array(moves.dropLast(count)))
    }

    @discardableResult
    mutating func play(_ i: Int, on p: Puzzle) -> Bool {
        guard i >= 0, moves.count < (p.limit ?? 10000) else { return false }
        let cell = i < p.size * p.size
        switch p.kind {
        case .number:
            guard i <= 9, values.count < 9 else { return false }
            if values == [0] { values = [] }
            values.append(i)
        case .choice:
            guard i < p.options.count else { return false }
            values = [i]
        case .code:
            guard (1...p.target[0]).contains(i), !values.contains(i), values.count < p.size else { return false }
            values.append(i)
        case .line:
            guard i < p.options.count, !values.contains(i) else { return false }
            values.append(i)
        case .lights:
            guard cell else { return false }
            for j in values.indices where i == j || p.adjacent(i,j) { values[j] ^= 1 }
        case .coins, .queens, .mosaic:
            guard p.kind == .coins ? i < p.data.count : cell else { return false }
            if let index = values.firstIndex(of: i) {
                values.remove(at: index)
            } else {
                if p.kind == .queens && (p.data.contains(i) || attacks(i, size: p.size)) { return false }
                if p.kind == .coins && values.count == p.target[0] { return false }
                values.append(i)
            }
        case .trail:
            guard cell, !p.data.contains(i), !values.contains(i), p.adjacent(values.last!,i),
                  values.last != p.target[1] else { return false }
            values.append(i)
        case .ice:
            guard slides(p).contains(i) else { return false }
            values.append(i)
        case .jars, .pegs:
            if let from = source {
                if i == from { undo(p); return true }
                if p.kind == .jars {
                    guard i < 3, values[i] < p.data[i] else { return false }
                    let amount = min(values[from], p.data[i] - values[i])
                    values[from] -= amount
                    values[i] += amount
                } else {
                    guard cell, jump(from: from, to: i, on: p) else { return false }
                    values.removeAll { $0 == from || $0 == (from+i)/2 }
                    values.append(i)
                }
                source = nil
            } else {
                guard p.kind == .jars ? (i < 3 && values[i] > 0) : values.contains(i) else { return false }
                source = i
            }
        }
        moves.append(i)
        return true
    }

    func solved(_ p: Puzzle) -> Bool {
        guard source == nil else { return false }
        switch p.kind {
        case .number, .choice, .line: return values == p.solution
        case .lights: return !values.contains(1)
        case .coins: return values.count == p.target[0] && values.reduce(0) { $0 + p.data[$1] } == p.target[1]
        case .queens: return values.count == p.size
        case .mosaic: return sums(p) == p.target
        case .jars: return values.contains(p.target[0])
        case .trail: return values.count == p.size*p.size-p.data.count && values.last == p.target[1]
        case .ice: return values.last == p.target[1]
        case .pegs: return values == p.target
        case .code:
            guard values.count == p.size else { return false }
            for i in stride(from: 0, to: p.data.count, by: p.size+2) {
                let digits = p.data[i..<i+p.size]
                let exact = zip(values, digits).filter(==).count
                let common = Set(values).intersection(digits).count
                if exact != p.data[i+p.size] || common-exact != p.data[i+p.size+1] { return false }
            }
            return true
        }
    }
}
