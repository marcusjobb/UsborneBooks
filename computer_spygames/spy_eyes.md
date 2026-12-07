# Spy Eyes

**Book**: _[Computer Spy Games](https://drive.google.com/file/d/0Bxv0SsvibDMTdGY0VEQzSGZnelU/view?resourcekey=0-twRy7ZBMfpwWVPpIrYm3rA)_  

**Author**: [Jenny Tyler and Chris Oxlade](https://github.com/marcusjobb/UsborneBooks)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)  

## Story

If you think you're a good spy, try this.

The computer will print the numbers 1 to 9 on your screen. Watch them like a hawk while you press a key (any one will do). One of them moves, but which? When you think you know, press a key again and tell the computer.

Bet your powers of observation aren't as good as you thought.

## Pseudocode

```plaintext
SET score = 0
LOOP forever
    PLACE numbers 1-9 at random positions on screen
    DISPLAY the numbers
    WAIT for keypress
    PICK one number at random to move
    PICK a second number N from 1 to 9
    MOVE it one step left if N is 1-5, right if N is 6-9
    REDRAW the numbers
    WAIT for keypress
    ASK "WHICH NUMBER MOVED"
    IF correct THEN
        PRINT "WELL SPIED!", increase score
        PRINT score, wait for keypress, loop again
    ELSE
        PRINT "WRONG - END OF GO", correct answer, final score
        ASK "ANOTHER GO?"
        IF yes THEN restart with score reset ELSE end
    END IF
END LOOP
```

## Flowchart

```mermaid
flowchart TD
    Start --> Init[Set score to 0]
    Init --> Place[Place 9 numbers at random positions]
    Place --> Show[Display the numbers]
    Show --> Wait1[Wait for keypress]
    Wait1 --> Pick[Pick one number to move]
    Pick --> Move[Move it one step: left if N is 1-5, right if 6-9]
    Move --> Redraw[Redraw the numbers]
    Redraw --> Wait2[Wait for keypress]
    Wait2 --> Ask[Ask which number moved]
    Ask --> Check{Correct?}
    Check -->|Yes| Spied["Print: WELL SPIED!"]
    Spied --> Score[Increase and show score]
    Score --> Place
    Check -->|No| Wrong["Print: WRONG - END OF GO"]
    Wrong --> Final[Show correct answer and final score]
    Final --> Again{Another go?}
    Again -->|Yes| Init
    Again -->|No| End[End]
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- zx81 ok -->

```basic
10 DIM X(9)
20 DIM Y(9)
30 LET P=0
40 FOR I=1 TO 9
50 GOSUB 500
60 LET X(I)=N+3
70 GOSUB 500
80 LET Y(I)=N+3
90 NEXT I
100 GOSUB 600
110 GOSUB 400
120 GOSUB 500
130 LET M=N
140 GOSUB 500
150 LET X(M)=X(M)+SGN (N-5.1)
160 GOSUB 600
170 GOSUB 400
180 CLS
190 PRINT "WHICH NUMBER MOVED"
200 INPUT A
210 IF A<>M THEN GOTO 300
220 CLS
230 PRINT "WELL SPIED"
240 LET P=P+1
250 PRINT "YOU NOW HAVE ";P;" POINTS"
260 PRINT
270 PRINT "PRESS A KEY"
280 GOSUB 400
290 GOTO 40
300 CLS
310 PRINT "WRONG - END OF GO"
320 PRINT "CORRECT ANSWER WAS ";M
330 PRINT "YOU SCORED ";P;" POINTS"
340 PRINT "ANOTHER GO? (Y/N)"
350 INPUT A$
360 IF A$="Y" THEN RUN
370 STOP
400 LET I$=INKEY$
410 IF I$="" THEN GOTO 400
420 RETURN
500 LET N=INT (RND*9)+1
510 RETURN
600 CLS
610 FOR I=1 TO 9
620 PRINT AT Y(I),X(I);I
630 NEXT I
640 RETURN
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;

class SpyEyes
{
    static readonly Random rnd = new Random();
    static readonly int[] x = new int[10]; // Index 1-9, like the book
    static readonly int[] y = new int[10];

    static void Main()
    {
        Console.WriteLine("SPY EYES");
        Console.WriteLine("Watch the numbers. Press Enter and one of them moves.");
        Console.WriteLine("Press Enter again, then say which one. Press Enter to start.");
        if (!WaitForKey()) return;

        int points = 0;

        while (true)
        {
            for (int i = 1; i <= 9; i++)
            {
                x[i] = RandomNumber() + 3;
                y[i] = RandomNumber() + 3;
            }

            ShowNumbers();
            if (!WaitForKey()) return;

            int moved = RandomNumber();
            int n = RandomNumber();
            x[moved] += Math.Sign(n - 5.1); // 1-5 moves left, 6-9 moves right

            ShowNumbers();
            if (!WaitForKey()) return;

            ClearScreen();
            Console.WriteLine();
            Console.WriteLine("WHICH NUMBER MOVED");
            int? answer = ReadNumber();
            if (answer is null) return;

            if (answer == moved)
            {
                ClearScreen();
                Console.WriteLine();
                Console.WriteLine("WELL SPIED!");
                points++;
                Console.WriteLine($"YOU NOW HAVE {points} POINTS");
                Console.WriteLine();
                Console.WriteLine("PRESS A KEY");
                if (!WaitForKey()) return;
                continue;
            }

            ClearScreen();
            Console.WriteLine();
            Console.WriteLine();
            Console.WriteLine("WRONG - END OF GO");
            Console.WriteLine($"CORRECT ANSWER WAS {moved}");
            Console.WriteLine($"YOU SCORED {points} POINTS");
            Console.WriteLine("ANOTHER GO? (Y/N)");
            string? again = Console.ReadLine();
            if (again is null || again.Trim().ToUpper() != "Y") return;
            points = 0;
        }
    }

    static int RandomNumber() => rnd.Next(1, 10); // 1-9

    static void ShowNumbers()
    {
        ClearScreen();
        // Later numbers are drawn on top of earlier ones, like PRINT TAB in the book
        var screen = new char[14, 14];
        for (int row = 0; row < 14; row++)
            for (int col = 0; col < 14; col++)
                screen[row, col] = ' ';

        for (int i = 1; i <= 9; i++)
            screen[y[i], x[i]] = (char)('0' + i);

        for (int row = 0; row < 14; row++)
        {
            var line = new char[14];
            for (int col = 0; col < 14; col++) line[col] = screen[row, col];
            Console.WriteLine(new string(line).TrimEnd());
        }
        Console.WriteLine("(PRESS ENTER)");
    }

    static bool WaitForKey() => Console.ReadLine() is not null;

    static int? ReadNumber()
    {
        while (true)
        {
            Console.Write("? ");
            string? line = Console.ReadLine();
            if (line is null) return null; // No more input: give up quietly
            if (int.TryParse(line.Trim(), out int number)) return number;
            Console.WriteLine("Please type a number.");
        }
    }

    static void ClearScreen() => Console.Write("\x1b[2J\x1b[H");
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `NumberField` owns the nine numbers and knows how to scatter, move and draw them. `SpyEyesGame` runs the rounds and keeps the score, and the keyboard hides behind `IPlayerInput`. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same game.

#### Program.cs

```csharp
// Pick a seed to replay the same game: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new SpyEyesGame(new NumberField(random), new ConsoleInput(), random);
game.Run();
```

#### SpyEyesGame.cs

```csharp
// The game loop: show, move one number, ask which one moved.
public class SpyEyesGame(NumberField field, IPlayerInput input, Random random)
{
    public void Run()
    {
        Console.WriteLine("SPY EYES");
        Console.WriteLine("Watch the numbers. Press Enter and one of them moves.");
        Console.WriteLine("Press Enter again, then say which one. Press Enter to start.");
        if (!input.WaitForKey()) return;

        while (true)
        {
            int points = PlayUntilWrong();
            if (points < 0) return; // No more input

            Console.WriteLine("ANOTHER GO? (Y/N)");
            if (!input.AnswersYes()) return;
        }
    }

    // Returns the score, or -1 if the input ran out
    private int PlayUntilWrong()
    {
        int points = 0;

        while (true)
        {
            field.Scatter();
            Show();
            if (!input.WaitForKey()) return -1;

            int moved = field.MoveOne(random);
            Show();
            if (!input.WaitForKey()) return -1;

            Screen.Clear();
            Console.WriteLine();
            Console.WriteLine("WHICH NUMBER MOVED");
            int? answer = input.AskForNumber();
            if (answer is null) return -1;

            Screen.Clear();
            if (answer != moved)
            {
                Console.WriteLine();
                Console.WriteLine();
                Console.WriteLine("WRONG - END OF GO");
                Console.WriteLine($"CORRECT ANSWER WAS {moved}");
                Console.WriteLine($"YOU SCORED {points} POINTS");
                return points;
            }

            points++;
            Console.WriteLine();
            Console.WriteLine("WELL SPIED!");
            Console.WriteLine($"YOU NOW HAVE {points} POINTS");
            Console.WriteLine();
            Console.WriteLine("PRESS A KEY");
            if (!input.WaitForKey()) return -1;
        }
    }

    private void Show()
    {
        Screen.Clear();
        foreach (string line in field.Render())
            Console.WriteLine(line);
        Console.WriteLine("(PRESS ENTER)");
    }
}
```

#### NumberField.cs

```csharp
// Nine numbers scattered over a small patch of screen.
public class NumberField(Random random)
{
    private const int Size = 14;
    private readonly int[] column = new int[10]; // Index 1-9, like the book
    private readonly int[] row = new int[10];

    public void Scatter()
    {
        for (int number = 1; number <= 9; number++)
        {
            column[number] = random.Next(1, 10) + 3;
            row[number] = random.Next(1, 10) + 3;
        }
    }

    // Moves one number a step left or right and returns which one it was
    public int MoveOne(Random dice)
    {
        int moved = dice.Next(1, 10);
        int n = dice.Next(1, 10);
        column[moved] += Math.Sign(n - 5.1); // 1-5 moves left, 6-9 moves right
        return moved;
    }

    // Later numbers cover earlier ones, just like PRINT TAB in the book
    public IEnumerable<string> Render()
    {
        var screen = new char[Size][];
        for (int r = 0; r < Size; r++)
            screen[r] = new string(' ', Size).ToCharArray();

        for (int number = 1; number <= 9; number++)
            screen[row[number]][column[number]] = (char)('0' + number);

        return screen.Select(line => new string(line).TrimEnd());
    }
}
```

#### Screen.cs

```csharp
public static class Screen
{
    // ANSI escape codes: clear the screen and move the cursor home
    public static void Clear() => Console.Write("\x1b[2J\x1b[H");
}
```

#### IPlayerInput.cs

```csharp
// What the game needs from the player. Where it comes from
// (keyboard, test, a very sharp-eyed spy) is somebody else's problem.
public interface IPlayerInput
{
    // False when there is no more input
    bool WaitForKey();

    // Null when there is no more input
    int? AskForNumber();

    bool AnswersYes();
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public bool WaitForKey() => Console.ReadLine() is not null;

    public int? AskForNumber()
    {
        while (true)
        {
            Console.Write("? ");
            string? line = Console.ReadLine();
            if (line is null) return null;
            if (int.TryParse(line.Trim(), out int number)) return number;
            Console.WriteLine("Please type a number.");
        }
    }

    public bool AnswersYes() => Console.ReadLine()?.Trim().ToUpper() == "Y";
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import random


def clear_screen():
    print("\x1b[2J\x1b[H", end="")


def random_number():
    return random.randint(1, 9)


def show_numbers(x, y):
    clear_screen()
    # Later numbers are drawn on top of earlier ones, like PRINT TAB in the book
    screen = [[" "] * 14 for _ in range(14)]
    for i in range(1, 10):
        screen[y[i]][x[i]] = str(i)
    for row in screen:
        print("".join(row).rstrip())
    print("(PRESS ENTER)")


def wait_for_key():
    try:
        input()
        return True
    except EOFError:
        return False


def read_number():
    while True:
        try:
            line = input("? ")
        except EOFError:
            return None  # No more input: give up quietly
        try:
            return int(line.strip())
        except ValueError:
            print("Please type a number.")


def spy_eyes():
    print("SPY EYES")
    print("Watch the numbers. Press Enter and one of them moves.")
    print("Press Enter again, then say which one. Press Enter to start.")
    if not wait_for_key():
        return

    points = 0
    x = [0] * 10  # Index 1-9, like the book
    y = [0] * 10

    while True:
        for i in range(1, 10):
            x[i] = random_number() + 3
            y[i] = random_number() + 3

        show_numbers(x, y)
        if not wait_for_key():
            return

        moved = random_number()
        n = random_number()
        x[moved] += -1 if n <= 5 else 1  # SGN(N-5.1): 1-5 left, 6-9 right

        show_numbers(x, y)
        if not wait_for_key():
            return

        clear_screen()
        print()
        print("WHICH NUMBER MOVED")
        answer = read_number()
        if answer is None:
            return

        if answer == moved:
            clear_screen()
            print()
            print("WELL SPIED!")
            points += 1
            print(f"YOU NOW HAVE {points} POINTS")
            print()
            print("PRESS A KEY")
            if not wait_for_key():
                return
            continue

        clear_screen()
        print()
        print()
        print("WRONG - END OF GO")
        print(f"CORRECT ANSWER WAS {moved}")
        print(f"YOU SCORED {points} POINTS")
        print("ANOTHER GO? (Y/N)")
        try:
            again = input()
        except EOFError:
            return
        if again.strip().upper() != "Y":
            return
        points = 0


if __name__ == "__main__":
    spy_eyes()
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class SpyEyes {
    static final Random rnd = new Random();
    static final Scanner scanner = new Scanner(System.in);
    static final int[] x = new int[10]; // Index 1-9, like the book
    static final int[] y = new int[10];

    public static void main(String[] args) {
        System.out.println("SPY EYES");
        System.out.println("Watch the numbers. Press Enter and one of them moves.");
        System.out.println("Press Enter again, then say which one. Press Enter to start.");
        if (!waitForKey()) return;

        int points = 0;

        while (true) {
            for (int i = 1; i <= 9; i++) {
                x[i] = randomNumber() + 3;
                y[i] = randomNumber() + 3;
            }

            showNumbers();
            if (!waitForKey()) return;

            int moved = randomNumber();
            int n = randomNumber();
            x[moved] += n <= 5 ? -1 : 1; // SGN(N-5.1): 1-5 left, 6-9 right

            showNumbers();
            if (!waitForKey()) return;

            clearScreen();
            System.out.println();
            System.out.println("WHICH NUMBER MOVED");
            Integer answer = readNumber();
            if (answer == null) return;

            if (answer == moved) {
                clearScreen();
                System.out.println();
                System.out.println("WELL SPIED!");
                points++;
                System.out.println("YOU NOW HAVE " + points + " POINTS");
                System.out.println();
                System.out.println("PRESS A KEY");
                if (!waitForKey()) return;
                continue;
            }

            clearScreen();
            System.out.println();
            System.out.println();
            System.out.println("WRONG - END OF GO");
            System.out.println("CORRECT ANSWER WAS " + moved);
            System.out.println("YOU SCORED " + points + " POINTS");
            System.out.println("ANOTHER GO? (Y/N)");
            if (!scanner.hasNextLine()) return;
            if (!scanner.nextLine().trim().equalsIgnoreCase("Y")) return;
            points = 0;
        }
    }

    static int randomNumber() {
        return rnd.nextInt(9) + 1; // 1-9
    }

    static void showNumbers() {
        clearScreen();
        // Later numbers are drawn on top of earlier ones, like PRINT TAB in the book
        char[][] screen = new char[14][14];
        for (char[] row : screen) java.util.Arrays.fill(row, ' ');
        for (int i = 1; i <= 9; i++)
            screen[y[i]][x[i]] = (char) ('0' + i);
        for (char[] row : screen)
            System.out.println(new String(row).stripTrailing());
        System.out.println("(PRESS ENTER)");
    }

    static boolean waitForKey() {
        if (!scanner.hasNextLine()) return false;
        scanner.nextLine();
        return true;
    }

    static Integer readNumber() {
        while (true) {
            System.out.print("? ");
            if (!scanner.hasNextLine()) return null; // No more input: give up quietly
            try {
                return Integer.parseInt(scanner.nextLine().trim());
            } catch (NumberFormatException e) {
                System.out.println("Please type a number.");
            }
        }
    }

    static void clearScreen() {
        System.out.print("\u001b[2J\u001b[H");
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same game.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same game: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        SpyEyesGame game = new SpyEyesGame(new NumberField(random), new ConsoleInput(), random);
        game.run();
    }
}
```

#### SpyEyesGame.java

```java
import java.util.Random;

// The game loop: show, move one number, ask which one moved.
public class SpyEyesGame {
    private final NumberField field;
    private final PlayerInput input;
    private final Random random;

    public SpyEyesGame(NumberField field, PlayerInput input, Random random) {
        this.field = field;
        this.input = input;
        this.random = random;
    }

    public void run() {
        System.out.println("SPY EYES");
        System.out.println("Watch the numbers. Press Enter and one of them moves.");
        System.out.println("Press Enter again, then say which one. Press Enter to start.");
        if (!input.waitForKey()) return;

        while (true) {
            int points = playUntilWrong();
            if (points < 0) return; // No more input

            System.out.println("ANOTHER GO? (Y/N)");
            if (!input.answersYes()) return;
        }
    }

    // Returns the score, or -1 if the input ran out
    private int playUntilWrong() {
        int points = 0;

        while (true) {
            field.scatter();
            show();
            if (!input.waitForKey()) return -1;

            int moved = field.moveOne(random);
            show();
            if (!input.waitForKey()) return -1;

            Screen.clear();
            System.out.println();
            System.out.println("WHICH NUMBER MOVED");
            Integer answer = input.askForNumber();
            if (answer == null) return -1;

            Screen.clear();
            if (answer != moved) {
                System.out.println();
                System.out.println();
                System.out.println("WRONG - END OF GO");
                System.out.println("CORRECT ANSWER WAS " + moved);
                System.out.println("YOU SCORED " + points + " POINTS");
                return points;
            }

            points++;
            System.out.println();
            System.out.println("WELL SPIED!");
            System.out.println("YOU NOW HAVE " + points + " POINTS");
            System.out.println();
            System.out.println("PRESS A KEY");
            if (!input.waitForKey()) return -1;
        }
    }

    private void show() {
        Screen.clear();
        for (String line : field.render())
            System.out.println(line);
        System.out.println("(PRESS ENTER)");
    }
}
```

#### NumberField.java

```java
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.Random;

// Nine numbers scattered over a small patch of screen.
public class NumberField {
    private static final int SIZE = 14;
    private final int[] column = new int[10]; // Index 1-9, like the book
    private final int[] row = new int[10];
    private final Random random;

    public NumberField(Random random) {
        this.random = random;
    }

    public void scatter() {
        for (int number = 1; number <= 9; number++) {
            column[number] = random.nextInt(9) + 1 + 3;
            row[number] = random.nextInt(9) + 1 + 3;
        }
    }

    // Moves one number a step left or right and returns which one it was
    public int moveOne(Random dice) {
        int moved = dice.nextInt(9) + 1;
        int n = dice.nextInt(9) + 1;
        column[moved] += n <= 5 ? -1 : 1; // SGN(N-5.1): 1-5 left, 6-9 right
        return moved;
    }

    // Later numbers cover earlier ones, just like PRINT TAB in the book
    public List<String> render() {
        char[][] screen = new char[SIZE][SIZE];
        for (char[] line : screen) Arrays.fill(line, ' ');
        for (int number = 1; number <= 9; number++)
            screen[row[number]][column[number]] = (char) ('0' + number);

        List<String> lines = new ArrayList<>();
        for (char[] line : screen) lines.add(new String(line).stripTrailing());
        return lines;
    }
}
```

#### Screen.java

```java
public final class Screen {
    private Screen() {
    }

    // ANSI escape codes: clear the screen and move the cursor home
    public static void clear() {
        System.out.print("\u001b[2J\u001b[H");
    }
}
```

#### PlayerInput.java

```java
// What the game needs from the player. Where it comes from
// (keyboard, test, a very sharp-eyed spy) is somebody else's problem.
public interface PlayerInput {
    // False when there is no more input
    boolean waitForKey();

    // Null when there is no more input
    Integer askForNumber();

    boolean answersYes();
}
```

#### ConsoleInput.java

```java
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public boolean waitForKey() {
        if (!scanner.hasNextLine()) return false;
        scanner.nextLine();
        return true;
    }

    @Override
    public Integer askForNumber() {
        while (true) {
            System.out.print("? ");
            if (!scanner.hasNextLine()) return null;
            try {
                return Integer.parseInt(scanner.nextLine().trim());
            } catch (NumberFormatException e) {
                System.out.println("Please type a number.");
            }
        }
    }

    @Override
    public boolean answersYes() {
        return scanner.hasNextLine() && scanner.nextLine().trim().equalsIgnoreCase("Y");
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
#include <random>
#include <optional>

std::mt19937 rng(std::random_device{}());
int x[10], y[10]; // Index 1-9, like the book

int randomNumber() {
    return std::uniform_int_distribution<int>(1, 9)(rng);
}

void clearScreen() {
    std::cout << "\x1b[2J\x1b[H";
}

void showNumbers() {
    clearScreen();
    // Later numbers are drawn on top of earlier ones, like PRINT TAB in the book
    std::string screen[14];
    for (auto& row : screen) row = std::string(14, ' ');
    for (int i = 1; i <= 9; i++)
        screen[y[i]][x[i]] = static_cast<char>('0' + i);
    for (auto& row : screen) {
        std::string line = row;
        line.erase(line.find_last_not_of(' ') + 1);
        std::cout << line << "\n";
    }
    std::cout << "(PRESS ENTER)" << std::endl;
}

bool waitForKey() {
    std::string line;
    return static_cast<bool>(std::getline(std::cin, line));
}

std::optional<int> readNumber() {
    std::string line;
    while (true) {
        std::cout << "? " << std::flush;
        if (!std::getline(std::cin, line)) return std::nullopt; // No more input: give up quietly
        try {
            size_t used = 0;
            int number = std::stoi(line, &used);
            if (line.find_first_not_of(" \t\r", used) == std::string::npos) return number;
        } catch (...) {
        }
        std::cout << "Please type a number." << std::endl;
    }
}

int main() {
    std::cout << "SPY EYES\n";
    std::cout << "Watch the numbers. Press Enter and one of them moves.\n";
    std::cout << "Press Enter again, then say which one. Press Enter to start." << std::endl;
    if (!waitForKey()) return 0;

    int points = 0;

    while (true) {
        for (int i = 1; i <= 9; i++) {
            x[i] = randomNumber() + 3;
            y[i] = randomNumber() + 3;
        }

        showNumbers();
        if (!waitForKey()) return 0;

        int moved = randomNumber();
        int n = randomNumber();
        x[moved] += n <= 5 ? -1 : 1; // SGN(N-5.1): 1-5 left, 6-9 right

        showNumbers();
        if (!waitForKey()) return 0;

        clearScreen();
        std::cout << "\nWHICH NUMBER MOVED\n";
        std::optional<int> answer = readNumber();
        if (!answer) return 0;

        if (*answer == moved) {
            clearScreen();
            points++;
            std::cout << "\nWELL SPIED!\n";
            std::cout << "YOU NOW HAVE " << points << " POINTS\n";
            std::cout << "\nPRESS A KEY" << std::endl;
            if (!waitForKey()) return 0;
            continue;
        }

        clearScreen();
        std::cout << "\n\nWRONG - END OF GO\n";
        std::cout << "CORRECT ANSWER WAS " << moved << "\n";
        std::cout << "YOU SCORED " << points << " POINTS\n";
        std::cout << "ANOTHER GO? (Y/N)" << std::endl;
        std::string again;
        if (!std::getline(std::cin, again)) return 0;
        if (again != "Y" && again != "y") return 0;
        points = 0;
    }
}
```

</details>

## Explanation

Nine numbers are scattered across the screen. After you look them over and press a key, one number silently shifts one step to the left or right. Press a key again, then guess which number moved. Guess right and your score climbs; guess wrong and the round ends with your final score.

The book picks the direction with `SGN(N-5.1)`, where N is a second number from 1 to 9, so a number moves left five times out of nine. Numbers can land on top of each other, just as in the book, so now and then the one that moved was hiding under another. The book waits for any key with `INKEY$`; the modern versions wait for Enter instead.

The ZX-81 listing is converted by hand from the book's standard BASIC so that it runs on a real ZX-81: one statement per line (the ZX-81 has no `:`), `RND` instead of `RND(1)`, `PRINT AT row,column` instead of `TAB(x,y)`, and no `!`, which the ZX-81 character set lacks. It was run on the real ZX-81 ROM in the ZEsarUX emulator.

## Challenges

1. **High score**: Keep track of the best score across rounds, as the book itself suggests.
2. **Harder mode**: Move two numbers instead of one.
3. **Timer**: Limit how long you have to observe the numbers before they can move.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spy Games](./).
