# Seance

**Book**: _[Creepy Computer Games](https://drive.google.com/file/d/0Bxv0SsvibDMTRUl3SFRONGN0MFk/view?resourcekey=0-kcOvkkPmrMYcDp7xGzxcdg)_   
**Author**: [Brendon Kavanagh, Colin Reynolds, Val Robinson, Alan Ramsey, Keith Campbell, Chris Oxlade](https://github.com/marcusjobb/UsborneBooks)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)  

---

## Story

You’ve dimmed the lights. The candles flicker.
The computer screen glows softly as you type the first words of the séance program...

Suddenly, letters begin to appear — **messages from the spirits**!
They whisper cryptic phrases through your machine, one letter at a time.
Your task is to remember the letters and type them back in the correct order.

But beware: **mistakes make the spirits angry**.
Too many, and something terrible will happen — the screen will shake, the lights will flicker,
and cold, clammy hands might reach out for you...

Can you keep calm long enough to please the spirits?

---

## Controls

Watch the stars. Each star lights up next to a letter in the ring, one after another.
When the stars have stopped, type the letters in the same order and press Enter.

- Upper or lower case both work.
- Add `--plain` when you start the program (for example `python3 seance.py --plain`) to turn off the screen clearing and the waiting. It is only meant for testing.
- Three wrong answers and the spirits take you. Reach a score of 50 and they leave you in peace.

---

## Pseudocode

```plaintext
SET score = 0
SET anger = 0

LOOP:
    DRAW the ring of 26 letters around the square
    PICK a random length N between 3 and 6
    SET message to nothing
    REPEAT N times:
        PICK a random letter number L between 1 and 26
        ADD that letter to message
        FIND the star square next to the letter:
            1-8 = top, 9-13 = right, 14-21 = bottom, 22-26 = left
        SHOW a star there, WAIT a moment, then ERASE it
    END REPEAT

    ASK the player to type the letters
    IF answer = message THEN
        ADD N to score
        IF score >= 50 THEN
            PRINT "THE SPIRITS HAVE GONE"
            STOP
        CONTINUE LOOP
    END IF

    ADD 1 to anger
    IF anger = 1 THEN PRINT "THE TABLE BEGINS TO SHAKE"
    IF anger = 2 THEN PRINT "THE LIGHT BULB SHATTERS"
    IF anger = 3 THEN
        PRINT "A PAIR OF CLAMMY HANDS GRASPS YOUR NECK!"
        STOP
    END IF
    WAIT a while, then START OVER with a new message
END LOOP
```

---

## Flowchart

```mermaid
flowchart TD
    A[Start: score = 0, anger = 0] --> B[Draw the ring of letters]
    B --> C["Pick N = 3 to 6 random letters"]
    C --> D[Show a star next to each letter, one at a time]
    D --> E[Ask the player to type the letters]
    E --> F{Same as the message?}
    F -->|Yes| G[score = score + N]
    G --> H{score >= 50?}
    H -->|Yes| I["Print: THE SPIRITS HAVE GONE"]
    H -->|No| B
    F -->|No| J[anger = anger + 1]
    J --> K{anger = 3?}
    K -->|Yes| L["Print: A PAIR OF CLAMMY HANDS GRASPS YOUR NECK!"]
    K -->|No| M[Print the spirits' reaction and wait]
    M --> B
    I --> N[End]
    L --> N
```

---

## Code

---

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 LET S=0
20 LET G=0
30 LET CS=37
40 CLS
50 PRINT
60 PRINT TAB(8);"SEANCE"
70 FOR I=1 TO 8
80 LET X=6+I
90 LET Y=5
100 LET A$=CHR$(CS+I)
110 GOSUB 710
120 LET Y=11
130 LET A$=CHR$(CS+22-I)
140 GOSUB 710
150 NEXT I
160 FOR I=1 TO 5
170 LET X=5
180 LET Y=5+I
190 LET A$=CHR$(CS+27-I)
200 GOSUB 710
210 LET X=16
220 LET A$=CHR$(CS+8+I)
230 GOSUB 710
240 NEXT I
250 LET P$=""
260 LET N=INT(RND*4+3)
270 FOR I=1 TO N
280 LET A$="*"
290 LET L=INT(RND*26+1)
300 LET S$=CHR$(CS+L)
310 LET P$=P$+S$
320 LET D=4
330 IF L<22 THEN LET D=3
340 IF L<14 THEN LET D=2
350 IF L<9 THEN LET D=1
360 GOTO 340+30*D
370 LET Y=6
380 LET X=L+6
390 GOTO 480
400 LET X=15
410 LET Y=L-3
420 GOTO 480
430 LET Y=10
440 LET X=28-L
450 GOTO 480
460 LET X=6
470 LET Y=32-L
480 GOSUB 710
490 FOR T=1 TO 20
500 NEXT T
510 LET A$=" "
520 GOSUB 710
530 NEXT I
540 LET A$=""
550 LET X=0
560 LET Y=13
570 GOSUB 710
580 INPUT R$
590 IF R$=P$ THEN GOTO 670
600 LET G=G+1
610 IF G=1 THEN PRINT "THE TABLE BEGINS TO SHAKE"
620 IF G=2 THEN PRINT "THE LIGHT BULB SHATTERS"
630 IF G=3 THEN GOTO 730
640 FOR T=1 TO 100
650 NEXT T
660 GOTO 40
670 LET S=S+N
680 IF S<50 THEN GOTO 40
690 PRINT "THE SPIRITS HAVE GONE"
700 STOP
710 PRINT AT Y,X;A$;
720 RETURN
730 PRINT "A PAIR OF CLAMMY HANDS GRASPS YOUR NECK!"
740 STOP
```

</details>

---

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
const int CS = 64; // 'A' is character 65, so CS + 1 is 'A' (the ZX81 uses 37)
const int Width = 32, Height = 14;

// No screen clearing and no waiting: handy for testing
bool plain = args.Contains("--plain");

var random = new Random();
var screen = new char[Height][];

char Letter(int n) => (char)(CS + n);

void Wait(int milliseconds)
{
    if (!plain) Thread.Sleep(milliseconds);
}

void ClearScreen()
{
    for (int row = 0; row < Height; row++) screen[row] = new string(' ', Width).ToCharArray();
}

void Put(int y, int x, string text) // PRINT AT Y,X;A$
{
    for (int i = 0; i < text.Length; i++) screen[y][x + i] = text[i];
}

void Show()
{
    if (!plain) Console.Write("\u001b[2J\u001b[H");
    else Console.WriteLine();
    foreach (var row in screen) Console.WriteLine(new string(row).TrimEnd());
}

(int Y, int X) StarPosition(int l)
{
    if (l < 9) return (6, l + 6);    // inside the top row
    if (l < 14) return (l - 3, 15);  // inside the right side
    if (l < 22) return (10, 28 - l); // inside the bottom row
    return (32 - l, 6);              // inside the left side
}

void DrawRing()
{
    Put(1, 8, "SEANCE");
    for (int i = 1; i <= 8; i++)
    {
        Put(5, 6 + i, Letter(i).ToString());
        Put(11, 6 + i, Letter(22 - i).ToString());
    }
    for (int i = 1; i <= 5; i++)
    {
        Put(5 + i, 5, Letter(27 - i).ToString());
        Put(5 + i, 16, Letter(8 + i).ToString());
    }
}

int score = 0;
int anger = 0;

while (true)
{
    ClearScreen();
    DrawRing();

    string message = "";
    int n = random.Next(3, 7);
    for (int i = 0; i < n; i++)
    {
        int l = random.Next(1, 27);
        message += Letter(l);
        var (y, x) = StarPosition(l);
        Put(y, x, "*");
        Show();
        Wait(400);
        Put(y, x, " ");
        Show();
        Wait(150);
    }

    Console.Write("> ");
    string? line = Console.ReadLine();
    if (line is null) return; // No more input: leave the spirits in peace

    if (line.Trim().ToUpperInvariant() == message)
    {
        score += n;
        if (score >= 50)
        {
            Console.WriteLine("THE SPIRITS HAVE GONE");
            return;
        }
        continue;
    }

    anger++;
    if (anger == 1) Console.WriteLine("THE TABLE BEGINS TO SHAKE");
    if (anger == 2) Console.WriteLine("THE LIGHT BULB SHATTERS");
    if (anger == 3)
    {
        Console.WriteLine("A PAIR OF CLAMMY HANDS GRASPS YOUR NECK!");
        return;
    }
    Wait(2000);
}
```

</details>

---

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `SeanceGame` runs the rounds, `MessageMaker` dreams up what the spirits say, `Ring` knows where every letter and star belongs, `Spirits` get angrier with each mistake, and `Screen` draws it all. The keyboard hides behind `IPlayerInput`. It is longer than the straight conversion. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same séance. Add `--plain` to skip the screen clearing and the waiting.

#### Program.cs

```csharp
// Pick a seed to replay the same séance: dotnet run -- 42
// Add --plain for no screen clearing and no waiting: dotnet run -- 42 --plain
bool plain = args.Contains("--plain");
string? seedText = args.FirstOrDefault(a => int.TryParse(a, out _));
var random = seedText is null ? new Random() : new Random(int.Parse(seedText));

var game = new SeanceGame(new MessageMaker(random), new Screen(plain), new ConsoleInput());
game.Run();
```

#### SeanceGame.cs

```csharp
// The game loop: watch the stars, type the letters, and keep the spirits calm.
public class SeanceGame(MessageMaker maker, Screen screen, IPlayerInput input)
{
    private const int ScoreToWin = 50;

    private readonly Spirits spirits = new();
    private int score;

    public void Run()
    {
        while (true)
        {
            var message = maker.Next();
            ShowMessage(message);

            string? answer = input.AskForAnswer();
            if (answer is null) return; // No more input: leave the spirits in peace

            if (answer == message.Text)
            {
                score += message.Length;
                if (score >= ScoreToWin)
                {
                    Console.WriteLine("THE SPIRITS HAVE GONE");
                    return;
                }
                continue;
            }

            Console.WriteLine(spirits.GetAngry());
            if (spirits.AreFurious) return;
            screen.Pause(2000);
        }
    }

    private void ShowMessage(Message message)
    {
        screen.Clear();
        Ring.DrawOn(screen);

        foreach (int number in message.Numbers)
        {
            var star = Ring.StarFor(number);
            screen.Put(star, "*");
            screen.Show();
            screen.Pause(400);
            screen.Put(star, " ");
            screen.Show();
            screen.Pause(150);
        }
    }
}
```

#### MessageMaker.cs

```csharp
// Makes up a message of three to six random letters
public class MessageMaker(Random random)
{
    public Message Next()
    {
        int length = random.Next(3, 7);
        var numbers = Enumerable.Range(0, length).Select(_ => random.Next(1, 27)).ToList();
        return new Message(numbers);
    }
}
```

#### Message.cs

```csharp
// What the spirits spell: letter numbers 1-26, in order
public record Message(IReadOnlyList<int> Numbers)
{
    public int Length => Numbers.Count;

    public string Text => string.Concat(Numbers.Select(Ring.Letter));
}
```

#### Spirits.cs

```csharp
// The spirits get angrier with every mistake
public class Spirits
{
    private int anger;

    public bool AreFurious => anger >= 3;

    public string GetAngry()
    {
        anger++;
        return anger switch
        {
            1 => "THE TABLE BEGINS TO SHAKE",
            2 => "THE LIGHT BULB SHATTERS",
            _ => "A PAIR OF CLAMMY HANDS GRASPS YOUR NECK!"
        };
    }
}
```

#### Ring.cs

```csharp
// The 26 letters of the alphabet sit in a ring around a square.
// A spirit's message lights up a star just inside the ring, next to the letter.
public static class Ring
{
    private const int FirstLetterCode = 64; // 'A' is 65, so 64 + 1 is 'A' (the ZX81 uses 37)

    public static char Letter(int number) => (char)(FirstLetterCode + number);

    // Number 1-26 is the letter's place in the alphabet
    public static Position StarFor(int number) => number switch
    {
        < 9 => new Position(6, number + 6),     // inside the top row
        < 14 => new Position(number - 3, 15),   // inside the right side
        < 22 => new Position(10, 28 - number),  // inside the bottom row
        _ => new Position(32 - number, 6)       // inside the left side
    };

    public static void DrawOn(Screen screen)
    {
        screen.Put(1, 8, "SEANCE");
        for (int i = 1; i <= 8; i++)
        {
            screen.Put(5, 6 + i, Letter(i).ToString());
            screen.Put(11, 6 + i, Letter(22 - i).ToString());
        }
        for (int i = 1; i <= 5; i++)
        {
            screen.Put(5 + i, 5, Letter(27 - i).ToString());
            screen.Put(5 + i, 16, Letter(8 + i).ToString());
        }
    }
}
```

#### Screen.cs

```csharp
// A small text screen. Draw on it with Put, then Show it.
public class Screen(bool plain)
{
    private const int Width = 32, Height = 14;

    private readonly char[][] cells = NewCells();

    private static char[][] NewCells() =>
        Enumerable.Range(0, Height).Select(_ => new string(' ', Width).ToCharArray()).ToArray();

    public void Clear()
    {
        foreach (var row in cells) Array.Fill(row, ' ');
    }

    public void Put(int row, int column, string text)
    {
        for (int i = 0; i < text.Length; i++) cells[row][column + i] = text[i];
    }

    public void Put(Position position, string text) => Put(position.Row, position.Column, text);

    public void Show()
    {
        if (!plain) Console.Write("\u001b[2J\u001b[H");
        else Console.WriteLine();
        foreach (var row in cells) Console.WriteLine(new string(row).TrimEnd());
    }

    // Plain mode never waits
    public void Pause(int milliseconds)
    {
        if (!plain) Thread.Sleep(milliseconds);
    }
}
```

#### Position.cs

```csharp
// A place on the screen, like the Y and X in PRINT AT Y,X
public record Position(int Row, int Column);
```

#### IPlayerInput.cs

```csharp
// The game only needs "give me an answer". Where it comes from
// (keyboard, test, a lost medium) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    string? AskForAnswer();
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public string? AskForAnswer()
    {
        Console.Write("> ");
        string? line = Console.ReadLine();
        return line?.Trim().ToUpperInvariant();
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
import time

CS = 64  # 'A' is character 65, so CS + 1 is 'A' (the ZX81 uses 37)
WIDTH, HEIGHT = 32, 14

# No screen clearing and no waiting: handy for testing
plain = "--plain" in sys.argv

screen = []


def letter(n):
    return chr(CS + n)


def wait(seconds):
    if not plain:
        time.sleep(seconds)


def clear_screen():
    global screen
    screen = [[" "] * WIDTH for _ in range(HEIGHT)]


def put(y, x, text):  # PRINT AT Y,X;A$
    for i, c in enumerate(text):
        screen[y][x + i] = c


def show():
    print("" if plain else "\033[2J\033[H", end="")
    for row in screen:
        print("".join(row).rstrip())
    sys.stdout.flush()


def star_position(l):
    if l < 9:
        return 6, l + 6     # inside the top row
    if l < 14:
        return l - 3, 15    # inside the right side
    if l < 22:
        return 10, 28 - l   # inside the bottom row
    return 32 - l, 6        # inside the left side


def draw_ring():
    put(1, 8, "SEANCE")
    for i in range(1, 9):
        put(5, 6 + i, letter(i))
        put(11, 6 + i, letter(22 - i))
    for i in range(1, 6):
        put(5 + i, 5, letter(27 - i))
        put(5 + i, 16, letter(8 + i))


def main():
    score = 0
    anger = 0

    while True:
        clear_screen()
        draw_ring()

        message = ""
        n = random.randint(3, 6)
        for _ in range(n):
            l = random.randint(1, 26)
            message += letter(l)
            y, x = star_position(l)
            put(y, x, "*")
            show()
            wait(0.4)
            put(y, x, " ")
            show()
            wait(0.15)

        try:
            answer = input("> ").strip().upper()
        except EOFError:
            return  # No more input: leave the spirits in peace

        if answer == message:
            score += n
            if score >= 50:
                print("THE SPIRITS HAVE GONE")
                return
            continue

        anger += 1
        if anger == 1:
            print("THE TABLE BEGINS TO SHAKE")
        if anger == 2:
            print("THE LIGHT BULB SHATTERS")
        if anger == 3:
            print("A PAIR OF CLAMMY HANDS GRASPS YOUR NECK!")
            return
        wait(2)


main()
```

</details>

---

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Arrays;
import java.util.Locale;
import java.util.Random;
import java.util.Scanner;

public class Seance {
    static final int CS = 64; // 'A' is character 65, so CS + 1 is 'A' (the ZX81 uses 37)
    static final int WIDTH = 32, HEIGHT = 14;

    static boolean plain = false; // No screen clearing and no waiting: handy for testing
    static final Random random = new Random();
    static final char[][] screen = new char[HEIGHT][WIDTH];

    static char letter(int n) {
        return (char) (CS + n);
    }

    static void pause(int milliseconds) {
        if (plain) return;
        try {
            Thread.sleep(milliseconds);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }

    static void clearScreen() {
        for (char[] row : screen) Arrays.fill(row, ' ');
    }

    static void put(int y, int x, String text) { // PRINT AT Y,X;A$
        for (int i = 0; i < text.length(); i++) screen[y][x + i] = text.charAt(i);
    }

    static void show() {
        if (!plain) System.out.print("\u001b[2J\u001b[H");
        else System.out.println();
        for (char[] row : screen) System.out.println(new String(row).stripTrailing());
        System.out.flush();
    }

    static int[] starPosition(int l) {
        if (l < 9) return new int[] {6, l + 6};     // inside the top row
        if (l < 14) return new int[] {l - 3, 15};   // inside the right side
        if (l < 22) return new int[] {10, 28 - l};  // inside the bottom row
        return new int[] {32 - l, 6};               // inside the left side
    }

    static void drawRing() {
        put(1, 8, "SEANCE");
        for (int i = 1; i <= 8; i++) {
            put(5, 6 + i, String.valueOf(letter(i)));
            put(11, 6 + i, String.valueOf(letter(22 - i)));
        }
        for (int i = 1; i <= 5; i++) {
            put(5 + i, 5, String.valueOf(letter(27 - i)));
            put(5 + i, 16, String.valueOf(letter(8 + i)));
        }
    }

    public static void main(String[] args) {
        plain = Arrays.asList(args).contains("--plain");
        Scanner in = new Scanner(System.in);

        int score = 0;
        int anger = 0;

        while (true) {
            clearScreen();
            drawRing();

            StringBuilder message = new StringBuilder();
            int n = random.nextInt(4) + 3;
            for (int i = 0; i < n; i++) {
                int l = random.nextInt(26) + 1;
                message.append(letter(l));
                int[] star = starPosition(l);
                put(star[0], star[1], "*");
                show();
                pause(400);
                put(star[0], star[1], " ");
                show();
                pause(150);
            }

            System.out.print("> ");
            System.out.flush();
            if (!in.hasNextLine()) return; // No more input: leave the spirits in peace
            String line = in.nextLine().trim().toUpperCase(Locale.ROOT);

            if (line.equals(message.toString())) {
                score += n;
                if (score >= 50) {
                    System.out.println("THE SPIRITS HAVE GONE");
                    return;
                }
                continue;
            }

            anger++;
            if (anger == 1) System.out.println("THE TABLE BEGINS TO SHAKE");
            if (anger == 2) System.out.println("THE LIGHT BULB SHATTERS");
            if (anger == 3) {
                System.out.println("A PAIR OF CLAMMY HANDS GRASPS YOUR NECK!");
                return;
            }
            pause(2000);
        }
    }
}
```

</details>

---

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `SeanceGame` runs the rounds, `MessageMaker` dreams up what the spirits say, `Ring` knows where every letter and star belongs, `Spirits` get angrier with each mistake, and `Screen` draws it all. The keyboard hides behind `PlayerInput`. It is longer than the straight conversion. Refactoring doesn't mean less code, it means code that is easier to change.

Compile with `javac *.java` and run it with `java Main`, or `java Main 42` to replay the same séance. Add `--plain` to skip the screen clearing and the waiting.

#### Main.java

```java
import java.util.Arrays;
import java.util.List;
import java.util.Optional;
import java.util.Random;

public class Main {
    // Pick a seed to replay the same séance: java Main 42
    // Add --plain for no screen clearing and no waiting: java Main 42 --plain
    public static void main(String[] args) {
        List<String> arguments = Arrays.asList(args);
        boolean plain = arguments.contains("--plain");
        Optional<String> seed = arguments.stream().filter(a -> a.matches("\\d+")).findFirst();
        Random random = seed.map(s -> new Random(Long.parseLong(s))).orElseGet(Random::new);

        SeanceGame game = new SeanceGame(new MessageMaker(random), new Screen(plain), new ConsoleInput());
        game.run();
    }
}
```

#### SeanceGame.java

```java
import java.util.Optional;

// The game loop: watch the stars, type the letters, and keep the spirits calm.
public class SeanceGame {
    private static final int SCORE_TO_WIN = 50;

    private final MessageMaker maker;
    private final Screen screen;
    private final PlayerInput input;
    private final Spirits spirits = new Spirits();
    private int score;

    public SeanceGame(MessageMaker maker, Screen screen, PlayerInput input) {
        this.maker = maker;
        this.screen = screen;
        this.input = input;
    }

    public void run() {
        while (true) {
            Message message = maker.next();
            showMessage(message);

            Optional<String> answer = input.askForAnswer();
            if (answer.isEmpty()) return; // No more input: leave the spirits in peace

            if (answer.get().equals(message.text())) {
                score += message.length();
                if (score >= SCORE_TO_WIN) {
                    System.out.println("THE SPIRITS HAVE GONE");
                    return;
                }
                continue;
            }

            System.out.println(spirits.getAngry());
            if (spirits.areFurious()) return;
            screen.pause(2000);
        }
    }

    private void showMessage(Message message) {
        screen.clear();
        Ring.drawOn(screen);

        for (int number : message.numbers()) {
            Position star = Ring.starFor(number);
            screen.put(star, "*");
            screen.show();
            screen.pause(400);
            screen.put(star, " ");
            screen.show();
            screen.pause(150);
        }
    }
}
```

#### MessageMaker.java

```java
import java.util.ArrayList;
import java.util.List;
import java.util.Random;

// Makes up a message of three to six random letters
public class MessageMaker {
    private final Random random;

    public MessageMaker(Random random) {
        this.random = random;
    }

    public Message next() {
        int length = random.nextInt(4) + 3;
        List<Integer> numbers = new ArrayList<>();
        for (int i = 0; i < length; i++) numbers.add(random.nextInt(26) + 1);
        return new Message(numbers);
    }
}
```

#### Message.java

```java
import java.util.List;

// What the spirits spell: letter numbers 1-26, in order
public record Message(List<Integer> numbers) {
    public int length() {
        return numbers.size();
    }

    public String text() {
        StringBuilder text = new StringBuilder();
        for (int number : numbers) text.append(Ring.letter(number));
        return text.toString();
    }
}
```

#### Spirits.java

```java
// The spirits get angrier with every mistake
public class Spirits {
    private int anger;

    public boolean areFurious() {
        return anger >= 3;
    }

    public String getAngry() {
        anger++;
        return switch (anger) {
            case 1 -> "THE TABLE BEGINS TO SHAKE";
            case 2 -> "THE LIGHT BULB SHATTERS";
            default -> "A PAIR OF CLAMMY HANDS GRASPS YOUR NECK!";
        };
    }
}
```

#### Ring.java

```java
// The 26 letters of the alphabet sit in a ring around a square.
// A spirit's message lights up a star just inside the ring, next to the letter.
public final class Ring {
    private static final int FIRST_LETTER_CODE = 64; // 'A' is 65, so 64 + 1 is 'A' (the ZX81 uses 37)

    private Ring() {
    }

    public static char letter(int number) {
        return (char) (FIRST_LETTER_CODE + number);
    }

    // Number 1-26 is the letter's place in the alphabet
    public static Position starFor(int number) {
        if (number < 9) return new Position(6, number + 6);      // inside the top row
        if (number < 14) return new Position(number - 3, 15);    // inside the right side
        if (number < 22) return new Position(10, 28 - number);   // inside the bottom row
        return new Position(32 - number, 6);                     // inside the left side
    }

    public static void drawOn(Screen screen) {
        screen.put(1, 8, "SEANCE");
        for (int i = 1; i <= 8; i++) {
            screen.put(5, 6 + i, String.valueOf(letter(i)));
            screen.put(11, 6 + i, String.valueOf(letter(22 - i)));
        }
        for (int i = 1; i <= 5; i++) {
            screen.put(5 + i, 5, String.valueOf(letter(27 - i)));
            screen.put(5 + i, 16, String.valueOf(letter(8 + i)));
        }
    }
}
```

#### Screen.java

```java
import java.util.Arrays;

// A small text screen. Draw on it with put, then show it.
public final class Screen {
    private static final int WIDTH = 32, HEIGHT = 14;

    private final char[][] cells = new char[HEIGHT][WIDTH];
    private final boolean plain;

    public Screen(boolean plain) {
        this.plain = plain;
        clear();
    }

    public void clear() {
        for (char[] row : cells) Arrays.fill(row, ' ');
    }

    public void put(int row, int column, String text) {
        for (int i = 0; i < text.length(); i++) cells[row][column + i] = text.charAt(i);
    }

    public void put(Position position, String text) {
        put(position.row(), position.column(), text);
    }

    public void show() {
        if (!plain) System.out.print("\u001b[2J\u001b[H");
        else System.out.println();
        for (char[] row : cells) System.out.println(new String(row).stripTrailing());
        System.out.flush();
    }

    // Plain mode never waits
    public void pause(int milliseconds) {
        if (plain) return;
        try {
            Thread.sleep(milliseconds);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }
}
```

#### Position.java

```java
// A place on the screen, like the Y and X in PRINT AT Y,X
public record Position(int row, int column) {
}
```

#### PlayerInput.java

```java
import java.util.Optional;

// The game only needs "give me an answer". Where it comes from
// (keyboard, test, a lost medium) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    Optional<String> askForAnswer();
}
```

#### ConsoleInput.java

```java
import java.util.Locale;
import java.util.Optional;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public Optional<String> askForAnswer() {
        System.out.print("> ");
        System.out.flush();
        if (!scanner.hasNextLine()) return Optional.empty();
        return Optional.of(scanner.nextLine().trim().toUpperCase(Locale.ROOT));
    }
}
```

</details>

---

<details>
<summary>C++</summary>
<!-- compiles ok -->

```cpp
#include <algorithm>
#include <cctype>
#include <chrono>
#include <iostream>
#include <random>
#include <string>
#include <thread>

const int CS = 64; // 'A' is character 65, so CS + 1 is 'A' (the ZX81 uses 37)
const int WIDTH = 32, HEIGHT = 14;

bool plain = false; // No screen clearing and no waiting: handy for testing
std::string screen[HEIGHT];
std::mt19937 rng{std::random_device{}()};

char letter(int n) { return static_cast<char>(CS + n); }

int random_between(int low, int high)
{
    return std::uniform_int_distribution<int>(low, high)(rng);
}

void wait(int milliseconds)
{
    if (!plain) std::this_thread::sleep_for(std::chrono::milliseconds(milliseconds));
}

void clear_screen()
{
    for (auto& row : screen) row = std::string(WIDTH, ' ');
}

void put(int y, int x, const std::string& text) // PRINT AT Y,X;A$
{
    screen[y].replace(x, text.size(), text);
}

void show()
{
    if (!plain) std::cout << "\033[2J\033[H";
    else std::cout << '\n';
    for (const auto& row : screen)
    {
        auto end = row.find_last_not_of(' ');
        std::cout << (end == std::string::npos ? "" : row.substr(0, end + 1)) << '\n';
    }
    std::cout.flush();
}

void star_position(int l, int& y, int& x)
{
    if (l < 9) { y = 6; x = l + 6; }        // inside the top row
    else if (l < 14) { y = l - 3; x = 15; } // inside the right side
    else if (l < 22) { y = 10; x = 28 - l; } // inside the bottom row
    else { y = 32 - l; x = 6; }             // inside the left side
}

void draw_ring()
{
    put(1, 8, "SEANCE");
    for (int i = 1; i <= 8; i++)
    {
        put(5, 6 + i, std::string(1, letter(i)));
        put(11, 6 + i, std::string(1, letter(22 - i)));
    }
    for (int i = 1; i <= 5; i++)
    {
        put(5 + i, 5, std::string(1, letter(27 - i)));
        put(5 + i, 16, std::string(1, letter(8 + i)));
    }
}

std::string trim_and_upper(std::string text)
{
    auto not_space = [](unsigned char c) { return !std::isspace(c); };
    text.erase(text.begin(), std::find_if(text.begin(), text.end(), not_space));
    text.erase(std::find_if(text.rbegin(), text.rend(), not_space).base(), text.end());
    std::transform(text.begin(), text.end(), text.begin(),
                   [](unsigned char c) { return static_cast<char>(std::toupper(c)); });
    return text;
}

int main(int argc, char* argv[])
{
    for (int i = 1; i < argc; i++)
        if (std::string(argv[i]) == "--plain") plain = true;

    int score = 0;
    int anger = 0;

    while (true)
    {
        clear_screen();
        draw_ring();

        std::string message;
        int n = random_between(3, 6);
        for (int i = 0; i < n; i++)
        {
            int l = random_between(1, 26);
            message += letter(l);
            int y, x;
            star_position(l, y, x);
            put(y, x, "*");
            show();
            wait(400);
            put(y, x, " ");
            show();
            wait(150);
        }

        std::cout << "> " << std::flush;
        std::string line;
        if (!std::getline(std::cin, line)) return 0; // No more input: leave the spirits in peace

        if (trim_and_upper(line) == message)
        {
            score += n;
            if (score >= 50)
            {
                std::cout << "THE SPIRITS HAVE GONE\n";
                return 0;
            }
            continue;
        }

        anger++;
        if (anger == 1) std::cout << "THE TABLE BEGINS TO SHAKE\n";
        if (anger == 2) std::cout << "THE LIGHT BULB SHATTERS\n";
        if (anger == 3)
        {
            std::cout << "A PAIR OF CLAMMY HANDS GRASPS YOUR NECK!\n";
            return 0;
        }
        wait(2000);
    }
}
```

</details>

---

## Explanation

The program draws the alphabet as a ring of 26 letters around a square: eight along the top, five down the right side, eight along the bottom and five up the left side. Then the spirits spell out a message of 3 to 6 random letters. Each letter is shown as a **star** on the square just inside the ring, right next to the letter, for a moment. You remember the order and type the letters back.

- **The star's place**: `L` is the letter's number (1 = A, 26 = Z). Line 360 jumps to one of four little routines depending on which side of the ring the letter is on (`D` is 1 for the top, 2 for the right side, 3 for the bottom and 4 for the left). The straight conversions use an `if` chain instead of `GOTO 340+30*D`, but they place the star on exactly the same square.
- **The score**: a correct answer is worth as many points as the message has letters. At 50 points the spirits are satisfied.
- **The anger**: every wrong answer makes the spirits angrier. Mistake one shakes the table, mistake two shatters the light bulb, and mistake three means clammy hands. The anger is kept between rounds, so it is three mistakes in total, not three in a row.
- **Speed**: line 490 is the delay while a star is visible. A lower number makes the game faster.

1. _The table begins to shake…_
2. _The light bulb shatters…_
3. _A pair of clammy hands grasps your neck!_

Notes on the conversions:
- The ZX81 numbers its characters from `CS = 37`, where `CHR$(38)` is A. Other computers use ASCII, where A is 65, so the conversions set `CS` to 64 (the book's own conversion line for those computers).
- `PRINT AT Y,X` is replaced by a small screen buffer. The conversions draw the ring there and print the whole screen each time a star shows or goes out, clearing the terminal in between.
- The book erases a star and draws the next one at once, so two identical letters in a row would look like one star. The conversions wait a moment after erasing each star.
- Typing is checked after removing spaces, and upper or lower case both work.
- If there is nothing more to read from the keyboard (end of input), the program simply stops.

---

## Challenges

1. **Speed Variation** – Adjust line 490 to control how fast the stars appear.
2. **Random Lengths** – Change the range of letters per message for variety.
3. **Sound Effects** – Add thunder or whispers using your computer’s sound commands.
4. **Memory Mode** – Show the message only once, then clear the screen before typing.
5. **Spirit Names** – Make each spirit introduce itself with a random eerie name.

---

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s.
The books are free to download for personal or educational use from
[Usborne’s Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books).
Programs and adaptations may **not** be used for commercial purposes.

Return to [Creepy Computer Games](./).
