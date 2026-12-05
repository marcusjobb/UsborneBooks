# The Wizard's Wall

**Book**: _[Computer Battlegames](https://drive.google.com/file/d/0Bxv0SsvibDMTVUExUjFhTURCSU0/view?usp=sharing&resourcekey=0-v2liG0G60g8b7DXjJtDBXg)_   
**Author**: [Usborne Publishing](https://usborne.com/)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)
+


## Story

The wall the Wizard built to surround his secret stronghold is no ordinary wall. The stones in it are people, petrified by the Wizard's angry stare, and, what’s more, it can move. If you can break a hole through it with your trusty catapults which fling gigantic boulders, you will destroy the Wizard’s magic powers and turn the stones back into people again. There are problems though – the Wizard is working on a spell which stops missiles in mid-air and sends them back where they came from. Sometimes he can make it work...

If you don’t succeed, you will become just another stone in the Wizard’s Wall!!!!

## Pseudocode

```plaintext
START
Display "WIZARD'S WALL"
Ask "DO YOU WANT ANY HELP?" and show the help text on Y
Get difficulty Q (5 = easy, 1 = difficult)
Build the wall: 8 rows high, each row 4 stones thick
FOR wall position C = 1 TO 3:
    Set distance D = random 21 to 100
    REPEAT:
        Show the wall cross-section
        IF any row has a hole all the way through THEN victory message and END
        Show distance D
        Set wind W = random -20 to 20 and show its direction
        Get elevation A (1-90) and speed V
        Height H = TAN(A)*(D-W) - 5*(D-W)^2 / (V*COS(A))^2
        Scale H = INT(H/Q)
        IF 1 <= H <= 8 THEN knock the last stone out of row H:
            fast boulder (V*COS(A) > 50): knock out one more
            maybe the wizard repairs the bottom row
            a hit on row 6 or 7 may knock a stone out of the row above
            a hit on row 1 (the key stones) shakes every row above
        IF H < 1 THEN "SHOT WAS TOO NEAR"
        IF H > 8 THEN "SHOT WAS TOO FAR"
    UNTIL RND <= 0.2 (one time in five, the wall moves)
    Display "THE WALL HAS MOVED..."
NEXT C
Display "YOU HAVE BEEN TURNED INTO STONE"
END
```

## Flowchart

```mermaid
graph TD
    Start --> Title[Display 'WIZARD'S WALL']
    Title --> Help{Want help?}
    Help -- Yes --> ShowHelp[Display help text]
    Help -- No --> Difficulty[Get difficulty Q]
    ShowHelp --> Difficulty
    Difficulty --> Initialize[Build the wall: 8 rows, 4 stones thick]
    Initialize --> Position[New wall position: distance D]
    Position --> ShowWall[Display wall cross-section]
    ShowWall --> CheckWin{Hole through the wall?}
    CheckWin -- Yes --> Victory[Show victory message]
    CheckWin -- No --> Wind[Generate and show wind W]
    Wind --> GetInputs[Get elevation A and speed V]
    GetInputs --> Calculate[Calculate scaled height H]
    Calculate --> ValidHeight{1 <= H <= 8?}
    ValidHeight -- Yes --> DamageWall[Knock stones out of row H]
    ValidHeight -- No --> ShowMiss[Too near or too far]
    DamageWall --> WallMove{RND > 0.2?}
    ShowMiss --> WallMove
    WallMove -- Yes, shoot again --> ShowWall
    WallMove -- No --> Moved{Third position?}
    Moved -- No --> Position
    Moved -- Yes --> GameOver[Turned into stone]
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

## ZX-81 BASIC Code

```basic
10 CLS
20 PRINT "WIZARD'S WALL"
30 PRINT
40 PRINT "DO YOU WANT ANY HELP?"
50 INPUT I$
60 IF I$(1)="Y" THEN GOSUB 740
70 PRINT "DIFFICULTY?"
80 PRINT "(5=EASY, 1=DIFFICULT)"
90 INPUT Q
100 DIM W(8,8)
110 DIM E(8)
120 FOR Y=1 TO 8
130 FOR X=1 TO 4
140 LET W(X,Y)=20
150 NEXT X
160 NEXT Y
170 LET Z=0
180 FOR C=1 TO 3
190 LET D=INT(RND*80+21)
200 GOSUB 430
210 IF Z=1 THEN GOTO 1150
220 PRINT "YOU ARE ";D;" YARDS AWAY"
230 LET W=INT(RND*41)-20
240 IF W=0 THEN PRINT "NO WIND"
250 IF W<0 THEN PRINT "WIND TO RIGHT"
260 IF W>0 THEN PRINT "WIND TO LEFT":
270 PRINT "GIVE ELEVATION (1-90)"
280 INPUT A
290 PRINT "GIVE SPEED"
300 INPUT V
310 LET A=A/180*3.1416
320 LET H=TAN(A)*(D-W)-(5*(D-W)**2)/(V*COS(A))**2
330 LET H=INT(H/Q)
340 IF H>0 AND H<9 THEN GOSUB 540
350 IF H<1 THEN PRINT "SHOT WAS TOO NEAR"
360 IF H>8 THEN PRINT "SHOT WAS TOO FAR"
370 IF RND>.2 THEN GOTO 200
380 PRINT "THE WALL HAS MOVED..."
390 NEXT C
400 PRINT "YOU HAVE BEEN TURNED"
410 PRINT "INTO STONE"
420 STOP
430 FOR I=1 TO 30
440 NEXT I
450 CLS
460 PRINT
470 FOR Y=8 TO 1 STEP -1
480 FOR X=1 TO 8
490 PRINT CHR$(W(X,Y));
500 NEXT X
510 PRINT
520 NEXT Y
530 RETURN
540 GOSUB 650
550 LET W(E(H)-1,H)=0
560 IF V*COS(A)>50 THEN LET W(E(H)-2,H)=0
570 IF RND>.5 AND H<>1 THEN LET W(E(1),1)=20
580 IF RND>.5 AND H>5 AND H<8 THEN LET W(E(H+1)-1,H+1)=0
590 IF H>1 THEN GOTO 630
600 FOR Y=2 TO 8
610 IF RND<.5 THEN LET W(E(Y)-1,Y)=0
620 NEXT Y
630 GOSUB 650
640 RETURN
650 FOR Y=1 TO 8
660 LET X=1
670 IF W(X,Y)=0 OR X=8 THEN GOTO 700
680 LET X=X+1
690 GOTO 670
700 LET E(Y)=X
710 IF X=1 THEN LET Z=1
720 NEXT Y
730 RETURN
740 PRINT "YOU ARE ATTACKING THE"
750 PRINT "LAST STRONGHOLD OF THE"
760 PRINT "NOTORIOUS WIZARD, WHO"
770 PRINT "IS HIDDEN BEHIND AN"
780 PRINT "ENDLESS STONE WALL,"
790 PRINT "EACH STONE BEING ONE"
800 PRINT "OF HIS FORMER VICTIMS."
810 PRINT "ONLY YOU CAN ATTACK,"
820 PRINT "AND FREE THEM FROM"
830 PRINT "HIS MAGIC."
840 PRINT "YOU MUST DESTROY THE"
850 PRINT "WALL USING CATAPULTS,"
860 PRINT "BUT BEWARE, THE WIZARD"
870 PRINT "HAS THE POWER TO MOVE"
880 PRINT "THE WALL BACK AND"
890 PRINT "FORTH, AND OCCASIONALLY,"
900 PRINT "TO DEFLECT YOUR SHOTS"
910 PRINT "BACK AT YOU."
920 GOSUB 1110
930 PRINT "AFTER EACH SHOT, YOU ARE"
940 PRINT "SHOWN A CROSS-SECTION"
950 PRINT "OF THE WALL, SHOWING"
960 PRINT "HOW MUCH DAMAGE THERE"
970 PRINT "IS."
980 PRINT "NOTE THERE ARE CERTAIN"
990 PRINT "KEY STONES THAT PRODUCE"
1000 PRINT "LOTS OF DAMAGE, AND"
1010 PRINT "ALSO, THE FASTER THE"
1020 PRINT "BOULDER IS MOVING"
1030 PRINT "HORIZONTALLY, THE MORE"
1040 PRINT "DAMAGE IT WILL CAUSE."
1050 PRINT "CAN YOU DEFEAT THE"
1060 PRINT "WIZARD IN TIME TO SAVE"
1070 PRINT "THE THOUSANDS OF TRAPPED"
1080 PRINT "SOULS......"
1090 GOSUB 1110
1100 RETURN
1110 PRINT "PRESS A KEY ";
1120 IF INKEY$="" THEN GOTO 1120
1130 CLS
1140 RETURN
1150 PRINT "YOU MANAGED TO BREAK"
1160 PRINT "A HOLE IN THE WIZARD'S"
1170 PRINT "WALL - YOU HAVE BEATEN"
1180 PRINT "HIS MAGIC POWERS, AND"
1190 PRINT "FREED HIS VICTIMS."
1200 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;

class WizardsWall
{
    const int Size = 8;
    const int Positions = 3; // The wizard moves the wall twice before you turn to stone

    static readonly Random random = new Random();
    static readonly bool[,] wall = new bool[Size + 1, Size + 1]; // wall[x, y], counted from 1 like the book
    static readonly int[] edge = new int[Size + 1];               // First empty square in each row
    static bool holeInWall = false;

    static void Main()
    {
        Console.WriteLine("Wizard's Wall");
        Console.WriteLine();

        string? help = Ask("Do you want any help?");
        if (help is null) return; // No more input: give up quietly
        if (help.StartsWith("Y") && !ShowHelp()) return;

        Console.WriteLine("Difficulty?");
        double? difficulty = AskNumber("(5=easy, 1=difficult)", q => q >= 1 && q <= 5);
        if (difficulty is null) return;

        // The wall starts four stones thick and eight stones high
        for (int y = 1; y <= Size; y++)
            for (int x = 1; x <= 4; x++)
                wall[x, y] = true;

        for (int position = 1; position <= Positions; position++)
        {
            int distance = random.Next(21, 101);

            while (true)
            {
                DrawWall();
                if (holeInWall)
                {
                    Console.WriteLine("You managed to break a hole in the wizard's wall -");
                    Console.WriteLine("you have beaten his magic powers, and freed his victims.");
                    return;
                }

                Console.WriteLine($"You are {distance} yards away");
                int wind = random.Next(-20, 21);
                if (wind == 0) Console.WriteLine("No wind");
                if (wind < 0) Console.WriteLine("Wind to right");
                if (wind > 0) Console.WriteLine("Wind to left");

                double? elevation = AskNumber("Give elevation (1-90)", a => a >= 1 && a <= 90);
                if (elevation is null) return;
                double? speed = AskNumber("Give speed", v => v >= 1);
                if (speed is null) return;

                // Where the boulder lands on the wall, in stones from the ground
                double angle = elevation.Value / 180 * Math.PI;
                double range = distance - wind;
                double height = Math.Tan(angle) * range
                    - 5 * range * range / Math.Pow(speed.Value * Math.Cos(angle), 2);
                height = Math.Floor(height / difficulty.Value);

                if (height > 0 && height < 9) HitWall((int)height, speed.Value * Math.Cos(angle));
                if (height < 1) Console.WriteLine("Shot was too near");
                if (height > 8) Console.WriteLine("Shot was too far");

                // Most of the time you get another shot from the same place
                if (random.NextDouble() > 0.2) continue;

                Console.WriteLine("The wall has moved...");
                break;
            }
        }

        Console.WriteLine("You have been turned into stone");
    }

    static void HitWall(int row, double horizontalSpeed)
    {
        FindEdges();
        RemoveLastStone(row);
        if (horizontalSpeed > 50) RemoveStone(edge[row] - 2, row);

        // The wizard repairs the bottom row...
        if (random.NextDouble() > 0.5 && row != 1) wall[edge[1], 1] = true;

        // ...but a hit near the top can shake the row above
        if (random.NextDouble() > 0.5 && row > 5 && row < 8) RemoveLastStone(row + 1);

        // The bottom row is the key stone: hitting it shakes the whole wall
        if (row == 1)
            for (int y = 2; y <= Size; y++)
                if (random.NextDouble() < 0.5) RemoveLastStone(y);

        FindEdges();
    }

    static void RemoveLastStone(int row) => RemoveStone(edge[row] - 1, row);

    static void RemoveStone(int x, int row)
    {
        if (x >= 1) wall[x, row] = false; // The book would crash on x = 0
    }

    static void FindEdges()
    {
        for (int y = 1; y <= Size; y++)
        {
            int x = 1;
            while (wall[x, y] && x != Size) x++;
            edge[y] = x;
            if (x == 1) holeInWall = true;
        }
    }

    static void DrawWall()
    {
        Console.WriteLine();
        for (int y = Size; y >= 1; y--)
        {
            for (int x = 1; x <= Size; x++)
                Console.Write(wall[x, y] ? '=' : ' ');
            Console.WriteLine();
        }
    }

    static bool ShowHelp()
    {
        Console.WriteLine("You are attacking the last stronghold of the notorious wizard, who");
        Console.WriteLine("is hidden behind an endless stone wall, each stone being one of his");
        Console.WriteLine("former victims. Only you can attack, and free them from his magic.");
        Console.WriteLine("You must destroy the wall using catapults, but beware, the wizard has");
        Console.WriteLine("the power to move the wall back and forth, and occasionally, to");
        Console.WriteLine("deflect your shots back at you.");
        if (!PressEnter()) return false;

        Console.WriteLine("After each shot, you are shown a cross-section of the wall, showing");
        Console.WriteLine("how much damage there is. Note there are certain key stones that");
        Console.WriteLine("produce lots of damage, and also, the faster the boulder is moving");
        Console.WriteLine("horizontally, the more damage it will cause.");
        Console.WriteLine("Can you defeat the wizard in time to save the thousands of trapped souls......");
        return PressEnter();
    }

    static bool PressEnter()
    {
        Console.Write("Press Enter ");
        return Console.ReadLine() is not null;
    }

    static string? Ask(string question)
    {
        Console.Write($"{question} ");
        return Console.ReadLine()?.Trim().ToUpper();
    }

    static double? AskNumber(string question, Func<double, bool> isAllowed)
    {
        while (true)
        {
            string? answer = Ask(question);
            if (answer is null) return null;

            if (double.TryParse(answer, System.Globalization.CultureInfo.InvariantCulture, out double number) && double.IsFinite(number) && isAllowed(number))
                return number;

            Console.WriteLine("You can't do that. Try again.");
        }
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. The `Wall` knows its stones and how they fall, a `Shot` knows the physics of one boulder, and `Wind` knows which way it blows. `WallGame` runs the battle, and the keyboard hides behind `IPlayerInput`. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same battle.

#### Program.cs

```csharp
// Pick a seed to replay the same battle: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new WallGame(new Wall(random), new ConsoleInput(), random);
game.Run();
```

#### WallGame.cs

```csharp
// The game loop: three wall positions, as many shots as the wizard allows.
public class WallGame(Wall wall, IPlayerInput input, Random random)
{
    private const int Positions = 3; // The wizard moves the wall twice before you turn to stone

    public void Run()
    {
        Console.WriteLine("Wizard's Wall");
        Console.WriteLine();

        string? help = input.AskText("Do you want any help?");
        if (help is null) return; // No more input: give up quietly
        if (help.StartsWith("Y") && !Instructions.Show(input)) return;

        Console.WriteLine("Difficulty?");
        double? difficulty = input.AskNumber("(5=easy, 1=difficult)", q => q >= 1 && q <= 5);
        if (difficulty is null) return;

        for (int position = 1; position <= Positions; position++)
        {
            int distance = random.Next(21, 101);

            while (true)
            {
                Console.WriteLine();
                Console.Write(wall.Draw());
                if (wall.HasHole)
                {
                    Console.WriteLine("You managed to break a hole in the wizard's wall -");
                    Console.WriteLine("you have beaten his magic powers, and freed his victims.");
                    return;
                }

                Console.WriteLine($"You are {distance} yards away");
                var wind = Wind.Blow(random);
                Console.WriteLine(wind.Describe());

                Shot? shot = AskForShot();
                if (shot is null) return;

                double height = shot.HeightAt(distance - wind.Strength, difficulty.Value);
                if (height > 0 && height < 9) wall.Hit((int)height, shot.HorizontalSpeed);
                if (height < 1) Console.WriteLine("Shot was too near");
                if (height > 8) Console.WriteLine("Shot was too far");

                // Most of the time you get another shot from the same place
                if (random.NextDouble() > 0.2) continue;

                Console.WriteLine("The wall has moved...");
                break;
            }
        }

        Console.WriteLine("You have been turned into stone");
    }

    private Shot? AskForShot()
    {
        double? elevation = input.AskNumber("Give elevation (1-90)", a => a >= 1 && a <= 90);
        if (elevation is null) return null;

        double? speed = input.AskNumber("Give speed", v => v >= 1);
        if (speed is null) return null;

        return new Shot(elevation.Value, speed.Value);
    }
}
```

#### Wall.cs

```csharp
// The wizard's wall, eight stones high. Each row starts four stones thick.
public class Wall
{
    private const int Size = 8;

    private readonly bool[,] stones = new bool[Size + 1, Size + 1]; // stones[x, row], counted from 1 like the book
    private readonly int[] edge = new int[Size + 1];                 // First empty square in each row
    private readonly Random random;

    public bool HasHole { get; private set; }

    public Wall(Random random)
    {
        this.random = random;
        for (int row = 1; row <= Size; row++)
            for (int x = 1; x <= 4; x++)
                stones[x, row] = true;
    }

    public void Hit(int row, double horizontalSpeed)
    {
        FindEdges();
        RemoveLastStone(row);
        if (horizontalSpeed > 50) RemoveStone(edge[row] - 2, row);

        // The wizard repairs the bottom row...
        if (random.NextDouble() > 0.5 && row != 1) stones[edge[1], 1] = true;

        // ...but a hit near the top can shake the row above
        if (random.NextDouble() > 0.5 && row > 5 && row < 8) RemoveLastStone(row + 1);

        // The bottom row is the key stone: hitting it shakes the whole wall
        if (row == 1)
            for (int above = 2; above <= Size; above++)
                if (random.NextDouble() < 0.5) RemoveLastStone(above);

        FindEdges();
    }

    public string Draw()
    {
        var picture = new System.Text.StringBuilder();
        for (int row = Size; row >= 1; row--)
        {
            for (int x = 1; x <= Size; x++)
                picture.Append(stones[x, row] ? '=' : ' ');
            picture.AppendLine();
        }
        return picture.ToString();
    }

    private void RemoveLastStone(int row) => RemoveStone(edge[row] - 1, row);

    private void RemoveStone(int x, int row)
    {
        if (x >= 1) stones[x, row] = false; // The book would crash on x = 0
    }

    private void FindEdges()
    {
        for (int row = 1; row <= Size; row++)
        {
            int x = 1;
            while (stones[x, row] && x != Size) x++;
            edge[row] = x;
            if (x == 1) HasHole = true;
        }
    }
}
```

#### Shot.cs

```csharp
// One boulder from the catapult: the angle you aim at and how hard you throw.
public record Shot(double Elevation, double Speed)
{
    private double Angle => Elevation / 180 * Math.PI;

    public double HorizontalSpeed => Speed * Math.Cos(Angle);

    // Where the boulder lands on the wall, in stones from the ground
    public double HeightAt(double range, double difficulty)
    {
        double height = Math.Tan(Angle) * range
            - 5 * range * range / Math.Pow(HorizontalSpeed, 2);
        return Math.Floor(height / difficulty);
    }
}
```

#### Wind.cs

```csharp
// The wind pushes the boulder: a positive strength makes the wall seem closer.
public readonly record struct Wind(int Strength)
{
    public static Wind Blow(Random random) => new(random.Next(-20, 21));

    public string Describe() => Strength switch
    {
        0 => "No wind",
        < 0 => "Wind to right",
        _ => "Wind to left",
    };
}
```

#### Instructions.cs

```csharp
// The help text from the book, two screens long.
public static class Instructions
{
    // Returns false if the input ran out while reading
    public static bool Show(IPlayerInput input)
    {
        Console.WriteLine("You are attacking the last stronghold of the notorious wizard, who");
        Console.WriteLine("is hidden behind an endless stone wall, each stone being one of his");
        Console.WriteLine("former victims. Only you can attack, and free them from his magic.");
        Console.WriteLine("You must destroy the wall using catapults, but beware, the wizard has");
        Console.WriteLine("the power to move the wall back and forth, and occasionally, to");
        Console.WriteLine("deflect your shots back at you.");
        if (!input.WaitForEnter()) return false;

        Console.WriteLine("After each shot, you are shown a cross-section of the wall, showing");
        Console.WriteLine("how much damage there is. Note there are certain key stones that");
        Console.WriteLine("produce lots of damage, and also, the faster the boulder is moving");
        Console.WriteLine("horizontally, the more damage it will cause.");
        Console.WriteLine("Can you defeat the wizard in time to save the thousands of trapped souls......");
        return input.WaitForEnter();
    }
}
```

#### IPlayerInput.cs

```csharp
// The game only asks questions. Where the answers come from
// (keyboard, test, a catapult-crazy robot) is somebody else's problem.
// Every method returns null (or false) when there is no more input.
public interface IPlayerInput
{
    string? AskText(string question);
    double? AskNumber(string question, Func<double, bool> isAllowed);
    bool WaitForEnter();
}
```

#### ConsoleInput.cs

```csharp
using System.Globalization;

public class ConsoleInput : IPlayerInput
{
    public string? AskText(string question)
    {
        Console.Write($"{question} ");
        return Console.ReadLine()?.Trim().ToUpper();
    }

    public double? AskNumber(string question, Func<double, bool> isAllowed)
    {
        while (true)
        {
            string? answer = AskText(question);
            if (answer is null) return null;

            if (double.TryParse(answer, CultureInfo.InvariantCulture, out double number)
                && double.IsFinite(number) && isAllowed(number))
                return number;

            Console.WriteLine("You can't do that. Try again.");
        }
    }

    public bool WaitForEnter() => AskText("Press Enter") is not null;
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import math
import random

SIZE = 8
POSITIONS = 3  # The wizard moves the wall twice before you turn to stone

wall = [[False] * (SIZE + 1) for _ in range(SIZE + 1)]  # wall[x][y], counted from 1 like the book
edge = [0] * (SIZE + 1)                                 # First empty square in each row
hole_in_wall = False


def ask(question):
    try:
        return input(question + " ").strip().upper()
    except EOFError:
        return None


def ask_number(question, is_allowed):
    while True:
        answer = ask(question)
        if answer is None:
            return None
        try:
            number = float(answer)
            if math.isfinite(number) and is_allowed(number):
                return number
        except ValueError:
            pass
        print("You can't do that. Try again.")


def press_enter():
    return ask("Press Enter") is not None


def show_help():
    print("You are attacking the last stronghold of the notorious wizard, who")
    print("is hidden behind an endless stone wall, each stone being one of his")
    print("former victims. Only you can attack, and free them from his magic.")
    print("You must destroy the wall using catapults, but beware, the wizard has")
    print("the power to move the wall back and forth, and occasionally, to")
    print("deflect your shots back at you.")
    if not press_enter():
        return False

    print("After each shot, you are shown a cross-section of the wall, showing")
    print("how much damage there is. Note there are certain key stones that")
    print("produce lots of damage, and also, the faster the boulder is moving")
    print("horizontally, the more damage it will cause.")
    print("Can you defeat the wizard in time to save the thousands of trapped souls......")
    return press_enter()


def find_edges():
    global hole_in_wall
    for y in range(1, SIZE + 1):
        x = 1
        while wall[x][y] and x != SIZE:
            x += 1
        edge[y] = x
        if x == 1:
            hole_in_wall = True


def remove_stone(x, row):
    if x >= 1:  # The book would crash on x = 0
        wall[x][row] = False


def remove_last_stone(row):
    remove_stone(edge[row] - 1, row)


def hit_wall(row, horizontal_speed):
    find_edges()
    remove_last_stone(row)
    if horizontal_speed > 50:
        remove_stone(edge[row] - 2, row)

    # The wizard repairs the bottom row...
    if random.random() > 0.5 and row != 1:
        wall[edge[1]][1] = True

    # ...but a hit near the top can shake the row above
    if random.random() > 0.5 and 5 < row < 8:
        remove_last_stone(row + 1)

    # The bottom row is the key stone: hitting it shakes the whole wall
    if row == 1:
        for y in range(2, SIZE + 1):
            if random.random() < 0.5:
                remove_last_stone(y)

    find_edges()


def draw_wall():
    print()
    for y in range(SIZE, 0, -1):
        print("".join("=" if wall[x][y] else " " for x in range(1, SIZE + 1)))


def main():
    print("Wizard's Wall")
    print()

    help_answer = ask("Do you want any help?")
    if help_answer is None:
        return  # No more input: give up quietly
    if help_answer.startswith("Y") and not show_help():
        return

    print("Difficulty?")
    difficulty = ask_number("(5=easy, 1=difficult)", lambda q: 1 <= q <= 5)
    if difficulty is None:
        return

    # The wall starts four stones thick and eight stones high
    for y in range(1, SIZE + 1):
        for x in range(1, 5):
            wall[x][y] = True

    for _ in range(POSITIONS):
        distance = random.randint(21, 100)

        while True:
            draw_wall()
            if hole_in_wall:
                print("You managed to break a hole in the wizard's wall -")
                print("you have beaten his magic powers, and freed his victims.")
                return

            print(f"You are {distance} yards away")
            wind = random.randint(-20, 20)
            if wind == 0: print("No wind")
            if wind < 0: print("Wind to right")
            if wind > 0: print("Wind to left")

            elevation = ask_number("Give elevation (1-90)", lambda a: 1 <= a <= 90)
            if elevation is None:
                return
            speed = ask_number("Give speed", lambda v: v >= 1)
            if speed is None:
                return

            # Where the boulder lands on the wall, in stones from the ground
            angle = elevation / 180 * math.pi
            rng = distance - wind
            height = math.tan(angle) * rng - 5 * rng * rng / (speed * math.cos(angle)) ** 2
            height = math.floor(height / difficulty)

            if 0 < height < 9: hit_wall(height, speed * math.cos(angle))
            if height < 1: print("Shot was too near")
            if height > 8: print("Shot was too far")

            # Most of the time you get another shot from the same place
            if random.random() > 0.2:
                continue

            print("The wall has moved...")
            break

    print("You have been turned into stone")


main()
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;
import java.util.function.DoublePredicate;

public class WizardsWall {
    static final int SIZE = 8;
    static final int POSITIONS = 3; // The wizard moves the wall twice before you turn to stone

    static final Random random = new Random();
    static final Scanner scanner = new Scanner(System.in);
    static final boolean[][] wall = new boolean[SIZE + 1][SIZE + 1]; // wall[x][y], counted from 1 like the book
    static final int[] edge = new int[SIZE + 1];                     // First empty square in each row
    static boolean holeInWall = false;

    public static void main(String[] args) {
        System.out.println("Wizard's Wall");
        System.out.println();

        String help = ask("Do you want any help?");
        if (help == null) return; // No more input: give up quietly
        if (help.startsWith("Y") && !showHelp()) return;

        System.out.println("Difficulty?");
        Double difficulty = askNumber("(5=easy, 1=difficult)", q -> q >= 1 && q <= 5);
        if (difficulty == null) return;

        // The wall starts four stones thick and eight stones high
        for (int y = 1; y <= SIZE; y++)
            for (int x = 1; x <= 4; x++)
                wall[x][y] = true;

        for (int position = 1; position <= POSITIONS; position++) {
            int distance = random.nextInt(21, 101);

            while (true) {
                drawWall();
                if (holeInWall) {
                    System.out.println("You managed to break a hole in the wizard's wall -");
                    System.out.println("you have beaten his magic powers, and freed his victims.");
                    return;
                }

                System.out.println("You are " + distance + " yards away");
                int wind = random.nextInt(-20, 21);
                if (wind == 0) System.out.println("No wind");
                if (wind < 0) System.out.println("Wind to right");
                if (wind > 0) System.out.println("Wind to left");

                Double elevation = askNumber("Give elevation (1-90)", a -> a >= 1 && a <= 90);
                if (elevation == null) return;
                Double speed = askNumber("Give speed", v -> v >= 1);
                if (speed == null) return;

                // Where the boulder lands on the wall, in stones from the ground
                double angle = elevation / 180 * Math.PI;
                double range = distance - wind;
                double height = Math.tan(angle) * range
                        - 5 * range * range / Math.pow(speed * Math.cos(angle), 2);
                height = Math.floor(height / difficulty);

                if (height > 0 && height < 9) hitWall((int) height, speed * Math.cos(angle));
                if (height < 1) System.out.println("Shot was too near");
                if (height > 8) System.out.println("Shot was too far");

                // Most of the time you get another shot from the same place
                if (random.nextDouble() > 0.2) continue;

                System.out.println("The wall has moved...");
                break;
            }
        }

        System.out.println("You have been turned into stone");
    }

    static void hitWall(int row, double horizontalSpeed) {
        findEdges();
        removeLastStone(row);
        if (horizontalSpeed > 50) removeStone(edge[row] - 2, row);

        // The wizard repairs the bottom row...
        if (random.nextDouble() > 0.5 && row != 1) wall[edge[1]][1] = true;

        // ...but a hit near the top can shake the row above
        if (random.nextDouble() > 0.5 && row > 5 && row < 8) removeLastStone(row + 1);

        // The bottom row is the key stone: hitting it shakes the whole wall
        if (row == 1)
            for (int y = 2; y <= SIZE; y++)
                if (random.nextDouble() < 0.5) removeLastStone(y);

        findEdges();
    }

    static void removeLastStone(int row) {
        removeStone(edge[row] - 1, row);
    }

    static void removeStone(int x, int row) {
        if (x >= 1) wall[x][row] = false; // The book would crash on x = 0
    }

    static void findEdges() {
        for (int y = 1; y <= SIZE; y++) {
            int x = 1;
            while (wall[x][y] && x != SIZE) x++;
            edge[y] = x;
            if (x == 1) holeInWall = true;
        }
    }

    static void drawWall() {
        System.out.println();
        for (int y = SIZE; y >= 1; y--) {
            StringBuilder row = new StringBuilder();
            for (int x = 1; x <= SIZE; x++)
                row.append(wall[x][y] ? '=' : ' ');
            System.out.println(row);
        }
    }

    static boolean showHelp() {
        System.out.println("You are attacking the last stronghold of the notorious wizard, who");
        System.out.println("is hidden behind an endless stone wall, each stone being one of his");
        System.out.println("former victims. Only you can attack, and free them from his magic.");
        System.out.println("You must destroy the wall using catapults, but beware, the wizard has");
        System.out.println("the power to move the wall back and forth, and occasionally, to");
        System.out.println("deflect your shots back at you.");
        if (!pressEnter()) return false;

        System.out.println("After each shot, you are shown a cross-section of the wall, showing");
        System.out.println("how much damage there is. Note there are certain key stones that");
        System.out.println("produce lots of damage, and also, the faster the boulder is moving");
        System.out.println("horizontally, the more damage it will cause.");
        System.out.println("Can you defeat the wizard in time to save the thousands of trapped souls......");
        return pressEnter();
    }

    static boolean pressEnter() {
        return ask("Press Enter") != null;
    }

    static String ask(String question) {
        System.out.print(question + " ");
        if (!scanner.hasNextLine()) return null;
        return scanner.nextLine().trim().toUpperCase();
    }

    static Double askNumber(String question, DoublePredicate isAllowed) {
        while (true) {
            String answer = ask(question);
            if (answer == null) return null;

            try {
                double number = Double.parseDouble(answer);
                if (Double.isFinite(number) && isAllowed.test(number)) return number;
            } catch (NumberFormatException ignored) {
                // Not a number: fall through and ask again
            }

            System.out.println("You can't do that. Try again.");
        }
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same battle.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same battle: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        WallGame game = new WallGame(new Wall(random), new ConsoleInput(), random);
        game.run();
    }
}
```

#### WallGame.java

```java
import java.util.Random;

// The game loop: three wall positions, as many shots as the wizard allows.
public class WallGame {
    private static final int POSITIONS = 3; // The wizard moves the wall twice before you turn to stone

    private final Wall wall;
    private final PlayerInput input;
    private final Random random;

    public WallGame(Wall wall, PlayerInput input, Random random) {
        this.wall = wall;
        this.input = input;
        this.random = random;
    }

    public void run() {
        System.out.println("Wizard's Wall");
        System.out.println();

        String help = input.askText("Do you want any help?");
        if (help == null) return; // No more input: give up quietly
        if (help.startsWith("Y") && !Instructions.show(input)) return;

        System.out.println("Difficulty?");
        Double difficulty = input.askNumber("(5=easy, 1=difficult)", q -> q >= 1 && q <= 5);
        if (difficulty == null) return;

        for (int position = 1; position <= POSITIONS; position++) {
            int distance = random.nextInt(21, 101);

            while (true) {
                System.out.println();
                System.out.print(wall.draw());
                if (wall.hasHole()) {
                    System.out.println("You managed to break a hole in the wizard's wall -");
                    System.out.println("you have beaten his magic powers, and freed his victims.");
                    return;
                }

                System.out.println("You are " + distance + " yards away");
                Wind wind = Wind.blow(random);
                System.out.println(wind.describe());

                Shot shot = askForShot();
                if (shot == null) return;

                double height = shot.heightAt(distance - wind.strength(), difficulty);
                if (height > 0 && height < 9) wall.hit((int) height, shot.horizontalSpeed());
                if (height < 1) System.out.println("Shot was too near");
                if (height > 8) System.out.println("Shot was too far");

                // Most of the time you get another shot from the same place
                if (random.nextDouble() > 0.2) continue;

                System.out.println("The wall has moved...");
                break;
            }
        }

        System.out.println("You have been turned into stone");
    }

    private Shot askForShot() {
        Double elevation = input.askNumber("Give elevation (1-90)", a -> a >= 1 && a <= 90);
        if (elevation == null) return null;

        Double speed = input.askNumber("Give speed", v -> v >= 1);
        if (speed == null) return null;

        return new Shot(elevation, speed);
    }
}
```

#### Wall.java

```java
import java.util.Random;

// The wizard's wall, eight stones high. Each row starts four stones thick.
public class Wall {
    private static final int SIZE = 8;

    private final boolean[][] stones = new boolean[SIZE + 1][SIZE + 1]; // stones[x][row], counted from 1 like the book
    private final int[] edge = new int[SIZE + 1];                       // First empty square in each row
    private final Random random;
    private boolean hasHole = false;

    public Wall(Random random) {
        this.random = random;
        for (int row = 1; row <= SIZE; row++)
            for (int x = 1; x <= 4; x++)
                stones[x][row] = true;
    }

    public boolean hasHole() {
        return hasHole;
    }

    public void hit(int row, double horizontalSpeed) {
        findEdges();
        removeLastStone(row);
        if (horizontalSpeed > 50) removeStone(edge[row] - 2, row);

        // The wizard repairs the bottom row...
        if (random.nextDouble() > 0.5 && row != 1) stones[edge[1]][1] = true;

        // ...but a hit near the top can shake the row above
        if (random.nextDouble() > 0.5 && row > 5 && row < 8) removeLastStone(row + 1);

        // The bottom row is the key stone: hitting it shakes the whole wall
        if (row == 1)
            for (int above = 2; above <= SIZE; above++)
                if (random.nextDouble() < 0.5) removeLastStone(above);

        findEdges();
    }

    public String draw() {
        StringBuilder picture = new StringBuilder();
        for (int row = SIZE; row >= 1; row--) {
            for (int x = 1; x <= SIZE; x++)
                picture.append(stones[x][row] ? '=' : ' ');
            picture.append(System.lineSeparator());
        }
        return picture.toString();
    }

    private void removeLastStone(int row) {
        removeStone(edge[row] - 1, row);
    }

    private void removeStone(int x, int row) {
        if (x >= 1) stones[x][row] = false; // The book would crash on x = 0
    }

    private void findEdges() {
        for (int row = 1; row <= SIZE; row++) {
            int x = 1;
            while (stones[x][row] && x != SIZE) x++;
            edge[row] = x;
            if (x == 1) hasHole = true;
        }
    }
}
```

#### Shot.java

```java
// One boulder from the catapult: the angle you aim at and how hard you throw.
public record Shot(double elevation, double speed) {

    private double angle() {
        return elevation / 180 * Math.PI;
    }

    public double horizontalSpeed() {
        return speed * Math.cos(angle());
    }

    // Where the boulder lands on the wall, in stones from the ground
    public double heightAt(double range, double difficulty) {
        double height = Math.tan(angle()) * range
                - 5 * range * range / Math.pow(horizontalSpeed(), 2);
        return Math.floor(height / difficulty);
    }
}
```

#### Wind.java

```java
import java.util.Random;

// The wind pushes the boulder: a positive strength makes the wall seem closer.
public record Wind(int strength) {

    public static Wind blow(Random random) {
        return new Wind(random.nextInt(-20, 21));
    }

    public String describe() {
        if (strength == 0) return "No wind";
        return strength < 0 ? "Wind to right" : "Wind to left";
    }
}
```

#### Instructions.java

```java
// The help text from the book, two screens long.
public final class Instructions {
    private Instructions() {
    }

    // Returns false if the input ran out while reading
    public static boolean show(PlayerInput input) {
        System.out.println("You are attacking the last stronghold of the notorious wizard, who");
        System.out.println("is hidden behind an endless stone wall, each stone being one of his");
        System.out.println("former victims. Only you can attack, and free them from his magic.");
        System.out.println("You must destroy the wall using catapults, but beware, the wizard has");
        System.out.println("the power to move the wall back and forth, and occasionally, to");
        System.out.println("deflect your shots back at you.");
        if (!input.waitForEnter()) return false;

        System.out.println("After each shot, you are shown a cross-section of the wall, showing");
        System.out.println("how much damage there is. Note there are certain key stones that");
        System.out.println("produce lots of damage, and also, the faster the boulder is moving");
        System.out.println("horizontally, the more damage it will cause.");
        System.out.println("Can you defeat the wizard in time to save the thousands of trapped souls......");
        return input.waitForEnter();
    }
}
```

#### PlayerInput.java

```java
import java.util.function.DoublePredicate;

// The game only asks questions. Where the answers come from
// (keyboard, test, a catapult-crazy robot) is somebody else's problem.
// Every method returns null (or false) when there is no more input.
public interface PlayerInput {
    String askText(String question);
    Double askNumber(String question, DoublePredicate isAllowed);
    boolean waitForEnter();
}
```

#### ConsoleInput.java

```java
import java.util.Scanner;
import java.util.function.DoublePredicate;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public String askText(String question) {
        System.out.print(question + " ");
        if (!scanner.hasNextLine()) return null;
        return scanner.nextLine().trim().toUpperCase();
    }

    @Override
    public Double askNumber(String question, DoublePredicate isAllowed) {
        while (true) {
            String answer = askText(question);
            if (answer == null) return null;

            try {
                double number = Double.parseDouble(answer);
                if (Double.isFinite(number) && isAllowed.test(number)) return number;
            } catch (NumberFormatException ignored) {
                // Not a number: fall through and ask again
            }

            System.out.println("You can't do that. Try again.");
        }
    }

    @Override
    public boolean waitForEnter() {
        return askText("Press Enter") != null;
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
#include <cctype>
#include <cmath>
#include <random>
#include <optional>
#include <functional>

using namespace std;

const int SIZE = 8;
const int POSITIONS = 3; // The wizard moves the wall twice before you turn to stone

mt19937 rng(random_device{}());
bool wall[SIZE + 1][SIZE + 1] = {}; // wall[x][y], counted from 1 like the book
int edge[SIZE + 1] = {};            // First empty square in each row
bool holeInWall = false;

double chance() { return uniform_real_distribution<double>(0.0, 1.0)(rng); }

optional<string> ask(const string& question) {
    cout << question << " ";
    string answer;
    if (!getline(cin, answer)) return nullopt;

    size_t start = answer.find_first_not_of(" \t\r");
    size_t end = answer.find_last_not_of(" \t\r");
    answer = start == string::npos ? "" : answer.substr(start, end - start + 1);
    for (char& c : answer) c = toupper(static_cast<unsigned char>(c));
    return answer;
}

optional<double> askNumber(const string& question, function<bool(double)> isAllowed) {
    while (true) {
        optional<string> answer = ask(question);
        if (!answer) return nullopt;

        try {
            size_t used = 0;
            double number = stod(*answer, &used);
            if (used == answer->size() && isfinite(number) && isAllowed(number)) return number;
        } catch (const exception&) {
            // Not a number: fall through and ask again
        }

        cout << "You can't do that. Try again." << endl;
    }
}

bool pressEnter() { return ask("Press Enter").has_value(); }

bool showHelp() {
    cout << "You are attacking the last stronghold of the notorious wizard, who" << endl;
    cout << "is hidden behind an endless stone wall, each stone being one of his" << endl;
    cout << "former victims. Only you can attack, and free them from his magic." << endl;
    cout << "You must destroy the wall using catapults, but beware, the wizard has" << endl;
    cout << "the power to move the wall back and forth, and occasionally, to" << endl;
    cout << "deflect your shots back at you." << endl;
    if (!pressEnter()) return false;

    cout << "After each shot, you are shown a cross-section of the wall, showing" << endl;
    cout << "how much damage there is. Note there are certain key stones that" << endl;
    cout << "produce lots of damage, and also, the faster the boulder is moving" << endl;
    cout << "horizontally, the more damage it will cause." << endl;
    cout << "Can you defeat the wizard in time to save the thousands of trapped souls......" << endl;
    return pressEnter();
}

void findEdges() {
    for (int y = 1; y <= SIZE; y++) {
        int x = 1;
        while (wall[x][y] && x != SIZE) x++;
        edge[y] = x;
        if (x == 1) holeInWall = true;
    }
}

void removeStone(int x, int row) {
    if (x >= 1) wall[x][row] = false; // The book would crash on x = 0
}

void removeLastStone(int row) { removeStone(edge[row] - 1, row); }

void hitWall(int row, double horizontalSpeed) {
    findEdges();
    removeLastStone(row);
    if (horizontalSpeed > 50) removeStone(edge[row] - 2, row);

    // The wizard repairs the bottom row...
    if (chance() > 0.5 && row != 1) wall[edge[1]][1] = true;

    // ...but a hit near the top can shake the row above
    if (chance() > 0.5 && row > 5 && row < 8) removeLastStone(row + 1);

    // The bottom row is the key stone: hitting it shakes the whole wall
    if (row == 1)
        for (int y = 2; y <= SIZE; y++)
            if (chance() < 0.5) removeLastStone(y);

    findEdges();
}

void drawWall() {
    cout << endl;
    for (int y = SIZE; y >= 1; y--) {
        for (int x = 1; x <= SIZE; x++)
            cout << (wall[x][y] ? '=' : ' ');
        cout << endl;
    }
}

int main() {
    cout << "Wizard's Wall" << endl << endl;

    optional<string> help = ask("Do you want any help?");
    if (!help) return 0; // No more input: give up quietly
    if (help->rfind("Y", 0) == 0 && !showHelp()) return 0;

    cout << "Difficulty?" << endl;
    optional<double> difficulty = askNumber("(5=easy, 1=difficult)", [](double q) { return q >= 1 && q <= 5; });
    if (!difficulty) return 0;

    // The wall starts four stones thick and eight stones high
    for (int y = 1; y <= SIZE; y++)
        for (int x = 1; x <= 4; x++)
            wall[x][y] = true;

    for (int position = 1; position <= POSITIONS; position++) {
        int distance = uniform_int_distribution<int>(21, 100)(rng);

        while (true) {
            drawWall();
            if (holeInWall) {
                cout << "You managed to break a hole in the wizard's wall -" << endl;
                cout << "you have beaten his magic powers, and freed his victims." << endl;
                return 0;
            }

            cout << "You are " << distance << " yards away" << endl;
            int wind = uniform_int_distribution<int>(-20, 20)(rng);
            if (wind == 0) cout << "No wind" << endl;
            if (wind < 0) cout << "Wind to right" << endl;
            if (wind > 0) cout << "Wind to left" << endl;

            optional<double> elevation = askNumber("Give elevation (1-90)", [](double a) { return a >= 1 && a <= 90; });
            if (!elevation) return 0;
            optional<double> speed = askNumber("Give speed", [](double v) { return v >= 1; });
            if (!speed) return 0;

            // Where the boulder lands on the wall, in stones from the ground
            double angle = *elevation / 180 * M_PI;
            double range = distance - wind;
            double height = tan(angle) * range - 5 * range * range / pow(*speed * cos(angle), 2);
            height = floor(height / *difficulty);

            if (height > 0 && height < 9) hitWall(static_cast<int>(height), *speed * cos(angle));
            if (height < 1) cout << "Shot was too near" << endl;
            if (height > 8) cout << "Shot was too far" << endl;

            // Most of the time you get another shot from the same place
            if (chance() > 0.2) continue;

            cout << "The wall has moved..." << endl;
            break;
        }
    }

    cout << "You have been turned into stone" << endl;
    return 0;
}
```

</details>

## Explanation

The Wizard's Wall game requires the player to destroy an enchanted wall by firing boulders at specific angles and speeds. Each turn, the wall's state is displayed, and the player inputs their shot's trajectory. If the shot lands between row 1 and 8, stones are knocked out of the wall, and a fast boulder or a hit on the key stones at the bottom does extra damage. Too low or too high, and the shot is wasted. You win as soon as one row has a hole all the way through. One time in five the wizard moves the wall to a new distance, and the third time he does it, you are turned into stone.

## Challenges

1. **Wall Variations**: Add thicker walls or multiple layers to increase difficulty.
2. **Advanced Deflection**: Introduce moving deflection zones that require precise timing to avoid.
3. **Power-ups**: Include items like explosive boulders or shields to improve player strategy.
4. **Time Pressure**: Implement a timer for each turn to raise the stakes.
5. **Custom Modes**: Allow players to design their own wall layouts for more personalized challenges.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Battlegames](./).
