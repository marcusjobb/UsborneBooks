# Spy Q Test

**Book**: _[Computer Spy Games](https://drive.google.com/file/d/0Bxv0SsvibDMTdGY0VEQzSGZnelU/view?resourcekey=0-twRy7ZBMfpwWVPpIrYm3rA)_  

**Author**: [Jenny Tyler and Chris Oxlade](https://github.com/marcusjobb/UsborneBooks)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)  

## Story

As a new recruit at Spy School, you've a lot of Spy Q tests to pass if you are to move up through the Grades. You start as lowest of the low — a Grade 5 Trainee Spy. Your goal is to reach the top and become a Grade 1 VIS (Very Important Spy) and even achieve the ultimate accolade: the Super Spy Award.

In each Spy Q Test, you are given ten positions on your computer screen. You are then given numbers between 1 and 100. Your aim is to put these numbers in order into the ten positions, with the lowest in position 1 and the highest in 10.

You are allowed to discard some numbers if they won't fit by pressing D. The number of numbers you are allowed to discard is the same as the number of your grade.

## Pseudocode

```plaintext
SET grade = 5 (Trainee Spy)
LOOP
    SET discards used = 0, positions = 10 empty slots
    WHILE not all 10 positions are filled
        SHOW the positions
        GENERATE random number 1-99
        ASK for a position (1-10) or D to discard
            IF D AND discards used < grade THEN use a discard, get a new number
            IF D AND no discards left THEN print "YOU CAN'T!" and ask again
            IF the position is already filled THEN print "ALREADY FULL" and ask again
            IF the position is not 1-10 THEN ask again
        PLACE the number
        IF a lower number sits after it, or a higher number before it THEN
            the round has failed
    END WHILE
    IF the round passed THEN
        grade decreases by 1
        IF grade reaches 0 THEN print "TERRIFIC - YOU HAVE REACHED THE GRADE OF SUPER SPY", end
        ELSE print "WELL DONE, GO TO GRADE" and the new title
    ELSE
        print "WRONG! NOT GOOD ENOUGH", grade stays the same
    ASK "DO YOU WANT TO TRY AGAIN? (Y/N)"
END LOOP
```

## Flowchart

```mermaid
flowchart TD
    Start --> Init[Set grade to 5]
    Init --> NewTest[Reset discards used and 10 empty positions]
    NewTest --> Gen[Show positions and generate number 1-99]
    Gen --> AskPos[Ask for position or D to discard]
    AskPos --> IsD{D pressed?}
    IsD -->|Yes, discards left| UseDiscard[Use a discard]
    UseDiscard --> Gen
    IsD -->|Yes, none left| Cant["Print: YOU CAN'T!"]
    Cant --> AskPos
    IsD -->|No| Empty{Position free?}
    Empty -->|No| Full["Print: ALREADY FULL"]
    Full --> AskPos
    Empty -->|Yes| Order{Order still OK?}
    Order -->|No| Fail["Print: WRONG! NOT GOOD ENOUGH"]
    Order -->|Yes| More{All 10 placed?}
    More -->|No| Gen
    More -->|Yes| Promote{Grade reached 0?}
    Promote -->|Yes| Super["Print: TERRIFIC - SUPER SPY"]
    Promote -->|No| WellDone["Print: WELL DONE, GO TO GRADE"]
    Fail --> Again{Try again?}
    WellDone --> Again
    Again -->|Yes| NewTest
    Again -->|No| End[End]
    Super --> End
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- zx81 ok -->

```basic
10 DIM N(10)
20 LET W$=""
30 LET D=5
40 GOSUB 800
50 LET G=0
60 FOR I=1 TO 10
70 LET N(I)=0
80 NEXT I
90 LET I=1
100 LET E$=""
110 LET M=INT (RND*99)+1
120 GOSUB 700
130 PRINT
140 PRINT "WHERE WILL YOU PUT ";M
150 PRINT E$
160 LET E$=""
170 INPUT P$
180 IF P$<>"D" THEN GOTO 220
190 IF G>=D THEN GOTO 210
200 LET G=G+1
205 GOTO 110
210 LET E$="YOU CANT"
215 GOTO 120
220 LET P=0
230 IF P$="10" THEN LET P=10
240 IF LEN P$<>1 THEN GOTO 270
250 IF P$<"1" OR P$>"9" THEN GOTO 270
260 LET P=CODE P$-28
270 IF P>0 THEN GOTO 290
280 GOTO 120
290 IF N(P)=0 THEN GOTO 320
300 LET E$="ALREADY FULL"
310 GOTO 120
320 LET N(P)=M
330 LET F=0
340 FOR L=P TO 10
350 IF N(L)<M AND N(L)<>0 THEN LET F=1
360 NEXT L
370 FOR L=1 TO P
380 IF N(L)>M AND N(L)<>0 THEN LET F=1
390 NEXT L
400 IF F=1 THEN GOTO 520
410 LET I=I+1
420 IF I<11 THEN GOTO 100
430 LET D=D-1
440 GOSUB 700
450 PRINT
460 IF D=0 THEN GOTO 600
470 GOSUB 800
480 PRINT "WELL DONE, GO TO GRADE ";D
490 PRINT
500 PRINT "YOU ARE NOW A ";T$
510 LET W$=""
515 GOTO 560
520 GOSUB 700
530 PRINT
540 PRINT "WRONG - NOT GOOD ENOUGH"
545 PRINT
550 PRINT "YOU ARE STILL A ";T$
555 LET W$="STILL"
560 PRINT
570 PRINT "DO YOU WANT TO TRY AGAIN? (Y/N)"
580 INPUT A$
585 IF A$="Y" THEN GOTO 50
590 STOP
600 PRINT "TERRIFIC - YOU HAVE REACHED"
610 PRINT "THE GRADE OF SUPER SPY"
620 STOP
700 CLS
710 PRINT "YOU ARE ";W$;" A ";T$
720 PRINT
730 FOR J=1 TO 10
740 PRINT J;" ";
750 IF N(J)>0 THEN PRINT N(J);
760 PRINT
770 NEXT J
780 RETURN
800 IF D=5 THEN LET T$="TRAINEE SPY"
810 IF D=4 THEN LET T$="SPYING ASSISTANT"
820 IF D=3 THEN LET T$="JUNIOR SPY"
830 IF D=2 THEN LET T$="SPY"
840 IF D=1 THEN LET T$="VIS"
850 RETURN
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Globalization;

class SpyQTest
{
    static string[] grades = { "", "VIS", "SPY", "JUNIOR SPY", "SPYING ASSISTANT", "TRAINEE SPY" };
    static Random rnd = new Random();

    static void Main()
    {
        int grade = 5;
        string status = "";

        while (true)
        {
            int[] positions = new int[11];
            int discardsUsed = 0;
            int placed = 0;
            bool failed = false;

            while (placed < 10 && !failed)
            {
                ShowBoard(positions, grade, status);
                int m = rnd.Next(1, 100);
                Console.WriteLine($"\nWhere will you put {m}?");

                while (true)
                {
                    Console.Write("Position (1-10) or D to discard: ");
                    string? line = Console.ReadLine();
                    if (line is null) return; // No more input: give up quietly
                    string input = line.Trim().ToUpper();

                    if (input == "D")
                    {
                        if (discardsUsed < grade)
                        {
                            discardsUsed++;
                            break;
                        }
                        Console.WriteLine("YOU CAN'T!");
                        continue;
                    }

                    if (!int.TryParse(input, NumberStyles.None, CultureInfo.InvariantCulture, out int p) || p < 1 || p > 10)
                        continue;
                    if (positions[p] > 0)
                    {
                        Console.WriteLine("ALREADY FULL");
                        continue;
                    }

                    positions[p] = m;
                    bool bad = false;
                    for (int l = p; l <= 10; l++)
                        if (positions[l] != 0 && positions[l] < m) bad = true;
                    for (int l = 1; l <= p; l++)
                        if (positions[l] != 0 && positions[l] > m) bad = true;

                    if (bad) { failed = true; break; }
                    placed++;
                    break;
                }
            }

            if (!failed)
            {
                grade--;
                if (grade == 0)
                {
                    Console.WriteLine("TERRIFIC - YOU HAVE REACHED");
                    Console.WriteLine("THE GRADE OF SUPER SPY");
                    return;
                }
                Console.WriteLine($"WELL DONE, GO TO GRADE {grade}");
                Console.WriteLine($"YOU ARE NOW A {grades[grade]}");
                status = "";
            }
            else
            {
                Console.WriteLine("WRONG! NOT GOOD ENOUGH");
                Console.WriteLine($"YOU ARE STILL A {grades[grade]}");
                status = "STILL";
            }

            Console.Write("\nDo you want to try again? (Y/N): ");
            string? again = Console.ReadLine();
            if (again is null || again.Trim().ToUpper() != "Y") return;
        }
    }

    static void ShowBoard(int[] positions, int grade, string status)
    {
        Console.WriteLine($"\nYOU ARE {status} A {grades[grade]}\n");
        for (int j = 1; j <= 10; j++)
            Console.WriteLine(positions[j] > 0 ? $"{j} {positions[j]}" : $"{j}");
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same test, rebuilt with one class per file. The `Board` knows the ten positions and whether the order still holds, `SpyRank` keeps track of your grade (and how many numbers you may discard), and `SpyQTest` runs the rounds. The keyboard hides behind `IPlayerInput`. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to get the same numbers again.

#### Program.cs

```csharp
// Pick a seed to replay the same numbers: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var test = new SpyQTest(new NumberDealer(random), new ConsoleInput());
test.Run();
```

#### SpyQTest.cs

```csharp
// The test itself: fill ten positions in order, one grade at a time.
public class SpyQTest(NumberDealer dealer, IPlayerInput input)
{
    private readonly SpyRank rank = new();
    private bool failedLastRound;

    public void Run()
    {
        while (true)
        {
            bool? passed = PlayRound();
            if (passed is null) return; // No more input: give up quietly

            if (passed == true)
            {
                if (rank.Promote())
                {
                    Console.WriteLine("TERRIFIC - YOU HAVE REACHED");
                    Console.WriteLine("THE GRADE OF SUPER SPY");
                    return;
                }
                Console.WriteLine($"WELL DONE, GO TO GRADE {rank.Grade}");
                Console.WriteLine($"YOU ARE NOW A {rank.Title}");
                failedLastRound = false;
            }
            else
            {
                Console.WriteLine("WRONG! NOT GOOD ENOUGH");
                Console.WriteLine($"YOU ARE STILL A {rank.Title}");
                failedLastRound = true;
            }

            Console.WriteLine();
            if (input.AskYesNo("Do you want to try again? (Y/N):") != true) return;
        }
    }

    // True if all ten numbers ended up in order, false if one didn't, null if input ran out
    private bool? PlayRound()
    {
        var board = new Board();
        int discardsUsed = 0;

        while (!board.IsFull)
        {
            ShowBoard(board);
            int number = dealer.Next();
            Console.WriteLine($"\nWhere will you put {number}?");

            while (true)
            {
                Move? move = input.AskForMove("Position (1-10) or D to discard:");
                if (move is null) return null;

                if (move.IsDiscard)
                {
                    if (discardsUsed < rank.DiscardsAllowed)
                    {
                        discardsUsed++;
                        break;
                    }
                    Console.WriteLine("YOU CAN'T!");
                    continue;
                }

                PlaceResult result = board.TryPlace(move.Position, number);
                if (result == PlaceResult.AlreadyFull)
                {
                    Console.WriteLine("ALREADY FULL");
                    continue;
                }
                if (result == PlaceResult.OutOfOrder) return false;
                break;
            }
        }

        return true;
    }

    private void ShowBoard(Board board)
    {
        string still = failedLastRound ? "STILL" : "";
        Console.WriteLine($"\nYOU ARE {still} A {rank.Title}\n");
        board.Show();
    }
}
```

#### Board.cs

```csharp
// Ten numbered positions. A number may only go where the order still holds.
public class Board
{
    public const int Size = 10;
    private readonly int[] slots = new int[Size + 1]; // 0 means empty, index 0 unused
    private int filled;

    public bool IsFull => filled == Size;

    public PlaceResult TryPlace(int position, int number)
    {
        if (slots[position] != 0) return PlaceResult.AlreadyFull;

        slots[position] = number;
        filled++;
        return IsInOrder(position, number) ? PlaceResult.Placed : PlaceResult.OutOfOrder;
    }

    private bool IsInOrder(int position, int number)
    {
        for (int i = position; i <= Size; i++)
            if (slots[i] != 0 && slots[i] < number) return false;
        for (int i = 1; i <= position; i++)
            if (slots[i] != 0 && slots[i] > number) return false;
        return true;
    }

    public void Show()
    {
        for (int i = 1; i <= Size; i++)
            Console.WriteLine(slots[i] != 0 ? $"{i} {slots[i]}" : $"{i}");
    }
}
```

#### PlaceResult.cs

```csharp
public enum PlaceResult
{
    Placed,
    AlreadyFull,
    OutOfOrder,
}
```

#### SpyRank.cs

```csharp
// Your grade at Spy School. Grade 5 is the bottom, grade 0 is Super Spy.
// The number of discards you get is the same as your grade.
public class SpyRank
{
    private static readonly string[] Titles = { "", "VIS", "SPY", "JUNIOR SPY", "SPYING ASSISTANT", "TRAINEE SPY" };

    public int Grade { get; private set; } = 5;
    public string Title => Titles[Grade];
    public int DiscardsAllowed => Grade;

    // Moves up one grade. Returns true when you have reached Super Spy.
    public bool Promote()
    {
        Grade--;
        return Grade == 0;
    }
}
```

#### NumberDealer.cs

```csharp
// Hands out the numbers to sort, 1 to 99.
public class NumberDealer(Random random)
{
    public int Next() => random.Next(1, 100);
}
```

#### Move.cs

```csharp
// What the player wants to do with the number: discard it, or put it somewhere.
public record Move(bool IsDiscard, int Position)
{
    public static Move Discard() => new(true, 0);
    public static Move PlaceAt(int position) => new(false, position);
}
```

#### IPlayerInput.cs

```csharp
// The test only needs "where does it go?" and "again?". Where the answers come
// from (keyboard, test, a suspiciously good trainee) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    Move? AskForMove(string question);

    // Returns null when there is no more input
    bool? AskYesNo(string question);
}
```

#### ConsoleInput.cs

```csharp
using System.Globalization;

public class ConsoleInput : IPlayerInput
{
    public Move? AskForMove(string question)
    {
        while (true)
        {
            Console.Write($"{question} ");
            string? answer = Console.ReadLine();
            if (answer is null) return null;

            answer = answer.Trim().ToUpper();
            if (answer == "D") return Move.Discard();

            if (int.TryParse(answer, NumberStyles.None, CultureInfo.InvariantCulture, out int position)
                && position >= 1 && position <= Board.Size)
                return Move.PlaceAt(position);

            // Anything else: just ask again, like the original did
        }
    }

    public bool? AskYesNo(string question)
    {
        Console.Write($"{question} ");
        string? answer = Console.ReadLine();
        if (answer is null) return null;
        return answer.Trim().ToUpper() == "Y";
    }
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import random

GRADES = ["", "VIS", "SPY", "JUNIOR SPY", "SPYING ASSISTANT", "TRAINEE SPY"]

def show_board(positions, grade, status):
    print(f"\nYOU ARE {status} A {GRADES[grade]}\n")
    for j in range(1, 11):
        if positions[j] > 0:
            print(j, positions[j])
        else:
            print(j)

def spy_q_test():
    grade = 5
    status = ""

    while True:
        positions = [0] * 11
        discards_used = 0
        placed = 0
        failed = False

        while placed < 10 and not failed:
            show_board(positions, grade, status)
            m = random.randint(1, 99)
            print(f"\nWhere will you put {m}?")

            while True:
                try:
                    choice = input("Position (1-10) or D to discard: ").strip().upper()
                except EOFError:
                    return  # No more input: give up quietly

                if choice == "D":
                    if discards_used < grade:
                        discards_used += 1
                        break
                    print("YOU CAN'T!")
                    continue

                if not (choice.isascii() and choice.isdigit()):
                    continue
                p = int(choice)
                if p < 1 or p > 10:
                    continue
                if positions[p] > 0:
                    print("ALREADY FULL")
                    continue

                positions[p] = m
                bad = False
                for l in range(p, 11):
                    if positions[l] != 0 and positions[l] < m:
                        bad = True
                for l in range(1, p + 1):
                    if positions[l] != 0 and positions[l] > m:
                        bad = True

                if bad:
                    failed = True
                    break
                placed += 1
                break

        if not failed:
            grade -= 1
            if grade == 0:
                print("TERRIFIC - YOU HAVE REACHED")
                print("THE GRADE OF SUPER SPY")
                return
            print(f"WELL DONE, GO TO GRADE {grade}")
            print(f"YOU ARE NOW A {GRADES[grade]}")
            status = ""
        else:
            print("WRONG! NOT GOOD ENOUGH")
            print(f"YOU ARE STILL A {GRADES[grade]}")
            status = "STILL"

        try:
            again = input("\nDo you want to try again? (Y/N): ").strip().upper()
        except EOFError:
            return
        if again != "Y":
            return

if __name__ == "__main__":
    spy_q_test()
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class SpyQTest {
    static String[] grades = { "", "VIS", "SPY", "JUNIOR SPY", "SPYING ASSISTANT", "TRAINEE SPY" };
    static Random rnd = new Random();
    static Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) {
        int grade = 5;
        String status = "";

        while (true) {
            int[] positions = new int[11];
            int discardsUsed = 0;
            int placed = 0;
            boolean failed = false;

            while (placed < 10 && !failed) {
                showBoard(positions, grade, status);
                int m = rnd.nextInt(99) + 1;
                System.out.println("\nWhere will you put " + m + "?");

                while (true) {
                    System.out.print("Position (1-10) or D to discard: ");
                    if (!scanner.hasNextLine()) return;
                    String input = scanner.nextLine().trim().toUpperCase();

                    if (input.equals("D")) {
                        if (discardsUsed < grade) {
                            discardsUsed++;
                            break;
                        }
                        System.out.println("YOU CAN'T!");
                        continue;
                    }

                    int p;
                    try {
                        p = Integer.parseInt(input);
                    } catch (NumberFormatException e) {
                        continue;
                    }
                    if (p < 1 || p > 10) continue;
                    if (positions[p] > 0) {
                        System.out.println("ALREADY FULL");
                        continue;
                    }

                    positions[p] = m;
                    boolean bad = false;
                    for (int l = p; l <= 10; l++)
                        if (positions[l] != 0 && positions[l] < m) bad = true;
                    for (int l = 1; l <= p; l++)
                        if (positions[l] != 0 && positions[l] > m) bad = true;

                    if (bad) { failed = true; break; }
                    placed++;
                    break;
                }
            }

            if (!failed) {
                grade--;
                if (grade == 0) {
                    System.out.println("TERRIFIC - YOU HAVE REACHED");
                    System.out.println("THE GRADE OF SUPER SPY");
                    return;
                }
                System.out.println("WELL DONE, GO TO GRADE " + grade);
                System.out.println("YOU ARE NOW A " + grades[grade]);
                status = "";
            } else {
                System.out.println("WRONG! NOT GOOD ENOUGH");
                System.out.println("YOU ARE STILL A " + grades[grade]);
                status = "STILL";
            }

            System.out.print("\nDo you want to try again? (Y/N): ");
            if (!scanner.hasNextLine()) return;
            String again = scanner.nextLine().trim().toUpperCase();
            if (!again.equals("Y")) return;
        }
    }

    static void showBoard(int[] positions, int grade, String status) {
        System.out.println("\nYOU ARE " + status + " A " + grades[grade] + "\n");
        for (int j = 1; j <= 10; j++) {
            if (positions[j] > 0) System.out.println(j + " " + positions[j]);
            else System.out.println(j);
        }
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to get the same numbers again.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same numbers: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        SpyQTest test = new SpyQTest(new NumberDealer(random), new ConsoleInput());
        test.run();
    }
}
```

#### SpyQTest.java

```java
import java.util.Optional;

// The test itself: fill ten positions in order, one grade at a time.
public class SpyQTest {
    private final NumberDealer dealer;
    private final PlayerInput input;
    private final SpyRank rank = new SpyRank();
    private boolean failedLastRound = false;

    public SpyQTest(NumberDealer dealer, PlayerInput input) {
        this.dealer = dealer;
        this.input = input;
    }

    public void run() {
        while (true) {
            Optional<Boolean> passed = playRound();
            if (passed.isEmpty()) return; // No more input: give up quietly

            if (passed.get()) {
                if (rank.promote()) {
                    System.out.println("TERRIFIC - YOU HAVE REACHED");
                    System.out.println("THE GRADE OF SUPER SPY");
                    return;
                }
                System.out.println("WELL DONE, GO TO GRADE " + rank.grade());
                System.out.println("YOU ARE NOW A " + rank.title());
                failedLastRound = false;
            } else {
                System.out.println("WRONG! NOT GOOD ENOUGH");
                System.out.println("YOU ARE STILL A " + rank.title());
                failedLastRound = true;
            }

            System.out.println();
            Optional<Boolean> again = input.askYesNo("Do you want to try again? (Y/N):");
            if (again.isEmpty() || !again.get()) return;
        }
    }

    // True if all ten numbers ended up in order, false if one didn't, empty if input ran out
    private Optional<Boolean> playRound() {
        Board board = new Board();
        int discardsUsed = 0;

        while (!board.isFull()) {
            showBoard(board);
            int number = dealer.next();
            System.out.println("\nWhere will you put " + number + "?");

            while (true) {
                Optional<Move> answer = input.askForMove("Position (1-10) or D to discard:");
                if (answer.isEmpty()) return Optional.empty();
                Move move = answer.get();

                if (move.isDiscard()) {
                    if (discardsUsed < rank.discardsAllowed()) {
                        discardsUsed++;
                        break;
                    }
                    System.out.println("YOU CAN'T!");
                    continue;
                }

                PlaceResult result = board.tryPlace(move.position(), number);
                if (result == PlaceResult.ALREADY_FULL) {
                    System.out.println("ALREADY FULL");
                    continue;
                }
                if (result == PlaceResult.OUT_OF_ORDER) return Optional.of(false);
                break;
            }
        }

        return Optional.of(true);
    }

    private void showBoard(Board board) {
        String still = failedLastRound ? "STILL" : "";
        System.out.println("\nYOU ARE " + still + " A " + rank.title() + "\n");
        board.show();
    }
}
```

#### Board.java

```java
// Ten numbered positions. A number may only go where the order still holds.
public class Board {
    public static final int SIZE = 10;
    private final int[] slots = new int[SIZE + 1]; // 0 means empty, index 0 unused
    private int filled = 0;

    public boolean isFull() {
        return filled == SIZE;
    }

    public PlaceResult tryPlace(int position, int number) {
        if (slots[position] != 0) return PlaceResult.ALREADY_FULL;

        slots[position] = number;
        filled++;
        return isInOrder(position, number) ? PlaceResult.PLACED : PlaceResult.OUT_OF_ORDER;
    }

    private boolean isInOrder(int position, int number) {
        for (int i = position; i <= SIZE; i++)
            if (slots[i] != 0 && slots[i] < number) return false;
        for (int i = 1; i <= position; i++)
            if (slots[i] != 0 && slots[i] > number) return false;
        return true;
    }

    public void show() {
        for (int i = 1; i <= SIZE; i++)
            System.out.println(slots[i] != 0 ? i + " " + slots[i] : String.valueOf(i));
    }
}
```

#### PlaceResult.java

```java
public enum PlaceResult {
    PLACED,
    ALREADY_FULL,
    OUT_OF_ORDER
}
```

#### SpyRank.java

```java
// Your grade at Spy School. Grade 5 is the bottom, grade 0 is Super Spy.
// The number of discards you get is the same as your grade.
public class SpyRank {
    private static final String[] TITLES = { "", "VIS", "SPY", "JUNIOR SPY", "SPYING ASSISTANT", "TRAINEE SPY" };

    private int grade = 5;

    public int grade() { return grade; }
    public String title() { return TITLES[grade]; }
    public int discardsAllowed() { return grade; }

    // Moves up one grade. Returns true when you have reached Super Spy.
    public boolean promote() {
        grade--;
        return grade == 0;
    }
}
```

#### NumberDealer.java

```java
import java.util.Random;

// Hands out the numbers to sort, 1 to 99.
public class NumberDealer {
    private final Random random;

    public NumberDealer(Random random) {
        this.random = random;
    }

    public int next() {
        return random.nextInt(1, 100);
    }
}
```

#### Move.java

```java
// What the player wants to do with the number: discard it, or put it somewhere.
public record Move(boolean isDiscard, int position) {
    public static Move discard() { return new Move(true, 0); }
    public static Move placeAt(int position) { return new Move(false, position); }
}
```

#### PlayerInput.java

```java
import java.util.Optional;

// The test only needs "where does it go?" and "again?". Where the answers come
// from (keyboard, test, a suspiciously good trainee) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    Optional<Move> askForMove(String question);

    // Empty when there is no more input
    Optional<Boolean> askYesNo(String question);
}
```

#### ConsoleInput.java

```java
import java.util.Optional;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public Optional<Move> askForMove(String question) {
        while (true) {
            System.out.print(question + " ");
            if (!scanner.hasNextLine()) return Optional.empty();

            String answer = scanner.nextLine().trim().toUpperCase();
            if (answer.equals("D")) return Optional.of(Move.discard());

            if (answer.matches("[0-9]{1,2}")) {
                int position = Integer.parseInt(answer);
                if (position >= 1 && position <= Board.SIZE)
                    return Optional.of(Move.placeAt(position));
            }
            // Anything else: just ask again, like the original did
        }
    }

    @Override
    public Optional<Boolean> askYesNo(String question) {
        System.out.print(question + " ");
        if (!scanner.hasNextLine()) return Optional.empty();
        return Optional.of(scanner.nextLine().trim().toUpperCase().equals("Y"));
    }
}
```

</details>

<details>
<summary>C++</summary>
<!-- compiles ok -->

```cpp
#include <iostream>
#include <string>
#include <cstdlib>
#include <ctime>
#include <cctype>

// Trim spaces and make upper case, so " d " works like "D"
std::string clean(std::string text) {
    text.erase(0, text.find_first_not_of(" \t\r"));
    text.erase(text.find_last_not_of(" \t\r") + 1);
    for (char& c : text) c = static_cast<char>(std::toupper(static_cast<unsigned char>(c)));
    return text;
}

// A position is one or two digits and nothing else ("3abc" and "2.5" are not)
bool parsePosition(const std::string& text, int& position) {
    if (text.empty() || text.size() > 2) return false;
    for (char c : text)
        if (!std::isdigit(static_cast<unsigned char>(c))) return false;
    position = std::stoi(text);
    return true;
}

std::string grades[6] = { "", "VIS", "SPY", "JUNIOR SPY", "SPYING ASSISTANT", "TRAINEE SPY" };

void showBoard(int positions[11], int grade, const std::string& status) {
    std::cout << "\nYOU ARE " << status << " A " << grades[grade] << "\n" << std::endl;
    for (int j = 1; j <= 10; j++) {
        if (positions[j] > 0) std::cout << j << " " << positions[j] << std::endl;
        else std::cout << j << std::endl;
    }
}

int main() {
    srand(static_cast<unsigned>(time(0)));
    int grade = 5;
    std::string status = "";

    while (true) {
        int positions[11] = {0};
        int discardsUsed = 0;
        int placed = 0;
        bool failed = false;

        while (placed < 10 && !failed) {
            showBoard(positions, grade, status);
            int m = rand() % 99 + 1;
            std::cout << "\nWhere will you put " << m << "?" << std::endl;

            while (true) {
                std::cout << "Position (1-10) or D to discard: ";
                std::string input;
                if (!std::getline(std::cin, input)) return 0; // No more input: give up quietly
                input = clean(input);

                if (input == "D") {
                    if (discardsUsed < grade) {
                        discardsUsed++;
                        break;
                    }
                    std::cout << "YOU CAN'T!" << std::endl;
                    continue;
                }

                int p;
                if (!parsePosition(input, p) || p < 1 || p > 10) continue;
                if (positions[p] > 0) {
                    std::cout << "ALREADY FULL" << std::endl;
                    continue;
                }

                positions[p] = m;
                bool bad = false;
                for (int l = p; l <= 10; l++)
                    if (positions[l] != 0 && positions[l] < m) bad = true;
                for (int l = 1; l <= p; l++)
                    if (positions[l] != 0 && positions[l] > m) bad = true;

                if (bad) { failed = true; break; }
                placed++;
                break;
            }
        }

        if (!failed) {
            grade--;
            if (grade == 0) {
                std::cout << "TERRIFIC - YOU HAVE REACHED" << std::endl;
                std::cout << "THE GRADE OF SUPER SPY" << std::endl;
                return 0;
            }
            std::cout << "WELL DONE, GO TO GRADE " << grade << std::endl;
            std::cout << "YOU ARE NOW A " << grades[grade] << std::endl;
            status = "";
        } else {
            std::cout << "WRONG! NOT GOOD ENOUGH" << std::endl;
            std::cout << "YOU ARE STILL A " << grades[grade] << std::endl;
            status = "STILL";
        }

        std::cout << "\nDo you want to try again? (Y/N): ";
        std::string again;
        if (!std::getline(std::cin, again)) return 0;
        if (clean(again) != "Y") return 0;
    }
}
```

</details>

## Explanation

Numbers between 1 and 99 arrive one at a time, and you must slot each into one of ten positions so the whole row ends up sorted from lowest to highest. Get greedy or careless and a later number won't fit anywhere without breaking the order — you can discard a limited number of bad draws (equal to your current grade) to survive, but run out of options and the test ends. Pass ten in a row and you're promoted; reach grade 0 and you've earned the Super Spy Award.

The ZX-81 BASIC listing is converted by hand from the book's standard BASIC for a real ZX-81 and was run on the real ZX-81 ROM in the ZEsarUX emulator. The real changes: no `:` (one statement per line), `RND` without argument (`INT (RND*99)+1`), no `DATA`/`READ`/`DIM N$(5)` (the grade titles are set by `IF` lines in a subroutine and kept in one string `T$`), the position is read as a string and checked by hand so a wrong key cannot crash `VAL`, the screen is redrawn after every answer instead of scrolling, `YOU CAN'T!` is `YOU CANT` and `WRONG!` is `WRONG -` because the ZX-81 has no `'` or `!`, and the list now shows a space between position and number.

## Challenges

1. **More positions**: Expand from 10 positions to 15, as the book itself suggests.
2. **Custom titles**: Change the grade names to your own ranks.
3. **Timer**: Add a time limit for each placement decision.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spy Games](./).
