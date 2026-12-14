import Foundation

let puzzles = try JSONDecoder().decode([Puzzle].self, from: Data(contentsOf: URL(fileURLWithPath: "Ingenio/Puzzles.json")))
precondition(puzzles.map(\.id) == Array(1...100))
for p in puzzles {
    precondition(p.hints.count == 2 && !p.explanation.isEmpty)
    var s = p.start()
    precondition(!s.solved(p) && !s.play(-1,on:p) && !s.play(999,on:p))
    for (index,i) in p.solution.enumerated() {
        let previous = s
        precondition(s.play(i,on:p), "Illegal move \(i) on \(p.id)")
        let restored = p.restore(s.moves)
        precondition(s.values == restored.values && s.source == restored.source)
        if s.source == nil || !p.kind.paired {
            var back = s
            back.undo(p)
            precondition(back.moves == Array(p.solution.prefix(index + 1 - (p.kind.paired ? 2 : 1))))
        } else {
            var cancel = s
            precondition(cancel.play(i, on:p) && cancel.moves == previous.moves)
        }
        precondition(s.solved(p) == (index == p.solution.count-1), "Wrong result on \(p.id)")
    }
    precondition(s.solved(p))
    if p.kind == .number { precondition(!p.restore([9,9,9]).solved(p)) }
    if p.kind == .choice { for i in p.options.indices { precondition(p.restore([i]).solved(p) == (i == p.solution[0])) } }
    if p.kind == .lights { precondition(!s.play(0,on:p)) }
    if p.kind == .jars { precondition(s.values.reduce(0,+) == p.data[0]) }
}
print("OK · \(puzzles.count) puzles · \(puzzles.flatMap(\.solution).count) acciones · \(Set(puzzles.map(\.kind)).count) modalidades")
