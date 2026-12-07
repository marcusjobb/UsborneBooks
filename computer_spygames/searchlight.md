# Searchlight

**Book**: _[Computer Spy Games](https://drive.google.com/file/d/0Bxv0SsvibDMTdGY0VEQzSGZnelU/view?resourcekey=0-twRy7ZBMfpwWVPpIrYm3rA)_  

**Author**: [Jenny Tyler and Chris Oxlade](https://github.com/marcusjobb/UsborneBooks)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)  

## Story

A mission most secret and desperately dangerous must be undertaken this very night — by you.

You must cross a closely watched section of enemy territory and return, avoiding their gigantic and very powerful searchlight. There are rocks, bushes and other obstacles to hide behind, but there are no second chances — once they've seen you, you've had it. When you have completed one mission successfully, there is another, even more difficult, to undertake. Keep going, we are all depending on your success.

Use key M to move right and N to move left. To complete one mission you must go right across from left to right and back again.

## Pseudocode

```plaintext
START
SET mission = 1, moves = 0, ticks = 0
LOOP forever
    SET position = 0, reached_far_end = false
    SET light = off, counters = 0, timer = 10
    DRAW the cover for this mission and the spy at position 0

    LOOP until the spy is back home:
        READ one key without waiting (N, M or nothing)
        IF N THEN move one step left
        IF M THEN move one step right
        STAY inside 0 to 19
        IF position is 19 THEN reached_far_end = true
        IF position is 0 AND reached_far_end THEN spy is home

        IF the spy moved THEN moves = moves + 1
        ticks = ticks + 1

        UPDATE the searchlight timer:
            IF light is on THEN count on-ticks
            IF on-ticks = timer THEN light off, new timer from 12 - mission
            IF light is off THEN count off-ticks
            IF off-ticks = timer THEN light on, new timer from 8 - mission
        DRAW the light, the cover and the spy

        IF light is on AND the spy stands in a gap in the cover THEN
            PRINT "YOU HAVE BEEN SEEN"
            PRINT "YOU SCORED " (mission - 1 + moves / ticks) * 100
            ASK "ANOTHER GO? (Y/N)"
            IF yes THEN start over ELSE PRINT "BYE....." and end
    END LOOP

    mission = mission + 1 (never more than 7)
END LOOP
```

## Flowchart

```mermaid
flowchart TD
    Start --> Init[Mission 1, moves and ticks to 0]
    Init --> Round[Spy at position 0, light off, timer 10]
    Round --> Key[Read a key: N, M or nothing]
    Key --> Move[Move the spy and note if it moved]
    Move --> Count[Count the tick]
    Count --> Timer[Update the searchlight timer]
    Timer --> Draw[Draw light, cover and spy]
    Draw --> Caught{Light on and spy in a gap?}
    Caught -->|Yes| Seen["Print: YOU HAVE BEEN SEEN"]
    Seen --> Score[Print the score]
    Score --> Again{Another go?}
    Again -->|Yes| Init
    Again -->|No| End[Print BYE and end]
    Caught -->|No| Home{Reached the far end and back to 0?}
    Home -->|No| Key
    Home -->|Yes| Next[Next mission, at most 7]
    Next --> Round
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- zx81 ok -->

```basic
10 GOSUB 800
20 LET A=1
30 LET G=0
40 LET S=0
50 CLS
60 PRINT AT 12,0;A$(A)
70 LET F=0
80 LET N=0
90 LET NN=0
100 GOSUB 600
110 LET L=0
120 LET C=0
130 LET TC=10
140 LET C1=0
150 LET I$=INKEY$
160 IF I$="N" THEN LET NN=N-1
170 IF I$="M" THEN LET NN=N+1
180 IF NN>19 THEN LET NN=19
190 IF NN<0 THEN LET NN=0
200 IF NN=19 AND F=0 THEN LET F=1
210 IF NN=0 AND F=1 THEN LET F=2
220 GOSUB 600
230 IF N<>NN THEN LET S=S+1
240 LET N=NN
250 LET G=G+1
260 GOSUB 700
270 IF L=1 AND A$(A,N+1)=" " THEN GOTO 400
280 FOR T=1 TO 20
290 NEXT T
300 IF F<2 THEN GOTO 150
310 LET A=A+1
320 IF A=8 THEN LET A=7
330 GOTO 50
400 PRINT AT 1,4;"YOU HAVE BEEN SEEN"
410 PRINT AT 5,4;"YOU SCORED ";INT ((A-1+S/G)*100)
420 PRINT AT 7,4;"ANOTHER GO? (Y/N)"
430 INPUT C$
440 IF C$="Y" THEN RUN
450 PRINT AT 9,4;"BYE....."
460 STOP
600 PRINT AT 13,N;" "
610 PRINT AT 13,NN;"S"
620 RETURN
700 IF L=1 THEN LET C=C+1
710 IF C<>TC THEN GOTO 750
720 LET L=0
730 LET C=0
740 LET TC=INT (RND*8+(12-A))
745 PRINT AT 3,10;" "
750 IF L=0 THEN LET C1=C1+1
760 IF C1<>TC THEN RETURN
770 LET L=1
780 LET C1=0
790 LET TC=INT (RND*10+(8-A))
795 PRINT AT 3,10;"*"
797 RETURN
800 DIM A$(7,20)
810 LET A$(1)="== = = ==  == = = =="
820 LET A$(2)="==  = ==  == =  == ="
830 LET A$(3)="=  ==  = =  =   =  ="
840 LET A$(4)="=  =  =   =   ==   ="
850 LET A$(5)="=   =   = =   =    ="
860 LET A$(6)="=    =  =    =   = ="
870 LET A$(7)="=   =     =    =   ="
880 RETURN
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Collections.Generic;

class Searchlight
{
    // The obstacles for each mission, from the DATA lines in the book
    static readonly string[] obstacles =
    {
        "== = = ==  == = = ==",
        "==  = ==  == =  == =",
        "=  ==  = =  =   =  =",
        "=  =  =   =   ==   =",
        "=   =   = =   =    =",
        "=    =  =    =   = =",
        "=   =     =    =   =",
    };

    static readonly Random rnd = new Random();
    static readonly Queue<char> pending = new Queue<char>();

    static void Main()
    {
        while (true) // RUN
        {
            int a = 1, g = 0, s = 0;
            bool seen = false;

            while (!seen) // One mission
            {
                string row = obstacles[a - 1];
                int f = 0, n = 0;
                bool light = false;
                int c = 0, tc = 10, c1 = 0;
                Draw(row, n, light);

                while (f < 2)
                {
                    char? key = NextKey();
                    if (key is null) return; // No more input: give up quietly

                    int nn = n;
                    if (key == 'N') nn = n - 1;
                    if (key == 'M') nn = n + 1;
                    nn = Math.Clamp(nn, 0, 19);
                    if (nn == 19 && f == 0) f = 1;
                    if (nn == 0 && f == 1) f = 2;

                    if (n != nn) s++;
                    n = nn;
                    g++;

                    // The searchlight's own timer (lines 400-440)
                    if (light) c++;
                    if (light && c == tc)
                    {
                        light = false; c = 0;
                        tc = (int)(rnd.NextDouble() * 8 + (12 - a));
                    }
                    if (!light) c1++;
                    if (!light && c1 == tc)
                    {
                        light = true; c1 = 0;
                        tc = (int)(rnd.NextDouble() * 10 + (8 - a));
                    }

                    Draw(row, n, light);

                    if (row[n] == ' ' && light)
                    {
                        seen = true;
                        break;
                    }
                }

                if (!seen) a = Math.Min(a + 1, 7);
            }

            Console.WriteLine();
            Console.WriteLine("YOU HAVE BEEN SEEN");
            Console.WriteLine();
            Console.WriteLine($"YOU SCORED {(int)((a - 1 + (double)s / g) * 100)}");
            Console.WriteLine();
            Console.WriteLine("ANOTHER GO? (Y/N)");
            string? again = Console.ReadLine();
            if (again is null) return;
            if (again.Trim().ToUpper() != "Y")
            {
                Console.WriteLine("BYE.....");
                return;
            }
        }
    }

    // One character is one tick. An empty line is one tick of waiting.
    static char? NextKey()
    {
        if (pending.Count == 0)
        {
            string? line = Console.ReadLine();
            if (line is null) return null;
            if (line.Length == 0) return ' ';
            foreach (char ch in line.ToUpper()) pending.Enqueue(ch);
        }
        return pending.Dequeue();
    }

    static void Draw(string row, int n, bool light)
    {
        Console.Write("\x1b[2J\x1b[H");
        Console.WriteLine("\n\n");
        Console.WriteLine(light ? new string(' ', 10) + "*" : "");
        Console.Write(new string('\n', 8));
        Console.WriteLine(row);
        Console.WriteLine(new string(' ', n) + "S");
        Console.WriteLine("(N = LEFT, M = RIGHT, ENTER = WAIT)");
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Spy` knows how to move and when it is home, `Searchlight` runs its own on/off timer, `Terrain` holds the cover for each mission and `Score` keeps the book's score. `SearchlightGame` only decides who does what, and the keyboard hides behind `IPlayerInput`. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same searchlight.

#### Program.cs

```csharp
// Pick a seed to replay the same searchlight: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new SearchlightGame(random, new ConsoleInput());
game.Run();
```

#### SearchlightGame.cs

```csharp
// Runs mission after mission until the searchlight catches you.
public class SearchlightGame(Random random, IPlayerInput input)
{
    public void Run()
    {
        while (true)
        {
            Score? score = PlayUntilSeen();
            if (score is null) return; // No more input

            Console.WriteLine();
            Console.WriteLine("YOU HAVE BEEN SEEN");
            Console.WriteLine();
            Console.WriteLine($"YOU SCORED {score.Points}");
            Console.WriteLine();
            Console.WriteLine("ANOTHER GO? (Y/N)");

            bool? again = input.AnswersYes();
            if (again is null) return;
            if (again == false)
            {
                Console.WriteLine("BYE.....");
                return;
            }
        }
    }

    // Returns the score when you are seen, or null if the input ran out
    private Score? PlayUntilSeen()
    {
        var score = new Score();
        int mission = 1;

        while (true)
        {
            var terrain = Terrain.ForMission(mission);
            var spy = new Spy();
            var light = new Searchlight(random);
            Screen.Draw(terrain, spy, light);

            while (!spy.IsHome)
            {
                char? key = input.NextKey();
                if (key is null) return null;

                bool moved = spy.Obey(key.Value);
                score.Tick(moved);
                light.Tick(mission);
                Screen.Draw(terrain, spy, light);

                if (light.IsOn && terrain.IsOpen(spy.Position))
                {
                    score.Mission = mission;
                    return score;
                }
            }

            mission = Math.Min(mission + 1, Terrain.Missions);
        }
    }
}
```

#### Terrain.cs

```csharp
// One row of rocks, bushes and other cover (=) for each mission.
public class Terrain
{
    public const int Width = 20;
    public const int Missions = 7;

    private static readonly string[] rows =
    {
        "== = = ==  == = = ==",
        "==  = ==  == =  == =",
        "=  ==  = =  =   =  =",
        "=  =  =   =   ==   =",
        "=   =   = =   =    =",
        "=    =  =    =   = =",
        "=   =     =    =   =",
    };

    private Terrain(string row)
    {
        Row = row;
    }

    public string Row { get; }

    public static Terrain ForMission(int mission) => new(rows[mission - 1]);

    public bool IsOpen(int position) => Row[position] == ' ';
}
```

#### Spy.cs

```csharp
// You. Out to the far end of the strip, then back home again.
public class Spy
{
    private bool reachedFarEnd;

    public int Position { get; private set; }

    public bool IsHome { get; private set; }

    // N moves left, M moves right, anything else waits. Returns true if you moved.
    public bool Obey(char key)
    {
        int next = Position;
        if (key == 'N') next--;
        if (key == 'M') next++;
        next = Math.Clamp(next, 0, Terrain.Width - 1);

        if (next == Terrain.Width - 1) reachedFarEnd = true;
        if (next == 0 && reachedFarEnd) IsHome = true;

        bool moved = next != Position;
        Position = next;
        return moved;
    }
}
```

#### Searchlight.cs

```csharp
// The searchlight runs on its own timer: it stays off for a while,
// then on for a while, and the times get meaner each mission.
public class Searchlight(Random random)
{
    private int onTicks;
    private int offTicks;
    private int switchAt = 10;

    public bool IsOn { get; private set; }

    public void Tick(int mission)
    {
        if (IsOn)
        {
            onTicks++;
            if (onTicks == switchAt)
            {
                IsOn = false;
                onTicks = 0;
                switchAt = (int)(random.NextDouble() * 8 + (12 - mission));
            }
        }

        if (!IsOn)
        {
            offTicks++;
            if (offTicks == switchAt)
            {
                IsOn = true;
                offTicks = 0;
                switchAt = (int)(random.NextDouble() * 10 + (8 - mission));
            }
        }
    }
}
```

#### Score.cs

```csharp
// The book's score: missions done, plus how much of the time you kept moving.
public class Score
{
    private int moves;
    private int ticks;

    public int Mission { get; set; } = 1;

    public void Tick(bool moved)
    {
        ticks++;
        if (moved) moves++;
    }

    public int Points => (int)((Mission - 1 + (double)moves / ticks) * 100);
}
```

#### Screen.cs

```csharp
public static class Screen
{
    // Light at row 3, cover at row 12 and you at row 13, like the book
    public static void Draw(Terrain terrain, Spy spy, Searchlight light)
    {
        Console.Write("\x1b[2J\x1b[H");
        Console.WriteLine("\n\n");
        Console.WriteLine(light.IsOn ? new string(' ', 10) + "*" : "");
        Console.Write(new string('\n', 8));
        Console.WriteLine(terrain.Row);
        Console.WriteLine(new string(' ', spy.Position) + "S");
        Console.WriteLine("(N = LEFT, M = RIGHT, ENTER = WAIT)");
    }
}
```

#### IPlayerInput.cs

```csharp
// What the game needs from the player. Where it comes from
// (keyboard, test, a very patient spy) is somebody else's problem.
public interface IPlayerInput
{
    // One key per tick, or null when there is no more input
    char? NextKey();

    // Null when there is no more input
    bool? AnswersYes();
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    private readonly Queue<char> pending = new();

    // One character is one tick. An empty line is one tick of waiting.
    public char? NextKey()
    {
        if (pending.Count == 0)
        {
            string? line = Console.ReadLine();
            if (line is null) return null;
            if (line.Length == 0) return ' ';
            foreach (char ch in line.ToUpper()) pending.Enqueue(ch);
        }
        return pending.Dequeue();
    }

    public bool? AnswersYes()
    {
        string? line = Console.ReadLine();
        if (line is null) return null;
        return line.Trim().ToUpper() == "Y";
    }
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import random

# The obstacles for each mission, from the DATA lines in the book
OBSTACLES = [
    "== = = ==  == = = ==",
    "==  = ==  == =  == =",
    "=  ==  = =  =   =  =",
    "=  =  =   =   ==   =",
    "=   =   = =   =    =",
    "=    =  =    =   = =",
    "=   =     =    =   =",
]


def draw(row, n, light):
    print("\x1b[2J\x1b[H", end="")
    print("\n\n")
    print(" " * 10 + "*" if light else "")
    print("\n" * 8, end="")
    print(row)
    print(" " * n + "S")
    print("(N = LEFT, M = RIGHT, ENTER = WAIT)")


def keys():
    """One character is one tick. An empty line is one tick of waiting."""
    while True:
        try:
            line = input()
        except EOFError:
            return
        if line == "":
            yield ""
        for ch in line:
            yield ch.upper()


def searchlight():
    key_stream = keys()

    while True:  # RUN
        a, g, s = 1, 0, 0

        while True:  # One mission
            row = OBSTACLES[a - 1]
            f, n = 0, 0
            light, c, tc, c1 = False, 0, 10, 0
            draw(row, n, light)
            seen = False

            while f < 2:
                key = next(key_stream, None)
                if key is None:
                    return  # No more input: give up quietly

                nn = n
                if key == "N":
                    nn = n - 1
                if key == "M":
                    nn = n + 1
                nn = max(0, min(19, nn))
                if nn == 19 and f == 0:
                    f = 1
                if nn == 0 and f == 1:
                    f = 2

                if n != nn:
                    s += 1
                n = nn
                g += 1

                # The searchlight's own timer (lines 400-440)
                if light:
                    c += 1
                if light and c == tc:
                    light, c = False, 0
                    tc = int(random.random() * 8 + (12 - a))
                if not light:
                    c1 += 1
                if not light and c1 == tc:
                    light, c1 = True, 0
                    tc = int(random.random() * 10 + (8 - a))

                draw(row, n, light)

                if row[n] == " " and light:
                    seen = True
                    break

            if seen:
                break
            a = min(a + 1, 7)

        print()
        print("YOU HAVE BEEN SEEN")
        print()
        print(f"YOU SCORED {int((a - 1 + s / g) * 100)}")
        print()
        print("ANOTHER GO? (Y/N)")
        try:
            again = input()
        except EOFError:
            return
        if again.strip().upper() != "Y":
            print("BYE.....")
            return


if __name__ == "__main__":
    searchlight()
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.ArrayDeque;
import java.util.Deque;
import java.util.Random;
import java.util.Scanner;

public class Searchlight {
    // The obstacles for each mission, from the DATA lines in the book
    static final String[] OBSTACLES = {
        "== = = ==  == = = ==",
        "==  = ==  == =  == =",
        "=  ==  = =  =   =  =",
        "=  =  =   =   ==   =",
        "=   =   = =   =    =",
        "=    =  =    =   = =",
        "=   =     =    =   =",
    };

    static final Random rnd = new Random();
    static final Scanner scanner = new Scanner(System.in);
    static final Deque<Character> pending = new ArrayDeque<>();

    public static void main(String[] args) {
        while (true) { // RUN
            int a = 1, g = 0, s = 0;
            boolean seen = false;

            while (!seen) { // One mission
                String row = OBSTACLES[a - 1];
                int f = 0, n = 0;
                boolean light = false;
                int c = 0, tc = 10, c1 = 0;
                draw(row, n, light);

                while (f < 2) {
                    Character key = nextKey();
                    if (key == null) return; // No more input: give up quietly

                    int nn = n;
                    if (key == 'N') nn = n - 1;
                    if (key == 'M') nn = n + 1;
                    nn = Math.max(0, Math.min(19, nn));
                    if (nn == 19 && f == 0) f = 1;
                    if (nn == 0 && f == 1) f = 2;

                    if (n != nn) s++;
                    n = nn;
                    g++;

                    // The searchlight's own timer (lines 400-440)
                    if (light) c++;
                    if (light && c == tc) {
                        light = false;
                        c = 0;
                        tc = (int) (rnd.nextDouble() * 8 + (12 - a));
                    }
                    if (!light) c1++;
                    if (!light && c1 == tc) {
                        light = true;
                        c1 = 0;
                        tc = (int) (rnd.nextDouble() * 10 + (8 - a));
                    }

                    draw(row, n, light);

                    if (row.charAt(n) == ' ' && light) {
                        seen = true;
                        break;
                    }
                }

                if (!seen) a = Math.min(a + 1, 7);
            }

            System.out.println();
            System.out.println("YOU HAVE BEEN SEEN");
            System.out.println();
            System.out.println("YOU SCORED " + (int) ((a - 1 + (double) s / g) * 100));
            System.out.println();
            System.out.println("ANOTHER GO? (Y/N)");
            if (!scanner.hasNextLine()) return;
            if (!scanner.nextLine().trim().equalsIgnoreCase("Y")) {
                System.out.println("BYE.....");
                return;
            }
        }
    }

    // One character is one tick. An empty line is one tick of waiting.
    static Character nextKey() {
        if (pending.isEmpty()) {
            if (!scanner.hasNextLine()) return null;
            String line = scanner.nextLine();
            if (line.isEmpty()) return ' ';
            for (char ch : line.toUpperCase().toCharArray()) pending.add(ch);
        }
        return pending.poll();
    }

    static void draw(String row, int n, boolean light) {
        System.out.print("\u001b[2J\u001b[H");
        System.out.println("\n\n");
        System.out.println(light ? " ".repeat(10) + "*" : "");
        System.out.print("\n".repeat(8));
        System.out.println(row);
        System.out.println(" ".repeat(n) + "S");
        System.out.println("(N = LEFT, M = RIGHT, ENTER = WAIT)");
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same searchlight.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same searchlight: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        SearchlightGame game = new SearchlightGame(random, new ConsoleInput());
        game.run();
    }
}
```

#### SearchlightGame.java

```java
import java.util.Random;

// Runs mission after mission until the searchlight catches you.
public class SearchlightGame {
    private final Random random;
    private final PlayerInput input;

    public SearchlightGame(Random random, PlayerInput input) {
        this.random = random;
        this.input = input;
    }

    public void run() {
        while (true) {
            Score score = playUntilSeen();
            if (score == null) return; // No more input

            System.out.println();
            System.out.println("YOU HAVE BEEN SEEN");
            System.out.println();
            System.out.println("YOU SCORED " + score.points());
            System.out.println();
            System.out.println("ANOTHER GO? (Y/N)");

            Boolean again = input.answersYes();
            if (again == null) return;
            if (!again) {
                System.out.println("BYE.....");
                return;
            }
        }
    }

    // Returns the score when you are seen, or null if the input ran out
    private Score playUntilSeen() {
        Score score = new Score();
        int mission = 1;

        while (true) {
            Terrain terrain = Terrain.forMission(mission);
            Spy spy = new Spy();
            Searchlight light = new Searchlight(random);
            Screen.draw(terrain, spy, light);

            while (!spy.isHome()) {
                Character key = input.nextKey();
                if (key == null) return null;

                boolean moved = spy.obey(key);
                score.tick(moved);
                light.tick(mission);
                Screen.draw(terrain, spy, light);

                if (light.isOn() && terrain.isOpen(spy.position())) {
                    score.setMission(mission);
                    return score;
                }
            }

            mission = Math.min(mission + 1, Terrain.MISSIONS);
        }
    }
}
```

#### Terrain.java

```java
// One row of rocks, bushes and other cover (=) for each mission.
public class Terrain {
    public static final int WIDTH = 20;
    public static final int MISSIONS = 7;

    private static final String[] ROWS = {
        "== = = ==  == = = ==",
        "==  = ==  == =  == =",
        "=  ==  = =  =   =  =",
        "=  =  =   =   ==   =",
        "=   =   = =   =    =",
        "=    =  =    =   = =",
        "=   =     =    =   =",
    };

    private final String row;

    private Terrain(String row) {
        this.row = row;
    }

    public static Terrain forMission(int mission) {
        return new Terrain(ROWS[mission - 1]);
    }

    public String row() {
        return row;
    }

    public boolean isOpen(int position) {
        return row.charAt(position) == ' ';
    }
}
```

#### Spy.java

```java
// You. Out to the far end of the strip, then back home again.
public class Spy {
    private int position = 0;
    private boolean reachedFarEnd = false;
    private boolean home = false;

    public int position() {
        return position;
    }

    public boolean isHome() {
        return home;
    }

    // N moves left, M moves right, anything else waits. Returns true if you moved.
    public boolean obey(char key) {
        int next = position;
        if (key == 'N') next--;
        if (key == 'M') next++;
        next = Math.max(0, Math.min(Terrain.WIDTH - 1, next));

        if (next == Terrain.WIDTH - 1) reachedFarEnd = true;
        if (next == 0 && reachedFarEnd) home = true;

        boolean moved = next != position;
        position = next;
        return moved;
    }
}
```

#### Searchlight.java

```java
import java.util.Random;

// The searchlight runs on its own timer: it stays off for a while,
// then on for a while, and the times get meaner each mission.
public class Searchlight {
    private final Random random;
    private boolean on = false;
    private int onTicks = 0;
    private int offTicks = 0;
    private int switchAt = 10;

    public Searchlight(Random random) {
        this.random = random;
    }

    public boolean isOn() {
        return on;
    }

    public void tick(int mission) {
        if (on) {
            onTicks++;
            if (onTicks == switchAt) {
                on = false;
                onTicks = 0;
                switchAt = (int) (random.nextDouble() * 8 + (12 - mission));
            }
        }

        if (!on) {
            offTicks++;
            if (offTicks == switchAt) {
                on = true;
                offTicks = 0;
                switchAt = (int) (random.nextDouble() * 10 + (8 - mission));
            }
        }
    }
}
```

#### Score.java

```java
// The book's score: missions done, plus how much of the time you kept moving.
public class Score {
    private int moves = 0;
    private int ticks = 0;
    private int mission = 1;

    public void setMission(int mission) {
        this.mission = mission;
    }

    public void tick(boolean moved) {
        ticks++;
        if (moved) moves++;
    }

    public int points() {
        return (int) ((mission - 1 + (double) moves / ticks) * 100);
    }
}
```

#### Screen.java

```java
public final class Screen {
    private Screen() {
    }

    // Light at row 3, cover at row 12 and you at row 13, like the book
    public static void draw(Terrain terrain, Spy spy, Searchlight light) {
        System.out.print("\u001b[2J\u001b[H");
        System.out.println("\n\n");
        System.out.println(light.isOn() ? " ".repeat(10) + "*" : "");
        System.out.print("\n".repeat(8));
        System.out.println(terrain.row());
        System.out.println(" ".repeat(spy.position()) + "S");
        System.out.println("(N = LEFT, M = RIGHT, ENTER = WAIT)");
    }
}
```

#### PlayerInput.java

```java
// What the game needs from the player. Where it comes from
// (keyboard, test, a very patient spy) is somebody else's problem.
public interface PlayerInput {
    // One key per tick, or null when there is no more input
    Character nextKey();

    // Null when there is no more input
    Boolean answersYes();
}
```

#### ConsoleInput.java

```java
import java.util.ArrayDeque;
import java.util.Deque;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);
    private final Deque<Character> pending = new ArrayDeque<>();

    // One character is one tick. An empty line is one tick of waiting.
    @Override
    public Character nextKey() {
        if (pending.isEmpty()) {
            if (!scanner.hasNextLine()) return null;
            String line = scanner.nextLine();
            if (line.isEmpty()) return ' ';
            for (char ch : line.toUpperCase().toCharArray()) pending.add(ch);
        }
        return pending.poll();
    }

    @Override
    public Boolean answersYes() {
        if (!scanner.hasNextLine()) return null;
        return scanner.nextLine().trim().equalsIgnoreCase("Y");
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
#include <deque>
#include <random>
#include <optional>
#include <algorithm>
#include <cctype>

// The obstacles for each mission, from the DATA lines in the book
const std::string obstacles[7] = {
    "== = = ==  == = = ==",
    "==  = ==  == =  == =",
    "=  ==  = =  =   =  =",
    "=  =  =   =   ==   =",
    "=   =   = =   =    =",
    "=    =  =    =   = =",
    "=   =     =    =   =",
};

std::mt19937 rng(std::random_device{}());
std::deque<char> pending;

double rnd() {
    return std::uniform_real_distribution<double>(0.0, 1.0)(rng);
}

// One character is one tick. An empty line is one tick of waiting.
std::optional<char> nextKey() {
    if (pending.empty()) {
        std::string line;
        if (!std::getline(std::cin, line)) return std::nullopt;
        if (line.empty()) return ' ';
        for (char ch : line) pending.push_back(static_cast<char>(std::toupper(static_cast<unsigned char>(ch))));
    }
    char key = pending.front();
    pending.pop_front();
    return key;
}

void draw(const std::string& row, int n, bool light) {
    std::cout << "\x1b[2J\x1b[H";
    std::cout << "\n\n\n";
    std::cout << (light ? std::string(10, ' ') + "*" : "") << "\n";
    std::cout << std::string(8, '\n');
    std::cout << row << "\n";
    std::cout << std::string(n, ' ') << "S\n";
    std::cout << "(N = LEFT, M = RIGHT, ENTER = WAIT)" << std::endl;
}

int main() {
    while (true) { // RUN
        int a = 1, g = 0, s = 0;
        bool seen = false;

        while (!seen) { // One mission
            const std::string& row = obstacles[a - 1];
            int f = 0, n = 0;
            bool light = false;
            int c = 0, tc = 10, c1 = 0;
            draw(row, n, light);

            while (f < 2) {
                std::optional<char> key = nextKey();
                if (!key) return 0; // No more input: give up quietly

                int nn = n;
                if (*key == 'N') nn = n - 1;
                if (*key == 'M') nn = n + 1;
                nn = std::clamp(nn, 0, 19);
                if (nn == 19 && f == 0) f = 1;
                if (nn == 0 && f == 1) f = 2;

                if (n != nn) s++;
                n = nn;
                g++;

                // The searchlight's own timer (lines 400-440)
                if (light) c++;
                if (light && c == tc) {
                    light = false;
                    c = 0;
                    tc = static_cast<int>(rnd() * 8 + (12 - a));
                }
                if (!light) c1++;
                if (!light && c1 == tc) {
                    light = true;
                    c1 = 0;
                    tc = static_cast<int>(rnd() * 10 + (8 - a));
                }

                draw(row, n, light);

                if (row[n] == ' ' && light) {
                    seen = true;
                    break;
                }
            }

            if (!seen) a = std::min(a + 1, 7);
        }

        std::cout << "\nYOU HAVE BEEN SEEN\n\n";
        std::cout << "YOU SCORED " << static_cast<int>((a - 1 + static_cast<double>(s) / g) * 100) << "\n\n";
        std::cout << "ANOTHER GO? (Y/N)" << std::endl;
        std::string again;
        if (!std::getline(std::cin, again)) return 0;
        if (again != "Y" && again != "y") {
            std::cout << "BYE....." << std::endl;
            return 0;
        }
    }
}
```

</details>

## Explanation

You creep along a 20-step strip of enemy territory, ducking between the gaps in your cover while an enemy searchlight switches on and off on its own timer. Reach the far end and make it back to the start to clear a mission. If the light is on while you stand in a gap, it is over. Each cleared mission gives the searchlight shorter pauses and longer sweeps, and a new row of cover.

The game ticks whether you press a key or not, and standing still counts as a tick where you did not move. That matters for the score, which is `(mission - 1 + moves / ticks) * 100`: the more of the time you keep moving, the higher it gets. The book (and the ZX-81 listing) reads the keyboard with `INKEY$` without waiting, so a tick passes whether you press a key or not. The modern versions read one character per tick from a line you type, and an empty line (just Enter) is a tick of waiting. Type `MMM` to take three steps right.

The cover rows are the seven 20-character strings at the end of the listing (`DATA` lines in the book, `LET A$(1)=...` in the ZX-81 version). A space is a gap where the light can see you.

The ZX-81 BASIC listing is converted by hand from the book's standard BASIC so that it runs on a real ZX-81: one statement per line (no `:`), `PRINT AT row,column;` instead of `TAB(x,y)`, `RND*n` instead of `RND(1)*n`, a two-dimensional string array `DIM A$(7,20)` with `A$(A,N+1)` instead of `DATA`/`READ` and `MID$`, `INT (` with a space, and the searchlight timer, drawing and game-over code split into short subroutines. The text after "YOU HAVE BEEN SEEN" is placed on fixed rows with `PRINT AT`, and the delay loop is shorter. It was run on the real ZX-81 ROM in the ZEsarUX emulator.

## Challenges

1. **Longer light**: Work out how to make the light stay on for longer, as the book itself suggests.
2. **New obstacles**: Change the cover patterns for each level.
3. **Second chance**: Give the player one extra life before the mission ends.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spy Games](./).
