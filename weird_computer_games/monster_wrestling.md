# Monster Wrestling

**Book**: _[Weird Computer Games](https://drive.google.com/file/d/0Bxv0SsvibDMTb2VxczM3WGNBLUE/view?resourcekey=0-j1yS0V3ZGPVB-DbKtMQw8Q)_   
**Author**: [Usborne Publishing](https://usborne.com/row/books/computer-and-coding-books)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

**Monster wrestling** is a sport for lunatics! Which doesn’t say much for you — the brain in charge of this hulk of bone and muscle which is about to take on some of the nastiest monsters in the Universe.

As the **Brain**, you must do a lot of quick and accurate calculations. You must work out the muscular effort required to hold off the monster — multiply the monster’s size by the distance it is from you.

If the numbers look too difficult, you can press the **Panic Button (P)**. Then you have to work out how much **adrenaline** the body needs to get through the crisis by dividing heartbeat increase by oxygen supply. Use the Panic Button sparingly: after three uses you will black out on the fourth.

To live to fight another match you must **survive 12 rounds** against the monster.

## Pseudocode

```plaintext
SET panics = 0, round = -1
LOOP
    SET round = round + 1
    SET size = random from 1 up, limits grow by 0.5 each round
    SET distance = random from 3 up, limits grow by 0.5 each round
    PRINT size and distance
    ASK for the muscular effort
    WHILE the player pressed P
        SET panics = panics + 1
        IF panics = 4 THEN PRINT "YOU BLACKED OUT", STOP
        IF panics = 3 THEN PRINT "YOU ARE SEEING STARS"
        SET oxygen = random 1 to 9, adrenalin = random 1 to 9
        PRINT oxygen * adrenalin as the heartbeat increase, and the oxygen
        ASK for the adrenalin
    END WHILE
    IF the adrenalin was right THEN
        skip the round
    ELSE IF the answer was too late OR wrong THEN
        PRINT "YOU HAVE BEEN CRUSHED", round
        STOP
    ELSE
        PRINT "MONSTER KEPT AT BAY"
    END IF
    IF round = 11 THEN
        PRINT "YOU SURVIVE TO TELL THE TALE!"
        STOP
    END IF
END LOOP
```

## Flowchart

```mermaid
flowchart TD
    A[Start] --> B[New round: size and distance]
    B --> C[Ask for muscular effort]
    C --> D{Answer}
    D -->|P| E[Panic count + 1]
    E --> F{Fourth panic?}
    F -->|Yes| G[YOU BLACKED OUT]
    F -->|No| H[Ask for adrenalin]
    H --> I{Answer}
    I -->|P| E
    I -->|Right| L{Round 12 done?}
    I -->|Wrong or too late| K[YOU HAVE BEEN CRUSHED]
    D -->|Right| M[MONSTER KEPT AT BAY]
    D -->|Wrong or too late| K
    M --> L
    L -->|No| B
    L -->|Yes| N[YOU SURVIVE TO TELL THE TALE!]
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- zx81 ok -->

```basic
10 RAND 0
20 LET P=0
30 LET K=3
40 CLS
50 LET X=1
60 LET Y=6
70 LET N=-1
75 LET N=N+1
80 LET G=INT (RND*Y+X)
90 LET I=INT (RND*K+K)
100 LET Y=Y+0.5
110 LET X=X+0.5
120 LET K=K+0.5
130 PRINT
140 PRINT
150 PRINT "SIZE OF MONSTER: ";
160 PRINT G
170 PRINT
180 PRINT "DISTANCE AWAY: ";
190 PRINT I
200 PRINT
210 PRINT "MUSCULAR EFFORT? ";
220 GOSUB 570
230 IF Z<>G*I THEN GOTO 320
240 CLS
250 PRINT "MONSTER KEPT AT BAY"
260 IF N<11 THEN GOTO 75
270 PRINT "PHEW....-THE MONSTER"
280 PRINT "IS TIRED AND HAS GONE TO"
290 PRINT "LOOK FOR ANOTHER VICTIM."
300 PRINT "YOU SURVIVE TO TELL THE TALE."
310 STOP
320 CLS
330 PRINT "YOU HAVE BEEN CRUSHED"
340 PRINT "TO A PULP IN THE"
350 PRINT "MONSTERS HUGE ARMS"
360 PRINT
370 PRINT "YOU SURVIVED ";N;" ROUNDS"
380 STOP
390 CLS
400 LET WX=INT (RND*9+1)
410 LET WY=INT (RND*9+1)
420 LET W=WX*WY
430 LET P=P+1
440 IF P=4 THEN GOTO 700
450 IF P=3 THEN PRINT "YOU ARE SEEING STARS"
460 PRINT "PANIC ON"
470 PRINT
480 PRINT "HEARTBEAT INCREASE: ";W
490 PRINT "OXYGEN SUPPLY=";WX
500 PRINT
510 PRINT "AMOUNT OF ADRENALIN ? ";
520 LET Q=100
530 GOSUB 580
540 IF Z<>WY THEN GOTO 320
550 CLS
555 IF N<11 THEN GOTO 75
560 GOTO 270
570 LET Q=0
580 LET Z$=""
590 LET A$=INKEY$
600 IF A$=CHR$ 118 THEN GOTO 680
610 IF A$="P" THEN GOTO 390
620 IF A$<"0" OR A$>"9" OR A$="" THEN GOTO 650
630 PRINT A$;
640 LET Z$=Z$+A$
645 IF INKEY$<>"" THEN GOTO 645
650 LET Q=Q+1
660 IF Q=500 THEN GOTO 320
670 GOTO 590
680 LET Z=0
685 IF Z$<>"" THEN LET Z=VAL Z$
690 RETURN
700 CLS
710 PRINT "YOU BLACKED OUT"
720 STOP
```

</details>

## Modern Implementations

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System.Diagnostics;
using System.Globalization;

const int SecondsToAnswer = 15; // stands in for Q counting up to 500 on lines 650-660
const int SecondsToAnswerInPanic = 12; // Q starts at 100 on line 520, so 400 of the 500

var random = new Random();

int panics = 0; // P, how many times you used the Panic Button
double sizeLimit = 1; // X
double sizeBonus = 6; // Y
double distanceLimit = 3; // K
int round = -1; // N

ClearScreen();

while (true)
{
    round++;
    int size = (int)Math.Floor(random.NextDouble() * sizeBonus + sizeLimit); // line 80: size of monster
    int distance = (int)Math.Floor(random.NextDouble() * distanceLimit + distanceLimit); // line 90: distance away
    sizeBonus += 0.5;
    sizeLimit += 0.5;
    distanceLimit += 0.5;

    Console.WriteLine();
    Console.WriteLine();
    Console.WriteLine($"SIZE OF MONSTER: {size}");
    Console.WriteLine();
    Console.WriteLine($"DISTANCE AWAY: {distance}");
    Console.WriteLine();
    Console.Write("MUSCULAR EFFORT? ");
    Answer? answer = ReadAnswer(SecondsToAnswer);

    // Lines 390-540: the Panic Button, which can be pressed again at the adrenalin question
    bool saved = false;
    while (answer is { Kind: AnswerKind.Panic })
    {
        panics++;
        if (panics == 4)
        {
            ClearScreen();
            Console.WriteLine("YOU BLACKED OUT");
            return;
        }

        int oxygen = random.Next(1, 10);
        int adrenalin = random.Next(1, 10);
        ClearScreen();
        if (panics == 3) Console.WriteLine("YOU ARE SEEING STARS");
        Console.WriteLine("PANIC ON!!");
        Console.WriteLine();
        Console.WriteLine($"HEARTBEAT INCREASE: {oxygen * adrenalin}");
        Console.WriteLine($"OXYGEN SUPPLY={oxygen}");
        Console.WriteLine();
        Console.Write("AMOUNT OF ADRENALIN ? ");
        answer = ReadAnswer(SecondsToAnswerInPanic);

        if (answer is { Kind: AnswerKind.Number })
        {
            // line 540: a wrong answer ends like a late one
            if (answer.Value.Number != adrenalin) answer = new Answer(AnswerKind.Late, 0);
            else saved = true;
        }
    }

    if (answer is null) return; // No more input: give up quietly

    if (saved)
    {
        ClearScreen(); // line 550: no "KEPT AT BAY" after a panic
        if (round < 11) continue;
        Survived();
        break;
    }

    if (answer.Value.Kind == AnswerKind.Late || answer.Value.Number != (double)size * distance) // line 230
    {
        ClearScreen();
        Console.WriteLine("YOU HAVE BEEN CRUSHED");
        Console.WriteLine("TO A PULP IN THE");
        Console.WriteLine("MONSTER'S HUGE ARMS");
        Console.WriteLine();
        Console.WriteLine($"YOU SURVIVED {round} ROUNDS");
        break;
    }

    ClearScreen();
    Console.WriteLine("MONSTER KEPT AT BAY");
    if (round < 11) continue; // line 260: twelve rounds, numbered 0 to 11
    Survived();
    break;
}

static void ClearScreen() => Console.Write("\u001b[2J\u001b[H");

static void Survived()
{
    Console.WriteLine("PHEW!!!!-THE MONSTER");
    Console.WriteLine("IS TIRED AND HAS GONE TO");
    Console.WriteLine("LOOK FOR ANOTHER VICTIM.");
    Console.WriteLine("YOU SURVIVE TO TELL THE TALE!");
}

// Lines 570-690: type a number and press Enter. Returns null when there is no more input.
// The book counts loop laps while you type, so a line can only be checked once it is finished.
static Answer? ReadAnswer(int seconds)
{
    var timer = Stopwatch.StartNew();
    string? line = Console.ReadLine();
    if (line is null) return null;
    if (timer.Elapsed.TotalSeconds > seconds) return new Answer(AnswerKind.Late, 0);

    string digits = "";
    foreach (char key in line)
    {
        if (key is 'P' or 'p') return new Answer(AnswerKind.Panic, 0); // line 610: the Panic Button
        if (key is >= '0' and <= '9') digits += key; // line 620: anything but digits is ignored
    }

    // line 680: VAL("") is 0
    double number = digits.Length > 0 ? double.Parse(digits, CultureInfo.InvariantCulture) : 0;
    return new Answer(AnswerKind.Number, number);
}

enum AnswerKind { Number, Panic, Late }

readonly record struct Answer(AnswerKind Kind, double Number);
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. A `Monster` knows how big it is and how far away, a `PanicAttack` holds the smaller sum you get from the Panic Button, and `MonsterGame` plays the twelve rounds. The keyboard and the stopwatch hide behind `IPlayerInput`. Seventy lines of BASIC became seven files, because code that is easy to change is worth a few extra files.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same monsters. Type your answer and press Enter within 15 seconds, or `P` for the Panic Button.

#### Program.cs

```csharp
// Pick a seed to replay the same monsters: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new MonsterGame(new ConsoleInput(), random);
game.Run();
```

#### MonsterGame.cs

```csharp
// The match: twelve rounds against the monster, with a Panic Button that is
// fine once or twice and fatal the fourth time.
public class MonsterGame(IPlayerInput input, Random random)
{
    private const int Rounds = 12;
    private const int FatalPanic = 4;
    private const int SecondsToAnswer = 15; // the book counts Q up to 500 while you think
    private const int SecondsToAnswerInPanic = 12; // Q starts at 100, so 400 of the 500

    private enum Outcome { KeptAtBay, SavedByPanic, Crushed, BlackedOut, NoInput }

    private int panics;

    public void Run()
    {
        Clear();

        for (int round = 0; round < Rounds; round++)
        {
            switch (PlayRound(round))
            {
                case Outcome.KeptAtBay:
                    Clear();
                    Console.WriteLine("MONSTER KEPT AT BAY");
                    break;
                case Outcome.SavedByPanic:
                    Clear(); // no "KEPT AT BAY" after a panic
                    break;
                case Outcome.Crushed:
                    ShowCrushed(round);
                    return;
                default: // blacked out or out of input: give up quietly
                    return;
            }
        }

        Console.WriteLine("PHEW!!!!-THE MONSTER");
        Console.WriteLine("IS TIRED AND HAS GONE TO");
        Console.WriteLine("LOOK FOR ANOTHER VICTIM.");
        Console.WriteLine("YOU SURVIVE TO TELL THE TALE!");
    }

    private Outcome PlayRound(int round)
    {
        var monster = Monster.Appear(round, random);
        Console.WriteLine();
        Console.WriteLine();
        Console.WriteLine($"SIZE OF MONSTER: {monster.Size}");
        Console.WriteLine();
        Console.WriteLine($"DISTANCE AWAY: {monster.Distance}");
        Console.WriteLine();
        Console.Write("MUSCULAR EFFORT? ");
        Answer? answer = input.Ask(SecondsToAnswer);

        // The Panic Button can be pressed again at the adrenalin question
        while (answer is { Kind: AnswerKind.Panic })
        {
            panics++;
            if (panics == FatalPanic)
            {
                Clear();
                Console.WriteLine("YOU BLACKED OUT");
                return Outcome.BlackedOut;
            }

            var attack = PanicAttack.Begin(random);
            Clear();
            if (panics == FatalPanic - 1) Console.WriteLine("YOU ARE SEEING STARS");
            Console.WriteLine("PANIC ON!!");
            Console.WriteLine();
            Console.WriteLine($"HEARTBEAT INCREASE: {attack.HeartbeatIncrease}");
            Console.WriteLine($"OXYGEN SUPPLY={attack.OxygenSupply}");
            Console.WriteLine();
            Console.Write("AMOUNT OF ADRENALIN ? ");
            answer = input.Ask(SecondsToAnswerInPanic);

            if (answer is { Kind: AnswerKind.Number } given)
                return given.Number == attack.Adrenalin ? Outcome.SavedByPanic : Outcome.Crushed;
            if (answer is { Kind: AnswerKind.Late })
                return Outcome.Crushed;
        }

        if (answer is null) return Outcome.NoInput;

        return answer.Value is { Kind: AnswerKind.Number } effort && effort.Number == monster.MuscularEffort
            ? Outcome.KeptAtBay
            : Outcome.Crushed;
    }

    private static void ShowCrushed(int rounds)
    {
        Clear();
        Console.WriteLine("YOU HAVE BEEN CRUSHED");
        Console.WriteLine("TO A PULP IN THE");
        Console.WriteLine("MONSTER'S HUGE ARMS");
        Console.WriteLine();
        Console.WriteLine($"YOU SURVIVED {rounds} ROUNDS");
    }

    private static void Clear() => Console.Write("\u001b[2J\u001b[H");
}
```

#### Monster.cs

```csharp
// Today's opponent. The bigger the round number, the bigger and further away it can be.
public record Monster(int Size, int Distance)
{
    public int MuscularEffort => Size * Distance;

    // The book raises its limits by 0.5 after every round
    public static Monster Appear(int round, Random random)
    {
        double sizeBonus = 6 + 0.5 * round;
        double sizeLimit = 1 + 0.5 * round;
        double distanceLimit = 3 + 0.5 * round;

        int size = (int)Math.Floor(random.NextDouble() * sizeBonus + sizeLimit);
        int distance = (int)Math.Floor(random.NextDouble() * distanceLimit + distanceLimit);
        return new Monster(size, distance);
    }
}
```

#### PanicAttack.cs

```csharp
// The Panic Button gives you a smaller sum: the heartbeat increase is the oxygen
// supply times the adrenalin you need, and you are told the first two.
public record PanicAttack(int OxygenSupply, int Adrenalin)
{
    public int HeartbeatIncrease => OxygenSupply * Adrenalin;

    public static PanicAttack Begin(Random random) =>
        new(random.Next(1, 10), random.Next(1, 10));
}
```

#### Answer.cs

```csharp
public enum AnswerKind
{
    Number, // a number was typed
    Panic,  // the Panic Button (P) was pressed
    Late,   // the monster got there first
}

public readonly record struct Answer(AnswerKind Kind, double Number);
```

#### IPlayerInput.cs

```csharp
// The game only needs an answer within a time limit. Where the answer comes from
// (keyboard, test, a very quick brain) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    Answer? Ask(int seconds);
}
```

#### ConsoleInput.cs

```csharp
using System.Diagnostics;
using System.Globalization;

public class ConsoleInput : IPlayerInput
{
    // The book counts loop laps while you type, so a line can only be checked once it is finished
    public Answer? Ask(int seconds)
    {
        var timer = Stopwatch.StartNew();
        string? line = Console.ReadLine();

        if (line is null)
            return null;

        if (timer.Elapsed.TotalSeconds > seconds)
            return new Answer(AnswerKind.Late, 0);

        string digits = "";
        foreach (char key in line)
        {
            if (key is 'P' or 'p')
                return new Answer(AnswerKind.Panic, 0);

            if (key is >= '0' and <= '9')
                digits += key; // anything but digits is ignored
        }

        double number = digits.Length > 0 ? double.Parse(digits, CultureInfo.InvariantCulture) : 0;
        return new Answer(AnswerKind.Number, number);
    }
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import math
import random
import sys
import time

SECONDS_TO_ANSWER = 15  # stands in for Q counting up to 500 on lines 650-660
SECONDS_TO_ANSWER_IN_PANIC = 12  # Q starts at 100 on line 520, so 400 of the 500

def clear_screen():
    print("\033[2J\033[H", end="")

def read_answer(seconds):
    """Lines 570-690: type a number and press Enter.
    Returns ("number", value), ("panic", 0), ("late", 0) or None when there is no more input.
    The book counts loop laps, so it sounds the alarm while you type.
    A line can only be checked once it is finished."""
    started = time.monotonic()
    try:
        line = input()
    except EOFError:
        return None
    if time.monotonic() - started > seconds:
        return ("late", 0)

    digits = ""
    for key in line:
        if key in "Pp":  # line 610: the Panic Button
            return ("panic", 0)
        if key.isascii() and key.isdigit():  # line 620: anything but digits is ignored
            digits += key
    return ("number", int(digits) if digits else 0)  # line 680: VAL("") is 0

def crushed(rounds):
    clear_screen()
    print("YOU HAVE BEEN CRUSHED")
    print("TO A PULP IN THE")
    print("MONSTER'S HUGE ARMS")
    print()
    print(f"YOU SURVIVED {rounds} ROUNDS")

def survived():
    print("PHEW!!!!-THE MONSTER")
    print("IS TIRED AND HAS GONE TO")
    print("LOOK FOR ANOTHER VICTIM.")
    print("YOU SURVIVE TO TELL THE TALE!")

panics = 0  # P, how many times you used the Panic Button
dist_limit = 3.0  # K
size_limit = 1.0  # X
size_bonus = 6.0  # Y
clear_screen()
round_number = -1  # N

while True:
    round_number += 1
    size = math.floor(random.random() * size_bonus + size_limit)  # line 80: size of monster
    distance = math.floor(random.random() * dist_limit + dist_limit)  # line 90: distance away
    size_bonus += 0.5
    size_limit += 0.5
    dist_limit += 0.5

    print()
    print()
    print(f"SIZE OF MONSTER: {size}")
    print()
    print(f"DISTANCE AWAY: {distance}")
    print()
    print("MUSCULAR EFFORT? ", end="", flush=True)
    seconds = SECONDS_TO_ANSWER
    answer = read_answer(seconds)

    # Lines 390-540: the Panic Button, which can be pressed again at the adrenalin question
    while answer is not None and answer[0] == "panic":
        panics += 1
        if panics == 4:
            clear_screen()
            print("YOU BLACKED OUT")
            sys.exit(0)
        oxygen = random.randint(1, 9)
        adrenalin = random.randint(1, 9)
        clear_screen()
        if panics == 3:
            print("YOU ARE SEEING STARS")
        print("PANIC ON!!")
        print()
        print(f"HEARTBEAT INCREASE: {oxygen * adrenalin}")
        print(f"OXYGEN SUPPLY={oxygen}")
        print()
        print("AMOUNT OF ADRENALIN ? ", end="", flush=True)
        answer = read_answer(SECONDS_TO_ANSWER_IN_PANIC)
        if answer is not None and answer[0] == "number":
            if answer[1] != adrenalin:
                answer = ("late", 0)  # line 540: a wrong answer ends like a late one
            else:
                answer = ("saved", 0)

    if answer is None:
        sys.exit(0)  # No more input: give up quietly

    if answer[0] == "saved":
        clear_screen()  # line 550: no "KEPT AT BAY" after a panic
        if round_number < 11:
            continue
        survived()
        break

    if answer[0] == "late" or answer[1] != size * distance:  # line 230
        crushed(round_number)
        break

    clear_screen()
    print("MONSTER KEPT AT BAY")
    if round_number < 11:  # line 260: twelve rounds, numbered 0 to 11
        continue
    survived()
    break
```

</details>
<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Optional;
import java.util.Random;
import java.util.Scanner;

public class MonsterWrestling {
    static final int SECONDS_TO_ANSWER = 15; // stands in for Q counting up to 500 on lines 650-660
    static final int SECONDS_TO_ANSWER_IN_PANIC = 12; // Q starts at 100 on line 520, so 400 of the 500

    enum Kind { NUMBER, PANIC, LATE }

    record Answer(Kind kind, double number) {}

    static final Random random = new Random();
    static final Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) {
        int panics = 0; // P, how many times you used the Panic Button
        double sizeLimit = 1; // X
        double sizeBonus = 6; // Y
        double distanceLimit = 3; // K
        int round = -1; // N

        clearScreen();

        while (true) {
            round++;
            int size = (int) Math.floor(random.nextDouble() * sizeBonus + sizeLimit); // line 80: size of monster
            int distance = (int) Math.floor(random.nextDouble() * distanceLimit + distanceLimit); // line 90: distance away
            sizeBonus += 0.5;
            sizeLimit += 0.5;
            distanceLimit += 0.5;

            System.out.println();
            System.out.println();
            System.out.println("SIZE OF MONSTER: " + size);
            System.out.println();
            System.out.println("DISTANCE AWAY: " + distance);
            System.out.println();
            System.out.print("MUSCULAR EFFORT? ");
            Optional<Answer> answer = readAnswer(SECONDS_TO_ANSWER);

            // Lines 390-540: the Panic Button, which can be pressed again at the adrenalin question
            boolean saved = false;
            while (answer.isPresent() && answer.get().kind() == Kind.PANIC) {
                panics++;
                if (panics == 4) {
                    clearScreen();
                    System.out.println("YOU BLACKED OUT");
                    return;
                }

                int oxygen = random.nextInt(1, 10);
                int adrenalin = random.nextInt(1, 10);
                clearScreen();
                if (panics == 3) System.out.println("YOU ARE SEEING STARS");
                System.out.println("PANIC ON!!");
                System.out.println();
                System.out.println("HEARTBEAT INCREASE: " + oxygen * adrenalin);
                System.out.println("OXYGEN SUPPLY=" + oxygen);
                System.out.println();
                System.out.print("AMOUNT OF ADRENALIN ? ");
                answer = readAnswer(SECONDS_TO_ANSWER_IN_PANIC);

                if (answer.isPresent() && answer.get().kind() == Kind.NUMBER) {
                    // line 540: a wrong answer ends like a late one
                    if (answer.get().number() != adrenalin) answer = Optional.of(new Answer(Kind.LATE, 0));
                    else saved = true;
                }
            }

            if (answer.isEmpty()) return; // No more input: give up quietly

            if (saved) {
                clearScreen(); // line 550: no "KEPT AT BAY" after a panic
                if (round < 11) continue;
                survived();
                break;
            }

            if (answer.get().kind() == Kind.LATE || answer.get().number() != (double) size * distance) { // line 230
                clearScreen();
                System.out.println("YOU HAVE BEEN CRUSHED");
                System.out.println("TO A PULP IN THE");
                System.out.println("MONSTER'S HUGE ARMS");
                System.out.println();
                System.out.println("YOU SURVIVED " + round + " ROUNDS");
                break;
            }

            clearScreen();
            System.out.println("MONSTER KEPT AT BAY");
            if (round < 11) continue; // line 260: twelve rounds, numbered 0 to 11
            survived();
            break;
        }
    }

    static void clearScreen() {
        System.out.print("\u001b[2J\u001b[H");
    }

    static void survived() {
        System.out.println("PHEW!!!!-THE MONSTER");
        System.out.println("IS TIRED AND HAS GONE TO");
        System.out.println("LOOK FOR ANOTHER VICTIM.");
        System.out.println("YOU SURVIVE TO TELL THE TALE!");
    }

    // Lines 570-690: type a number and press Enter. Returns empty when there is no more input.
    // The book counts loop laps while you type, so a line can only be checked once it is finished.
    static Optional<Answer> readAnswer(int seconds) {
        System.out.flush();
        long started = System.nanoTime();
        if (!scanner.hasNextLine()) return Optional.empty();
        String line = scanner.nextLine();
        if ((System.nanoTime() - started) / 1e9 > seconds) return Optional.of(new Answer(Kind.LATE, 0));

        StringBuilder digits = new StringBuilder();
        for (char key : line.toCharArray()) {
            if (key == 'P' || key == 'p') return Optional.of(new Answer(Kind.PANIC, 0)); // line 610: the Panic Button
            if (key >= '0' && key <= '9') digits.append(key); // line 620: anything but digits is ignored
        }

        // line 680: VAL("") is 0
        double number = digits.length() > 0 ? Double.parseDouble(digits.toString()) : 0;
        return Optional.of(new Answer(Kind.NUMBER, number));
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same monsters.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same monsters: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        MonsterGame game = new MonsterGame(new ConsoleInput(), random);
        game.run();
    }
}
```

#### MonsterGame.java

```java
import java.util.Optional;
import java.util.Random;

// The match: twelve rounds against the monster, with a Panic Button that is
// fine once or twice and fatal the fourth time.
public class MonsterGame {
    private static final int ROUNDS = 12;
    private static final int FATAL_PANIC = 4;
    private static final int SECONDS_TO_ANSWER = 15; // the book counts Q up to 500 while you think
    private static final int SECONDS_TO_ANSWER_IN_PANIC = 12; // Q starts at 100, so 400 of the 500

    private enum Outcome { KEPT_AT_BAY, SAVED_BY_PANIC, CRUSHED, BLACKED_OUT, NO_INPUT }

    private final PlayerInput input;
    private final Random random;
    private int panics;

    public MonsterGame(PlayerInput input, Random random) {
        this.input = input;
        this.random = random;
    }

    public void run() {
        clear();

        for (int round = 0; round < ROUNDS; round++) {
            switch (playRound(round)) {
                case KEPT_AT_BAY -> {
                    clear();
                    System.out.println("MONSTER KEPT AT BAY");
                }
                case SAVED_BY_PANIC -> clear(); // no "KEPT AT BAY" after a panic
                case CRUSHED -> {
                    showCrushed(round);
                    return;
                }
                default -> { return; } // blacked out or out of input: give up quietly
            }
        }

        System.out.println("PHEW!!!!-THE MONSTER");
        System.out.println("IS TIRED AND HAS GONE TO");
        System.out.println("LOOK FOR ANOTHER VICTIM.");
        System.out.println("YOU SURVIVE TO TELL THE TALE!");
    }

    private Outcome playRound(int round) {
        Monster monster = Monster.appear(round, random);
        System.out.println();
        System.out.println();
        System.out.println("SIZE OF MONSTER: " + monster.size());
        System.out.println();
        System.out.println("DISTANCE AWAY: " + monster.distance());
        System.out.println();
        System.out.print("MUSCULAR EFFORT? ");
        Optional<Answer> answer = input.ask(SECONDS_TO_ANSWER);

        // The Panic Button can be pressed again at the adrenalin question
        while (answer.isPresent() && answer.get().kind() == Answer.Kind.PANIC) {
            panics++;
            if (panics == FATAL_PANIC) {
                clear();
                System.out.println("YOU BLACKED OUT");
                return Outcome.BLACKED_OUT;
            }

            PanicAttack attack = PanicAttack.begin(random);
            clear();
            if (panics == FATAL_PANIC - 1) System.out.println("YOU ARE SEEING STARS");
            System.out.println("PANIC ON!!");
            System.out.println();
            System.out.println("HEARTBEAT INCREASE: " + attack.heartbeatIncrease());
            System.out.println("OXYGEN SUPPLY=" + attack.oxygenSupply());
            System.out.println();
            System.out.print("AMOUNT OF ADRENALIN ? ");
            answer = input.ask(SECONDS_TO_ANSWER_IN_PANIC);

            if (answer.isPresent() && answer.get().kind() == Answer.Kind.NUMBER)
                return answer.get().number() == attack.adrenalin() ? Outcome.SAVED_BY_PANIC : Outcome.CRUSHED;
            if (answer.isPresent() && answer.get().kind() == Answer.Kind.LATE)
                return Outcome.CRUSHED;
        }

        if (answer.isEmpty()) return Outcome.NO_INPUT;

        Answer effort = answer.get();
        return effort.kind() == Answer.Kind.NUMBER && effort.number() == monster.muscularEffort()
                ? Outcome.KEPT_AT_BAY
                : Outcome.CRUSHED;
    }

    private static void showCrushed(int rounds) {
        clear();
        System.out.println("YOU HAVE BEEN CRUSHED");
        System.out.println("TO A PULP IN THE");
        System.out.println("MONSTER'S HUGE ARMS");
        System.out.println();
        System.out.println("YOU SURVIVED " + rounds + " ROUNDS");
    }

    private static void clear() {
        System.out.print("\u001b[2J\u001b[H");
    }
}
```

#### Monster.java

```java
import java.util.Random;

// Today's opponent. The bigger the round number, the bigger and further away it can be.
public record Monster(int size, int distance) {
    public int muscularEffort() {
        return size * distance;
    }

    // The book raises its limits by 0.5 after every round
    public static Monster appear(int round, Random random) {
        double sizeBonus = 6 + 0.5 * round;
        double sizeLimit = 1 + 0.5 * round;
        double distanceLimit = 3 + 0.5 * round;

        int size = (int) Math.floor(random.nextDouble() * sizeBonus + sizeLimit);
        int distance = (int) Math.floor(random.nextDouble() * distanceLimit + distanceLimit);
        return new Monster(size, distance);
    }
}
```

#### PanicAttack.java

```java
import java.util.Random;

// The Panic Button gives you a smaller sum: the heartbeat increase is the oxygen
// supply times the adrenalin you need, and you are told the first two.
public record PanicAttack(int oxygenSupply, int adrenalin) {
    public int heartbeatIncrease() {
        return oxygenSupply * adrenalin;
    }

    public static PanicAttack begin(Random random) {
        return new PanicAttack(random.nextInt(1, 10), random.nextInt(1, 10));
    }
}
```

#### Answer.java

```java
public record Answer(Kind kind, double number) {
    public enum Kind {
        NUMBER, // a number was typed
        PANIC,  // the Panic Button (P) was pressed
        LATE    // the monster got there first
    }
}
```

#### PlayerInput.java

```java
import java.util.Optional;

// The game only needs an answer within a time limit. Where the answer comes from
// (keyboard, test, a very quick brain) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    Optional<Answer> ask(int seconds);
}
```

#### ConsoleInput.java

```java
import java.util.Optional;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    // The book counts loop laps while you type, so a line can only be checked once it is finished
    @Override
    public Optional<Answer> ask(int seconds) {
        System.out.flush();
        long started = System.nanoTime();

        if (!scanner.hasNextLine())
            return Optional.empty();

        String line = scanner.nextLine();

        if ((System.nanoTime() - started) / 1e9 > seconds)
            return Optional.of(new Answer(Answer.Kind.LATE, 0));

        StringBuilder digits = new StringBuilder();
        for (char key : line.toCharArray()) {
            if (key == 'P' || key == 'p')
                return Optional.of(new Answer(Answer.Kind.PANIC, 0));

            if (key >= '0' && key <= '9')
                digits.append(key); // anything but digits is ignored
        }

        double number = digits.length() > 0 ? Double.parseDouble(digits.toString()) : 0;
        return Optional.of(new Answer(Answer.Kind.NUMBER, number));
    }
}
```

</details>

<details>
<summary>C++</summary>
<!-- compiles ok -->

```cpp
#include <chrono>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <random>
#include <string>

using namespace std;

const int SECONDS_TO_ANSWER = 15; // stands in for Q counting up to 500 on lines 650-660
const int SECONDS_TO_ANSWER_IN_PANIC = 12; // Q starts at 100 on line 520, so 400 of the 500

enum class Kind { Number, Panic, Late, NoInput };

struct Answer {
    Kind kind;
    double number;
};

mt19937 rng(random_device{}());

// Like RND(1): a number from 0 up to, but not including, 1
double rnd() { return uniform_real_distribution<double>(0.0, 1.0)(rng); }

void clearScreen() { cout << "\033[2J\033[H"; }

void survived() {
    cout << "PHEW!!!!-THE MONSTER\n"
         << "IS TIRED AND HAS GONE TO\n"
         << "LOOK FOR ANOTHER VICTIM.\n"
         << "YOU SURVIVE TO TELL THE TALE!\n";
}

// Lines 570-690: type a number and press Enter. Returns NoInput when there is no more input.
// The book counts loop laps while you type, so a line can only be checked once it is finished.
Answer readAnswer(int seconds) {
    cout << flush;
    auto started = chrono::steady_clock::now();
    string line;
    if (!getline(cin, line)) return {Kind::NoInput, 0};
    if (chrono::duration<double>(chrono::steady_clock::now() - started).count() > seconds)
        return {Kind::Late, 0};

    string digits;
    for (char key : line) {
        if (key == 'P' || key == 'p') return {Kind::Panic, 0}; // line 610: the Panic Button
        if (key >= '0' && key <= '9') digits += key; // line 620: anything but digits is ignored
    }

    // line 680: VAL("") is 0
    return {Kind::Number, digits.empty() ? 0 : strtod(digits.c_str(), nullptr)};
}

int main() {
    int panics = 0; // P, how many times you used the Panic Button
    double sizeLimit = 1; // X
    double sizeBonus = 6; // Y
    double distanceLimit = 3; // K
    int round = -1; // N

    clearScreen();

    while (true) {
        round++;
        int size = static_cast<int>(floor(rnd() * sizeBonus + sizeLimit)); // line 80: size of monster
        int distance = static_cast<int>(floor(rnd() * distanceLimit + distanceLimit)); // line 90: distance away
        sizeBonus += 0.5;
        sizeLimit += 0.5;
        distanceLimit += 0.5;

        cout << "\n\nSIZE OF MONSTER: " << size << "\n\nDISTANCE AWAY: " << distance
             << "\n\nMUSCULAR EFFORT? ";
        Answer answer = readAnswer(SECONDS_TO_ANSWER);

        // Lines 390-540: the Panic Button, which can be pressed again at the adrenalin question
        bool saved = false;
        while (answer.kind == Kind::Panic) {
            panics++;
            if (panics == 4) {
                clearScreen();
                cout << "YOU BLACKED OUT\n";
                return 0;
            }

            int oxygen = uniform_int_distribution<int>(1, 9)(rng);
            int adrenalin = uniform_int_distribution<int>(1, 9)(rng);
            clearScreen();
            if (panics == 3) cout << "YOU ARE SEEING STARS\n";
            cout << "PANIC ON!!\n\n"
                 << "HEARTBEAT INCREASE: " << oxygen * adrenalin << "\n"
                 << "OXYGEN SUPPLY=" << oxygen << "\n\n"
                 << "AMOUNT OF ADRENALIN ? ";
            answer = readAnswer(SECONDS_TO_ANSWER_IN_PANIC);

            if (answer.kind == Kind::Number) {
                // line 540: a wrong answer ends like a late one
                if (answer.number != adrenalin) answer = {Kind::Late, 0};
                else saved = true;
            }
        }

        if (answer.kind == Kind::NoInput) return 0; // No more input: give up quietly

        if (saved) {
            clearScreen(); // line 550: no "KEPT AT BAY" after a panic
            if (round < 11) continue;
            survived();
            break;
        }

        if (answer.kind == Kind::Late || answer.number != static_cast<double>(size) * distance) { // line 230
            clearScreen();
            cout << "YOU HAVE BEEN CRUSHED\n"
                 << "TO A PULP IN THE\n"
                 << "MONSTER'S HUGE ARMS\n\n"
                 << "YOU SURVIVED " << round << " ROUNDS\n";
            break;
        }

        clearScreen();
        cout << "MONSTER KEPT AT BAY\n";
        if (round < 11) continue; // line 260: twelve rounds, numbered 0 to 11
        survived();
        break;
    }
}
```

</details>
## Explanation

Each round the program picks a monster size `G` and a distance `I` (lines 80-90). The limits creep up by 0.5 every round (lines 100-120), so the sums get harder as the match goes on. You win a round by typing `G*I` (line 230). Twelve rounds are numbered 0 to 11, and line 260 sends you back for more until `N` reaches 11.

The Panic Button swaps the sum for a smaller one. The program picks `WX` and `WY` between 1 and 9 and shows `W=WX*WY` as the heartbeat increase together with the oxygen supply `WX`. You answer `WY`, which is `W` divided by `WX`. A correct answer skips the round, but the fourth press ends the game with a blackout, and the third shows a warning (lines 430-450). You can press `P` again at the adrenalin question, which counts as another panic.

Answers are read key by key in the book (lines 570-690). Only digits are collected, `P` jumps to the panic routine, and Enter ends the answer. `Q` counts laps of that loop, and if it reaches the limit before you finish, the monster wins (lines 650-660). A panic starts at `Q=100`, so it gives you less time.

A few details come straight from the book and are kept on purpose:

- A wrong answer, an empty answer and a late answer all end the same way: `YOU HAVE BEEN CRUSHED` and `YOU SURVIVED N ROUNDS`, where `N` is the round you failed, counted from 0.
- After a won round the screen is cleared and `MONSTER KEPT AT BAY` stays on top. After a panic round nothing is printed.
- The book counts loop laps, which depends on the speed of the computer. The ZX-81 listing does the same as the book (`Q=Q+1`, limit 500 laps). The modern ports use a stopwatch instead, 15 seconds for the sum and 12 seconds for the adrenalin (400 laps of 500). In the ports the answer is checked when you press Enter, so a late answer is noticed then and not while you type; in the ZX-81 listing the time runs out while you type.
- `INKEY$` reads one key without Enter. The ports ask for a line, where non-digits are ignored and `P` (or `p`) means panic.
- The printed listing has two small mistakes. The text beside line 660 talks about `Q=1000`, but the listing says `Q=500`, and the conversion lines give other limits (250 and 1000) for other computers. Line 10 is missing, the listing starts at line 20 (the ZX-81 listing uses line 10 for `RAND 0`). The ZX-81 listing uses the limit in the listing, `Q=500`. Neither changes the game.

The ZX-81 BASIC listing is converted by hand from the book's standard BASIC for a real ZX-81, and it was run on the real ZX-81 ROM in the ZEsarUX emulator. The changes: `RND(1)` became `RND` (no argument); `RAND 0` seeds the random numbers; `CLS:IF` was split into two lines (one statement per line); Enter is `CHR$ 118` on the ZX-81, not `CHR$(13)`; the digit test compares characters (`A$<"0" OR A$>"9"`) because `VAL` of an empty or non-numeric string is an error on the ZX-81, and an empty answer is `0` so it counts as wrong, as in the book; after each accepted digit the program waits for the key to be released (line 645), because one lap takes about 8 frames and one key press would otherwise give several digits; `!` and `'` do not exist, so `PHEW!!!!` is `PHEW....`, `PANIC ON!!` is `PANIC ON`, the last line ends with a full stop and `MONSTER'S` is `MONSTERS`. The lap counter works as in the book: on a ZX-81 in SLOW mode 500 laps took about 83 seconds when measured in the emulator (4155 frames at 50 Hz, with no key pressed), and a panic, which starts at `Q=100`, leaves 400 laps, about 68 seconds. The time spent waiting for a key to be released is not counted. A real play was tried on the ROM: a won round, a wrong answer, a late answer, the panic button (also at the adrenalin question, with the warning on the third press and `YOU BLACKED OUT` on the fourth), a wrong and a late adrenalin answer, and all twelve rounds up to `YOU SURVIVE TO TELL THE TALE.`

The OOP versions split the same rules into `Monster` (size and distance for a round), `PanicAttack` (the smaller sum), `MonsterGame` (the twelve rounds and the panic counter) and `ConsoleInput` (the stopwatch and the keyboard). Pass a seed to replay the same monsters.

## Challenges

1. **Endurance Mode** – Remove the 12-round limit and see how long you can last as numbers creep upward.
2. **Combo Bonus** – Track streaks of correct answers and award extra points for consecutive wins without panicking.
3. **Multiplayer Brain** – Alternate rounds between two players and see who keeps their nerves the longest.

## Copyright

These programs are adaptations of the original _Usborne Computer Guides_ published in the 1980s. The books are free to download for personal or educational use from [Usborne’s Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Weird Computer Games](./).
