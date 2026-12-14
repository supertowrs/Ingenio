import SwiftUI
import XCTest
@testable import Ingenio

final class IngenioTests: XCTestCase {
    @MainActor func testCatalog() throws {
        let puzzles = Book().puzzles
        XCTAssertEqual(puzzles.map(\.id),Array(1...100))
        XCTAssertEqual(Set(puzzles.map(\.scene)).count,100)
        XCTAssertEqual(Set(puzzles.map(\.ending)).count,100)
        for p in puzzles {
            XCTAssertFalse(p.scene.isEmpty || p.ending.isEmpty,p.title)
            XCTAssertNotNil(UIImage(systemName:p.symbol),p.symbol)
            XCTAssertFalse(p.start().solved(p))
            XCTAssertTrue(p.restore(p.solution).solved(p),p.title)
            XCTAssertEqual(p.hints.count,2)
        }
    }

    @MainActor func testDuoLayouts() {
        let book = Book()
        let sizes = [CGSize(width:466,height:678),CGSize(width:669,height:951),CGSize(width:951,height:669)]
        for size in sizes {
            let host = UIHostingController(rootView: AnyView(Library(book:book)))
            host.view.frame = CGRect(origin:.zero,size:size)
            host.view.layoutIfNeeded()
            for p in book.puzzles {
                let game = PlayView(book:book,puzzle:p)
                host.rootView = AnyView(game.id(p.id))
                host.view.setNeedsLayout()
                host.view.layoutIfNeeded()
                let fit = host.sizeThatFits(in:size)
                XCTAssertLessThanOrEqual(fit.width,size.width+1,p.title)
                XCTAssertLessThanOrEqual(fit.height,size.height+1,p.title)
                XCTAssertGreaterThan(fit.height,0)
            }
        }
    }
}
