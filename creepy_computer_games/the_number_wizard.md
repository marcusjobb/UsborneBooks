# The Number Wizard

**Book**: _[Creepy Computer Games](https://drive.google.com/file/d/0Bxv0SsvibDMTRUl3SFRONGN0MFk/view?resourcekey=0-kcOvkkPmrMYcDp7xGzxcdg)_   
**Author**: [Brendon Kavanagh, Colin Reynolds, Val Robinson, Alan Ramsey, Keith Campbell, Chris Oxlade](https://github.com/marcusjobb/UsborneBooks)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)  

---

## Story

The mysterious **Number Wizard** challenges you to a magical duel of numbers!
He conjures the digits **1 to 9** into the air, then rolls two enchanted dice.
Your task: pick two numbers that add up to the total of the dice throw.

Once a number is used, it vanishes — gone for the rest of the game.
Use all numbers before your turns run out, and you’ll defeat the Wizard.
Fail, and your mind will be trapped forever in his realm of arithmetic.

Remember:

- Doubles give you **extra turns**.
- You can use **zero** as many times as you like.
- The Wizard _never_ forgives a mistake…

---

## Pseudocode

```plaintext
START
PRINT "THE NUMBER WIZARD"
SET turns = 8
THE numbers 1 to 9 are in the air, and zero is always there

LOOP
    CLEAR the screen
    SHOW the numbers that are left (a used number is shown as a blank)
    IF all of 1 to 9 are used THEN
        PRINT "YOU WON"
        STOP
    END IF

    PRINT "YOU'VE" turns "TURNS LEFT"
    ROLL two dice, C and B
    PRINT "THE DICE THROW IS" C "," B

    LOOP
        PRINT "WHAT ARE YOUR NUMBERS?"
        IF C = B THEN SET turns = turns + 2
        SET turns = turns - 1
        IF turns < 0 THEN
            PRINT "THE WIZARD WON"
            STOP
        END IF
        ASK for N
        ASK for M
        IF M > 9 OR N > 9 THEN
            PRINT "TOO BIG - TRY AGAIN"
        ELSE
            EXIT the inner loop
        END IF
    END LOOP

    IF M + N = C + B AND N is still there AND M is still there THEN
        SET N and M as used (zero is never used up)
    END IF
END LOOP
```

---

## Flowchart

```mermaid
flowchart TD
    A[Start] --> B[Turns = 8, numbers 1-9 in the air]
    B --> C[Clear screen and show the numbers that are left]
    C --> D{All of 1-9 used?}
    D -->|Yes| E[YOU WON]
    D -->|No| F[Show turns left, roll dice C and B]
    F --> G[Print WHAT ARE YOUR NUMBERS?]
    G --> H[If double: turns + 2. Then turns - 1]
    H --> I{Turns below 0?}
    I -->|Yes| J[THE WIZARD WON]
    I -->|No| K[Ask for N and M]
    K --> L{M or N above 9?}
    L -->|Yes| M[TOO BIG - TRY AGAIN]
    M --> G
    L -->|No| N{M + N = C + B and both still there?}
    N -->|Yes| O[Mark M and N as used]
    N -->|No| C
    O --> C
    E --> P[End]
    J --> P
```

---

## Code

---

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 PRINT "THE NUMBER WIZARD"
20 DIM A(10)
30 LET T=8
40 FOR I=1 TO 10
50 LET A(I)=1
60 NEXT I
70 CLS
80 LET A(1)=1
90 LET V=0
100 FOR I=2 TO 10
110 IF A(I)<>0 THEN GOTO 150
120 PRINT " ";
130 LET V=V+1
140 GOTO 160
150 PRINT I-1;
160 NEXT I
170 PRINT
180 IF V=9 THEN GOTO 370
190 PRINT "YOU'VE ";T;" TURNS LEFT"
200 LET C=INT(RND*6+1)
210 LET B=INT(RND*6+1)
220 PRINT "THE DICE THROW IS ";C;",";B
230 PRINT "WHAT ARE YOUR NUMBERS?"
240 IF B=C THEN LET T=T+2
250 LET T=T-1
260 IF T<0 THEN GOTO 350
270 INPUT N
280 INPUT M
290 IF M>9 OR N>9 THEN PRINT "TOO BIG - TRY AGAIN"
300 IF M>9 OR N>9 THEN GOTO 230
310 IF M+N<>B+C OR A(N+1)=0 OR A(M+1)=0 THEN GOTO 70
320 LET A(M+1)=0
330 LET A(N+1)=0
340 GOTO 70
350 PRINT "THE WIZARD WON"
360 STOP
370 PRINT "YOU WON"
380 STOP
```

</details>

---

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Linq;

class NumberWizard
{
    static void Main()
    {
        var random = new Random();
        var vanished = new bool[10]; // vanished[n] is true when the number n has been used up
        int turns = 8;

        while (true)
        {
            vanished[0] = false; // zero can be used as often as you like

            Console.Write("\x1b[2J\x1b[H");
            int gone = 0;
            for (int i = 1; i <= 9; i++)
            {
                if (vanished[i]) { Console.Write(' '); gone++; }
                else Console.Write(i);
            }
            Console.WriteLine();
            if (gone == 9) { Console.WriteLine("YOU WON"); return; }

            Console.WriteLine($"YOU'VE {turns} TURNS LEFT");
            int c = random.Next(1, 7);
            int b = random.Next(1, 7);
            Console.WriteLine($"THE DICE THROW IS {c},{b}");

            int n, m;
            while (true)
            {
                Console.WriteLine("WHAT ARE YOUR NUMBERS?");
                if (b == c) turns += 2; // A double pays two turns back...
                turns--;                // ...and every prompt costs one
                if (turns < 0) { Console.WriteLine("THE WIZARD WON"); return; }

                int? first = ReadNumber();
                int? second = first is null ? null : ReadNumber();
                if (second is null) return; // No more input: give up quietly

                n = first!.Value;
                m = second.Value;
                if (m <= 9 && n <= 9) break;
                Console.WriteLine("TOO BIG - TRY AGAIN");
            }

            // A wrong answer is not scolded, the numbers just stay (like the book)
            if (m + n == b + c && !vanished[n] && !vanished[m])
            {
                vanished[m] = true;
                vanished[n] = true;
            }
        }
    }

    // Asks until the player types a whole number. More than two digits counts as "too big" (10).
    // Returns null when there is no more input.
    static int? ReadNumber()
    {
        while (true)
        {
            Console.Write("? ");
            string? line = Console.ReadLine();
            if (line is null) return null;

            line = line.Trim();
            if (line.Length > 0 && line.All(ch => ch is >= '0' and <= '9'))
                return line.Length > 2 ? 10 : int.Parse(line);

            Console.WriteLine("PLEASE TYPE A WHOLE NUMBER.");
        }
    }
}
```

</details>


<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Board` knows which numbers are still in the air and when two of them may be used, `Dice` rolls the Wizard's dice, and `Turns` counts what you have left. `WizardGame` only runs the rounds, and the keyboard hides behind `IPlayerInput`. Fifty lines of BASIC became seven files. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same dice.

#### Program.cs

```csharp
// Pick a seed to replay the same dice: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new WizardGame(new Board(), new Dice(random), new ConsoleInput());
game.Run();
```

#### WizardGame.cs

```csharp
// The game loop: show the numbers, roll the dice, ask for two numbers.
public class WizardGame(Board board, Dice dice, IPlayerInput input)
{
    private readonly Turns turns = new();

    public void Run()
    {
        while (true)
        {
            Console.Write("\x1b[2J\x1b[H");
            Console.WriteLine(board.Show());
            if (board.IsCleared)
            {
                Console.WriteLine("YOU WON");
                return;
            }

            Console.WriteLine($"YOU'VE {turns.Left} TURNS LEFT");
            DiceThrow thrown = dice.Roll();
            Console.WriteLine($"THE DICE THROW IS {thrown.First},{thrown.Second}");

            int first, second;
            while (true)
            {
                Console.WriteLine("WHAT ARE YOUR NUMBERS?");
                if (!turns.Spend(thrown))
                {
                    Console.WriteLine("THE WIZARD WON");
                    return;
                }

                int? a = input.AskForNumber();
                if (a is null) return; // No more input: give up quietly
                int? b = input.AskForNumber();
                if (b is null) return;

                if (a <= 9 && b <= 9)
                {
                    first = a.Value;
                    second = b.Value;
                    break;
                }
                Console.WriteLine("TOO BIG - TRY AGAIN");
            }

            // A wrong answer is not scolded, the numbers just stay (like the book)
            board.TryUse(first, second, thrown.Total);
        }
    }
}
```

#### Board.cs

```csharp
// The numbers 1 to 9 hanging in the air. A number you use vanishes.
// Zero is always there, so it can be used as often as you like.
public class Board
{
    private readonly bool[] vanished = new bool[10];

    public bool IsCleared => Enumerable.Range(1, 9).All(number => vanished[number]);

    public bool CanUse(int number) => number == 0 || !vanished[number];

    // Uses up both numbers if they add up to the total and are still there
    public bool TryUse(int first, int second, int total)
    {
        if (first + second != total || !CanUse(first) || !CanUse(second))
            return false;

        Vanish(first);
        Vanish(second);
        return true;
    }

    public string Show() =>
        string.Concat(Enumerable.Range(1, 9).Select(number => vanished[number] ? " " : number.ToString()));

    private void Vanish(int number)
    {
        if (number != 0) vanished[number] = true;
    }
}
```

#### Dice.cs

```csharp
public record DiceThrow(int First, int Second)
{
    public int Total => First + Second;
    public bool IsDouble => First == Second;
}

// The Wizard's two enchanted dice
public class Dice(Random random)
{
    public DiceThrow Roll() => new(random.Next(1, 7), random.Next(1, 7));
}
```

#### Turns.cs

```csharp
// The turns you have left. In the book every prompt costs one turn,
// and a double pays two turns back.
public class Turns
{
    public int Left { get; private set; } = 8;

    // Returns false when you have run out of turns
    public bool Spend(DiceThrow thrown)
    {
        if (thrown.IsDouble) Left += 2;
        Left--;
        return Left >= 0;
    }
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "give me a number". Where it comes from
// (keyboard, test, a very patient wizard) is somebody else's problem.
public interface IPlayerInput
{
    // A whole number (more than two digits counts as 10, "too big"),
    // or null when there is no more input
    int? AskForNumber();
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public int? AskForNumber()
    {
        while (true)
        {
            Console.Write("? ");
            string? line = Console.ReadLine();
            if (line is null)
                return null;

            line = line.Trim();
            if (line.Length > 0 && line.All(ch => ch is >= '0' and <= '9'))
                return line.Length > 2 ? 10 : int.Parse(line);

            Console.WriteLine("PLEASE TYPE A WHOLE NUMBER.");
        }
    }
}
```

</details>

---

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import random
import sys


def read_number():
    # Asks until the player types a whole number. More than two digits counts as "too big" (10).
    while True:
        try:
            line = input("? ").strip()
        except EOFError:
            sys.exit()  # No more input: give up quietly
        if line.isascii() and line.isdigit():
            return 10 if len(line) > 2 else int(line)
        print("PLEASE TYPE A WHOLE NUMBER.")


vanished = [False] * 10  # vanished[n] is True when the number n has been used up
turns = 8

while True:
    vanished[0] = False  # zero can be used as often as you like

    print("\x1b[2J\x1b[H", end="")
    print("".join(" " if vanished[i] else str(i) for i in range(1, 10)))
    if all(vanished[1:]):
        print("YOU WON")
        break

    print(f"YOU'VE {turns} TURNS LEFT")
    c = random.randint(1, 6)
    b = random.randint(1, 6)
    print(f"THE DICE THROW IS {c},{b}")

    while True:
        print("WHAT ARE YOUR NUMBERS?")
        if b == c:
            turns += 2  # A double pays two turns back...
        turns -= 1      # ...and every prompt costs one
        if turns < 0:
            print("THE WIZARD WON")
            sys.exit()

        n = read_number()
        m = read_number()
        if m <= 9 and n <= 9:
            break
        print("TOO BIG - TRY AGAIN")

    # A wrong answer is not scolded, the numbers just stay (like the book)
    if m + n == b + c and not vanished[n] and not vanished[m]:
        vanished[m] = True
        vanished[n] = True
```

</details>

---

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class NumberWizard {
    static final Scanner SCANNER = new Scanner(System.in);

    // Asks until the player types a whole number. More than two digits counts as "too big" (10).
    // Returns null when there is no more input.
    static Integer readNumber() {
        while (true) {
            System.out.print("? ");
            if (!SCANNER.hasNextLine()) return null;

            String line = SCANNER.nextLine().trim();
            if (!line.isEmpty() && line.chars().allMatch(ch -> ch >= '0' && ch <= '9'))
                return line.length() > 2 ? 10 : Integer.parseInt(line);

            System.out.println("PLEASE TYPE A WHOLE NUMBER.");
        }
    }

    public static void main(String[] args) {
        Random random = new Random();
        boolean[] vanished = new boolean[10]; // vanished[n] is true when the number n has been used up
        int turns = 8;

        while (true) {
            vanished[0] = false; // zero can be used as often as you like

            System.out.print("\033[2J\033[H");
            int gone = 0;
            for (int i = 1; i <= 9; i++) {
                if (vanished[i]) {
                    System.out.print(' ');
                    gone++;
                } else {
                    System.out.print(i);
                }
            }
            System.out.println();
            if (gone == 9) {
                System.out.println("YOU WON");
                return;
            }

            System.out.println("YOU'VE " + turns + " TURNS LEFT");
            int c = random.nextInt(1, 7);
            int b = random.nextInt(1, 7);
            System.out.println("THE DICE THROW IS " + c + "," + b);

            int n, m;
            while (true) {
                System.out.println("WHAT ARE YOUR NUMBERS?");
                if (b == c) turns += 2; // A double pays two turns back...
                turns--;                // ...and every prompt costs one
                if (turns < 0) {
                    System.out.println("THE WIZARD WON");
                    return;
                }

                Integer first = readNumber();
                Integer second = first == null ? null : readNumber();
                if (second == null) return; // No more input: give up quietly

                n = first;
                m = second;
                if (m <= 9 && n <= 9) break;
                System.out.println("TOO BIG - TRY AGAIN");
            }

            // A wrong answer is not scolded, the numbers just stay (like the book)
            if (m + n == b + c && !vanished[n] && !vanished[m]) {
                vanished[m] = true;
                vanished[n] = true;
            }
        }
    }
}
```

</details>


<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file (Java needs a separate file for the `DiceThrow` record). Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same dice.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same dice: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        WizardGame game = new WizardGame(new Board(), new Dice(random), new ConsoleInput());
        game.run();
    }
}
```

#### WizardGame.java

```java
import java.util.OptionalInt;

// The game loop: show the numbers, roll the dice, ask for two numbers.
public class WizardGame {
    private final Board board;
    private final Dice dice;
    private final PlayerInput input;
    private final Turns turns = new Turns();

    public WizardGame(Board board, Dice dice, PlayerInput input) {
        this.board = board;
        this.dice = dice;
        this.input = input;
    }

    public void run() {
        while (true) {
            System.out.print("\033[2J\033[H");
            System.out.println(board.show());
            if (board.isCleared()) {
                System.out.println("YOU WON");
                return;
            }

            System.out.println("YOU'VE " + turns.left() + " TURNS LEFT");
            DiceThrow thrown = dice.roll();
            System.out.println("THE DICE THROW IS " + thrown.first() + "," + thrown.second());

            int first, second;
            while (true) {
                System.out.println("WHAT ARE YOUR NUMBERS?");
                if (!turns.spend(thrown)) {
                    System.out.println("THE WIZARD WON");
                    return;
                }

                OptionalInt a = input.askForNumber();
                if (a.isEmpty()) return; // No more input: give up quietly
                OptionalInt b = input.askForNumber();
                if (b.isEmpty()) return;

                if (a.getAsInt() <= 9 && b.getAsInt() <= 9) {
                    first = a.getAsInt();
                    second = b.getAsInt();
                    break;
                }
                System.out.println("TOO BIG - TRY AGAIN");
            }

            // A wrong answer is not scolded, the numbers just stay (like the book)
            board.tryUse(first, second, thrown.total());
        }
    }
}
```

#### Board.java

```java
// The numbers 1 to 9 hanging in the air. A number you use vanishes.
// Zero is always there, so it can be used as often as you like.
public class Board {
    private final boolean[] vanished = new boolean[10];

    public boolean isCleared() {
        for (int number = 1; number <= 9; number++)
            if (!vanished[number]) return false;
        return true;
    }

    public boolean canUse(int number) {
        return number == 0 || !vanished[number];
    }

    // Uses up both numbers if they add up to the total and are still there
    public boolean tryUse(int first, int second, int total) {
        if (first + second != total || !canUse(first) || !canUse(second))
            return false;

        vanish(first);
        vanish(second);
        return true;
    }

    public String show() {
        StringBuilder numbers = new StringBuilder();
        for (int number = 1; number <= 9; number++)
            numbers.append(vanished[number] ? " " : String.valueOf(number));
        return numbers.toString();
    }

    private void vanish(int number) {
        if (number != 0) vanished[number] = true;
    }
}
```

#### Dice.java

```java
import java.util.Random;

// The Wizard's two enchanted dice
public class Dice {
    private final Random random;

    public Dice(Random random) {
        this.random = random;
    }

    public DiceThrow roll() {
        int first = random.nextInt(1, 7);
        int second = random.nextInt(1, 7);
        return new DiceThrow(first, second);
    }
}
```

#### DiceThrow.java

```java
public record DiceThrow(int first, int second) {
    public int total() {
        return first + second;
    }

    public boolean isDouble() {
        return first == second;
    }
}
```

#### Turns.java

```java
// The turns you have left. In the book every prompt costs one turn,
// and a double pays two turns back.
public class Turns {
    private int left = 8;

    public int left() {
        return left;
    }

    // Returns false when you have run out of turns
    public boolean spend(DiceThrow thrown) {
        if (thrown.isDouble()) left += 2;
        left--;
        return left >= 0;
    }
}
```

#### PlayerInput.java

```java
import java.util.OptionalInt;

// The game only needs "give me a number". Where it comes from
// (keyboard, test, a very patient wizard) is somebody else's problem.
public interface PlayerInput {
    // A whole number (more than two digits counts as 10, "too big"),
    // or empty when there is no more input
    OptionalInt askForNumber();
}
```

#### ConsoleInput.java

```java
import java.util.OptionalInt;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public OptionalInt askForNumber() {
        while (true) {
            System.out.print("? ");
            if (!scanner.hasNextLine())
                return OptionalInt.empty();

            String line = scanner.nextLine().trim();
            if (!line.isEmpty() && line.chars().allMatch(ch -> ch >= '0' && ch <= '9'))
                return OptionalInt.of(line.length() > 2 ? 10 : Integer.parseInt(line));

            System.out.println("PLEASE TYPE A WHOLE NUMBER.");
        }
    }
}
```

</details>

---

---

<details>
<summary>C++</summary>
<!-- compiles ok -->

```cpp
#include <iostream>
#include <random>
#include <string>

using namespace std;

// Asks until the player types a whole number. More than two digits counts as "too big" (10).
// Returns false when there is no more input.
bool readNumber(int& number) {
    while (true) {
        cout << "? " << flush;
        string line;
        if (!getline(cin, line)) return false;

        size_t first = line.find_first_not_of(" \t\r");
        size_t last = line.find_last_not_of(" \t\r");
        if (first != string::npos) {
            string text = line.substr(first, last - first + 1);
            if (text.find_first_not_of("0123456789") == string::npos) {
                number = text.size() > 2 ? 10 : stoi(text);
                return true;
            }
        }
        cout << "PLEASE TYPE A WHOLE NUMBER." << endl;
    }
}

int main() {
    mt19937 random(random_device{}());
    uniform_int_distribution<int> die(1, 6);
    bool vanished[10] = {}; // vanished[n] is true when the number n has been used up
    int turns = 8;

    while (true) {
        vanished[0] = false; // zero can be used as often as you like

        cout << "\x1b[2J\x1b[H";
        int gone = 0;
        for (int i = 1; i <= 9; i++) {
            if (vanished[i]) {
                cout << ' ';
                gone++;
            } else {
                cout << i;
            }
        }
        cout << endl;
        if (gone == 9) {
            cout << "YOU WON" << endl;
            return 0;
        }

        cout << "YOU'VE " << turns << " TURNS LEFT" << endl;
        int c = die(random);
        int b = die(random);
        cout << "THE DICE THROW IS " << c << "," << b << endl;

        int n = 0, m = 0;
        while (true) {
            cout << "WHAT ARE YOUR NUMBERS?" << endl;
            if (b == c) turns += 2; // A double pays two turns back...
            turns--;                // ...and every prompt costs one
            if (turns < 0) {
                cout << "THE WIZARD WON" << endl;
                return 0;
            }

            if (!readNumber(n) || !readNumber(m)) return 0; // No more input: give up quietly
            if (m <= 9 && n <= 9) break;
            cout << "TOO BIG - TRY AGAIN" << endl;
        }

        // A wrong answer is not scolded, the numbers just stay (like the book)
        if (m + n == b + c && !vanished[n] && !vanished[m]) {
            vanished[m] = true;
            vanished[n] = true;
        }
    }
}
```

</details>

---

## Explanation

The Wizard hangs the numbers 1 to 9 in the air and rolls two dice. You pick two numbers that add up to the dice total, and they vanish. Clear all nine and **you** win. Run out of turns and the Wizard wins.

- **Zero is free.** `LET A(1)=1` on line 80 puts zero back every round, so you can use it as often as you like. That is how a total of 7 can use up just the number 7 (7 + 0).
- **The same number twice is allowed.** With a total of 8 you may type 4 and 4, and the 4 vanishes.
- **A wrong answer is not scolded.** If the numbers don't add up, or one of them is gone, the program jumps straight to a new round (`GOTO 70`) without a word, and the turn is lost.
- **Every prompt costs a turn,** and a double (both dice the same) pays two back. That also means `TOO BIG - TRY AGAIN` costs another turn, and a double pays its two turns again.
- **You get one last prompt at "0 TURNS LEFT".** The check is `T<0`, so the Wizard only wins when the turns have gone below zero.
- **Keyboard:** the book asks for `N` and then `M` on separate lines, so the modern versions do too. Anything that isn't a whole number is asked for again for free. A negative number would crash a ZX81, so it is asked for again too, and a number with more than two digits counts as "too big".

---

## Challenges

1. **Fate Counter** – Keep a record of how many times you’ve lost or won.
2. **Evil Mode** – Make the wizard “curse” you by taking away a number when you guess wrong.
3. **Automatic Replay** – Add a loop that restarts the game automatically after finishing.
4. **Sound & Graphics** – Use color or sound feedback for dice rolls and wins.
5. **Zero is not free** – Zero is always there in the book. Make it vanish like the other numbers, and see how much harder the game gets.

---

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s.
The books are free to download for personal or educational use from
[Usborne’s Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books).
Programs and adaptations may **not** be used for commercial purposes.

Return to [Creepy Computer Games](./).
