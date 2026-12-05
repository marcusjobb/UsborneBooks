# Flying Witches

**Book**: _[Weird Computer Games](https://drive.google.com/file/d/0Bxv0SsvibDMTb2VxczM3WGNBLUE/view?resourcekey=0-j1yS0V3ZGPVB-DbKtMQw8Q)_   
**Author**: [Usborne Publishing](https://usborne.com/row/books/computer-and-coding-books)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

As chief assistant to Superwitch, your job is to fly across the land on your broomstick collecting fresh ingredients for her putrid potions. You will know exactly what to collect each time because she transmits her revolting recipes directly to your computer screen.

Ingredients such as **T** (Toe of Newt) and **B** (Brain of Bat) flash past beneath you as you fly. Press any key to swoop down and pick one up (you must land right on top of it to do so). Take care, some of them could be the **Broomstick Snatcher** in disguise. If you land on her, you'll lose your stick. (Luckily you start the game with three spares.)

You must collect everything you need before you get to the **Cauldron**, or Superwitch will *not* be pleased with you...

## Pseudocode

```plaintext
SET broomsticks NW = 4, objects made M = 0 and the cauldron number FM = 50
CHOOSE how many of each ingredient the potion needs (2 to 4) and SHOW the recipe
WAIT for RETURN
CHOOSE a random height for the witch and the first object on the ground
REPEAT
    DRAW the witch and SCROLL the ground one step (the object moves right)
    IF the cauldron has appeared THEN PRINT "TOO LATE!" and STOP
    IF everything on the recipe is collected THEN PRINT "WELL DONE!" and STOP
    IF a key was pressed THEN
        REPEAT lower the witch one row and SCROLL UNTIL she is on the ground
        IF the object is on column 17 THEN
            IF it is the Snatcher THEN
                SUBTRACT 1 from NW
            ELSE
                ADD 1 to that ingredient and PRINT the count
                REMOVE the object
            END IF
        END IF
        IF NW = 0 THEN PRINT "OUT OF BROOMSTICKS!" and STOP
        CHOOSE a new random height
        REPEAT raise the witch one row UNTIL she reaches it (SCROLL after each step but the last)
    END IF
END REPEAT
```

## Flowchart

```mermaid
flowchart TD
    A([Start]) --> B["Show the recipe<br/>PRESS RETURN TO PLAY"]
    B --> C["NW = 4, M = 0<br/>Random height, first object"]
    C --> D["Draw the witch<br/>Scroll the ground and the object"]
    D --> E{"Cauldron<br/>appeared?"}
    E -->|Yes| X1["TOO LATE!"]
    E -->|No| F{"Recipe<br/>complete?"}
    F -->|Yes| X2["WELL DONE!"]
    F -->|No| G{"Key<br/>pressed?"}
    G -->|No| D
    G -->|Yes| H["Swoop down<br/>the ground keeps scrolling"]
    H --> I{"Object on<br/>column 17?"}
    I -->|No| M
    I -->|Yes| J{"The<br/>Snatcher?"}
    J -->|Yes| K["NW - 1"]
    J -->|No| L["Count the ingredient<br/>Remove the object"]
    K --> M{"NW = 0?"}
    L --> M
    M -->|Yes| X3["OUT OF BROOMSTICKS!"]
    M -->|No| N["Climb to a new<br/>random height"]
    N --> D
    X1 --> Z([End])
    X2 --> Z
    X3 --> Z
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 GOSUB 700:GOSUB 620
20 LET NW=4:LET M=0:LET FM=50
30 GOSUB 530:LET H=NH
40 GOSUB 550
50 LET EF=0:LET FF=0:LET HH=H
60 FOR I=1 TO 4:LET G(I)=0:NEXT I
70 FOR I=1 TO 4:LET A$=P$(I)+":":LET X=1
80 LET Y=1+I:GOSUB 610:NEXT I
90 GOSUB 490:GOSUB 430
100 IF M=FM THEN GOTO 250
110 IF EF=1 THEN GOTO 230
120 IF INKEY$(0)="" THEN GOTO 90
130 LET HH=H-1:GOSUB 510
140 GOSUB 490:GOSUB 430
150 LET H=HH
160 IF H>0 THEN GOTO 130
170 IF P=17 THEN GOSUB 320
180 IF FF=1 THEN GOTO 240
190 GOSUB 530
200 LET HH=H+1:GOSUB 510:GOSUB 490
210 LET H=HH:IF H=NH THEN GOTO 90
220 GOSUB 430:GOTO 200
230 LET A$="WELL DONE! SUPERWITCH IS PLEASED WITH YOU"
240 LET A$="OUT OF BROOMSTICKS!":GOTO 260
250 LET A$="TOO LATE!"
260 LET X=1:LET Y=15:GOSUB 610
270 STOP
280 LET A$="W":LET X=P:GOSUB 610
290 FOR T=1 TO 1000:NEXT T
300 LET NW=NW-1:IF NW=0 THEN LET FF=1
310 RETURN
320 IF W=1 THEN GOSUB 280:RETURN
330 LET G(R)=G(R)+1
340 LET A$=STR$(G(R)):LET X=17
350 LET Y=1+R:GOSUB 610
360 LET P=19:GOSUB 430
370 LET F=0
380 FOR I=1 TO 4
390 IF G(I)>=N(I) THEN LET F=F+1
400 NEXT I
410 IF F=4 THEN LET EF=1
420 RETURN
430 LET GD=GD+1:IF GD=6 THEN LET GD=1
440 LET A$=G$(GD):LET X=1:LET Y=15:GOSUB 610
450 LET A$=" ":LET X=P:LET Y=14:GOSUB 610
460 LET P=P+1:IF P=20 THEN GOSUB 550
470 LET X=P:LET A$=C$:GOSUB 610
480 RETURN
490 LET A$="-Y-=":LET X=16:LET Y=14-HH
500 GOSUB 610:RETURN
510 LET A$="    ":LET X=16:LET Y=14-H
520 GOSUB 610:RETURN
530 LET NH=INT(RND(1)*5+3)
540 RETURN
550 LET R=INT(RND(1)*4)+1
560 LET W=0:IF RND(1)>0.8 THEN LET W=1
570 LET C$=LEFT$(P$(R),1):LET P=1
580 LET M=M+1
590 IF M=FM THEN LET C$="CAULDRON"
600 RETURN
610 PRINT TAB(X,Y);A$:RETURN
620 CLS:PRINT:PRINT
630 PRINT "THE POTION MUST HAVE":PRINT
640 FOR I=1 TO 4
650 LET N=INT(RND(1)*3)+2:LET N(I)=N
660 PRINT:PRINT;N;" ";P$(I)
670 NEXT I:PRINT:PRINT
680 PRINT "PRESS RETURN TO PLAY"
690 INPUT X$:CLS:RETURN
700 DIM P$(4):DIM N(4):DIM G(4)
710 DIM G$(5)
720 FOR I=1 TO 4:READ P$(I):NEXT I
730 DATA "TOES OF NEWTS","EYES OF LIZARDS","ROOTS OF IVY","BRAINS OF BATS"
740 LET H$=">====>====>====>====>===="
750 FOR I=1 TO 5:LET G$(6-I)=MID$(H$,I,I+20)
760 NEXT I:LET GD=1
770 RETURN
```

</details>

## Modern Implementations

The modern ports keep the book's structure: the same recipe screen, the same scrolling ground, the same 20 percent Snatchers and the same fiftieth-object cauldron. Like the book they run in real time, one lap per tick (150 ms, or give the number of milliseconds as the last argument). Type any letter and press Enter to swoop. Every line you send is one key press, and anything you type during a swoop is forgotten, like with `INKEY$`. The screen is redrawn with ANSI codes in a terminal that understands them.

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Collections.Concurrent;
using System.Globalization;
using System.Linq;
using System.Text;
using System.Threading;

class FlyingWitches
{
    const int Width = 42;
    const int Rows = 15;

    static readonly Random rnd = new Random();
    static readonly char[][] screen = new char[Rows][]; // print_at draws on it, like TAB

    static readonly string[] P = new string[5];  // P$(1..4): the ingredients
    static readonly int[] N = new int[5];        // N(1..4): how many the recipe needs
    static readonly int[] G = new int[5];        // G(1..4): how many we have
    static readonly string[] GS = new string[6]; // G$(1..5): the five stages of the ground
    static int gd = 1;                           // GD: which stage is showing
    static int nw = 4;                           // NW: broomsticks left
    static int m = 0;                            // M: objects created so far
    static int fm = 50;                          // FM: the object number that is the cauldron
    static int h, hh, nh;                        // H, HH, NH: height of the witch, new height, target height
    static int ef, ff;                           // EF: all ingredients, FF: no broomsticks left
    static int r, w;                             // R, W: kind of the current object, 1 if it is the Snatcher
    static string c = "";                        // C$: what the current object looks like
    static int p = 1;                            // P: where the object is
    static int tick = 150;

    static readonly ConcurrentQueue<string?> lines = new ConcurrentQueue<string?>(); // null = end of input
    static bool eof;

    static void Main(string[] args)
    {
        // Try: dotnet run -- 100   (milliseconds per lap, lower is faster)
        if (args.Length > 0 && int.TryParse(args[0], NumberStyles.Integer, CultureInfo.InvariantCulture, out int given) && given > 0)
            tick = given;
        new Thread(ReadKeyboard) { IsBackground = true }.Start();
        for (int y = 0; y < Rows; y++) screen[y] = new string(' ', Width).ToCharArray();

        Setup();
        Recipe();
        NewHeight();
        h = nh;
        NewObject();
        ef = ff = 0;
        hh = h;
        for (int i = 1; i <= 4; i++) PrintAt(1, 1 + i, P[i] + ":");

        while (true)
        {
            DrawWitch();
            Scroll();
            if (m == fm) Finish("TOO LATE!");
            if (ef == 1) Finish("WELL DONE! SUPERWITCH IS PLEASED WITH YOU"); // the book forgets the GOTO 260 here
            if (!KeyPressed())
            {
                if (eof) return;
                continue;
            }

            do // swoop down
            {
                hh = h - 1;
                EraseWitch();
                DrawWitch();
                Scroll();
                h = hh;
            } while (h > 0);
            if (p == 17) PickUp();
            if (ff == 1) Finish("OUT OF BROOMSTICKS!");
            FlushKeys();

            NewHeight();
            while (true) // climb back up
            {
                hh = h + 1;
                EraseWitch();
                DrawWitch();
                h = hh;
                if (h == nh) break;
                Scroll();
            }
        }
    }

    static void ReadKeyboard()
    {
        string? line;
        while ((line = Console.ReadLine()) is not null) lines.Enqueue(line);
        lines.Enqueue(null);
    }

    // Like INKEY$(0) in a loop: true if somebody typed something since last lap
    static bool KeyPressed()
    {
        bool pressed = false;
        while (!eof && lines.TryDequeue(out string? line))
        {
            if (line is null) eof = true;
            else pressed = true;
        }
        return pressed;
    }

    // Keys typed during a swoop are forgotten, as with INKEY$
    static void FlushKeys()
    {
        while (!eof && lines.TryDequeue(out string? line))
            if (line is null) eof = true;
    }

    // Like INPUT: waits for a whole line, false when the input has ended
    static bool InputLine()
    {
        if (eof) return false;
        string? line;
        while (!lines.TryDequeue(out line)) Thread.Sleep(10);
        if (line is null) eof = true;
        return line is not null;
    }

    static void PrintAt(int x, int y, string text) // line 610
    {
        for (int i = 0; i < text.Length; i++)
            if (x - 1 + i >= 0 && x - 1 + i < Width) screen[y - 1][x - 1 + i] = text[i];
    }

    static void Show()
    {
        var sb = new StringBuilder("\x1b[H");
        foreach (char[] row in screen) sb.Append(row).Append('\n');
        sb.Append("Type a letter, press Enter to swoop\n");
        Console.Write(sb.ToString());
    }

    static void Lap()
    {
        Show();
        Thread.Sleep(tick);
    }

    static void NewHeight() // line 530
    {
        nh = (int)(rnd.NextDouble() * 5 + 3);
    }

    static void NewObject() // line 550
    {
        r = (int)(rnd.NextDouble() * 4) + 1;
        w = rnd.NextDouble() > 0.8 ? 1 : 0;
        c = P[r].Substring(0, 1);
        p = 1;
        m++;
        if (m == fm) c = "CAULDRON";
    }

    static void DrawWitch() => PrintAt(16, 14 - hh, "-Y-="); // line 490

    static void EraseWitch() => PrintAt(16, 14 - h, "    "); // line 510

    static void Scroll() // line 430
    {
        gd++;
        if (gd == 6) gd = 1;
        PrintAt(1, 15, GS[gd]);
        PrintAt(p, 14, " ");
        p++;
        if (p == 20) NewObject();
        PrintAt(p, 14, c);
        Lap();
    }

    static void Snatcher() // line 280
    {
        PrintAt(p, 14, "W");
        Show();
        Thread.Sleep(1000);
        nw--;
        if (nw == 0) ff = 1;
    }

    static void PickUp() // line 320
    {
        if (w == 1)
        {
            Snatcher();
            return;
        }
        G[r]++;
        PrintAt(17, 1 + r, G[r].ToString(CultureInfo.InvariantCulture));
        p = 19;
        Scroll();
        int enough = 0;
        for (int i = 1; i <= 4; i++)
            if (G[i] >= N[i]) enough++;
        if (enough == 4) ef = 1;
    }

    static void Setup() // line 700
    {
        P[1] = "TOES OF NEWTS";
        P[2] = "EYES OF LIZARDS";
        P[3] = "ROOTS OF IVY";
        P[4] = "BRAINS OF BATS";
        string ground = ">====>====>====>====>====";
        for (int i = 1; i <= 5; i++)
        {
            int length = Math.Min(i + 20, ground.Length - (i - 1));
            GS[6 - i] = ground.Substring(i - 1, length);
        }
        gd = 1;
    }

    static void Recipe() // line 620
    {
        Console.Write("\x1b[2J\x1b[H");
        Console.WriteLine();
        Console.WriteLine();
        Console.WriteLine("THE POTION MUST HAVE");
        Console.WriteLine();
        for (int i = 1; i <= 4; i++)
        {
            N[i] = (int)(rnd.NextDouble() * 3) + 2;
            Console.WriteLine();
            Console.WriteLine(" " + N[i] + " " + P[i]);
        }
        Console.WriteLine();
        Console.WriteLine();
        Console.WriteLine("PRESS RETURN TO PLAY");
        if (!InputLine()) Environment.Exit(0);
        Console.Write("\x1b[2J");
    }

    static void Finish(string message) // lines 230-270
    {
        PrintAt(1, 15, message);
        Show();
        Environment.Exit(0);
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Recipe` knows what Superwitch wants, `Land` scrolls the ground and hands out the items (`Item`), `Witch` flies, `Broomsticks` counts your spares, and `Screen` is the page everything is drawn on. `Pace` is the tick, and `WitchGame` runs the loop. The keyboard hides behind `IKeyboard`. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42 100` to replay game 42 with a tick of 100 ms.

#### Program.cs

```csharp
using System.Globalization;

// Pick a seed to replay the same game, and a tick in milliseconds (lower is faster):
//   dotnet run -- 42 100
var random = args.Length > 0 && int.TryParse(args[0], out int seed) ? new Random(seed) : new Random();

int tick = 150;
if (args.Length > 1 &&
    int.TryParse(args[1], NumberStyles.Integer, CultureInfo.InvariantCulture, out int given) &&
    given > 0)
    tick = given;

var game = new WitchGame(random, new ConsoleKeyboard(), new Pace(tick));
game.Run();
```

#### WitchGame.cs

```csharp
// The game loop: fly, swoop, pick up, and keep an eye on the cauldron.
public class WitchGame(Random random, IKeyboard keyboard, Pace pace)
{
    private const int CauldronNumber = 50; // FM in the book: the 50th object is the cauldron
    private const int PickUpPosition = 17; // the witch's Y is at column 17

    private readonly Screen screen = new();
    private readonly Recipe recipe = new(random);
    private readonly Land land = new(random, CauldronNumber);
    private readonly Witch witch = new();
    private readonly Broomsticks broomsticks = new();

    public void Run()
    {
        screen.ShowRecipe(recipe);
        if (!keyboard.WaitForReturn()) return; // no more input: leave quietly
        screen.Clear();

        witch.Reset(NewHeight());
        land.NewItem();
        for (int i = 0; i < Ingredients.Names.Length; i++)
            screen.PrintAt(1, 2 + i, Ingredients.Names[i] + ":");

        while (true)
        {
            witch.Draw(screen);
            Scroll();
            if (land.CauldronAppeared) { Finish("TOO LATE!"); return; }
            if (recipe.IsComplete) { Finish("WELL DONE! SUPERWITCH IS PLEASED WITH YOU"); return; }
            if (!keyboard.KeyPressed())
            {
                if (keyboard.Closed) return;
                continue;
            }

            Swoop();
            if (land.Position == PickUpPosition) PickUp();
            if (broomsticks.IsOut) { Finish("OUT OF BROOMSTICKS!"); return; }
            keyboard.Forget();

            Climb(NewHeight());
        }
    }

    // Lines 130-160: down to the ground, while the land keeps scrolling
    private void Swoop()
    {
        do
        {
            witch.MoveTo(witch.Height - 1, screen);
            Scroll();
        } while (witch.Height > 0);
    }

    // Lines 200-220: back up to a new height
    private void Climb(int target)
    {
        while (true)
        {
            witch.MoveTo(witch.Height + 1, screen);
            if (witch.Height == target) return;
            Scroll();
        }
    }

    // Lines 320-420
    private void PickUp()
    {
        if (land.Item.IsSnatcher)
        {
            screen.PrintAt(land.Position, 14, "W");
            screen.Show();
            pace.Mourn();
            broomsticks.Lose();
            return;
        }

        int count = recipe.Collect(land.Item.Ingredient);
        screen.PrintAt(17, 2 + land.Item.Ingredient, count.ToString());
        land.Take();
        Scroll();
    }

    private void Scroll()
    {
        land.Scroll(screen);
        screen.Show();
        pace.Lap();
    }

    private int NewHeight() => (int)(random.NextDouble() * 5 + 3); // line 530

    // Lines 230-270
    private void Finish(string message)
    {
        screen.PrintAt(1, 15, message);
        screen.Show();
    }
}
```

#### Ingredients.cs

```csharp
// P$ in the book. The first letter is what you see flying past.
public static class Ingredients
{
    public static readonly string[] Names =
    [
        "TOES OF NEWTS",
        "EYES OF LIZARDS",
        "ROOTS OF IVY",
        "BRAINS OF BATS",
    ];
}
```

#### Recipe.cs

```csharp
// What Superwitch wants (N in the book) and what you have so far (G).
public class Recipe
{
    private readonly int[] needed = new int[Ingredients.Names.Length];
    private readonly int[] collected = new int[Ingredients.Names.Length];

    public Recipe(Random random)
    {
        for (int i = 0; i < needed.Length; i++) needed[i] = random.Next(3) + 2; // 2 to 4 of each
    }

    public int Needed(int ingredient) => needed[ingredient];

    // Returns how many of that ingredient you have now
    public int Collect(int ingredient) => ++collected[ingredient];

    public bool IsComplete
    {
        get
        {
            for (int i = 0; i < needed.Length; i++)
                if (collected[i] < needed[i]) return false;
            return true;
        }
    }
}
```

#### Item.cs

```csharp
// Something on the ground: an ingredient, the Snatcher in disguise, or the cauldron.
// Look is what you see: one letter, or the whole word CAULDRON.
public record Item(int Ingredient, bool IsSnatcher, string Look);
```

#### Land.cs

```csharp
// The ground scrolling past, and the items on it, one at a time.
// An item starts at column 1 and walks to the right until it is gone.
public class Land(Random random, int cauldronNumber)
{
    private const string Pattern = ">====>====>====>====>====";

    // Five stages of the same pattern, shifted one step each (lines 740-760)
    private readonly string[] stages = Enumerable.Range(1, 5)
        .Select(i => Pattern.Substring(i - 1, Math.Min(i + 20, Pattern.Length - (i - 1))))
        .Reverse()
        .ToArray();

    private int stage;
    private int created;

    public Item Item { get; private set; } = new(0, false, " ");
    public int Position { get; private set; } = 1;

    // The cauldron shows up as object number FM, and then it is too late
    public bool CauldronAppeared => created == cauldronNumber;

    // Lines 550-600
    public void NewItem()
    {
        int ingredient = random.Next(4);
        bool snatcher = random.NextDouble() > 0.8;
        created++;
        string look = created == cauldronNumber ? "CAULDRON" : Ingredients.Names[ingredient][..1];
        Item = new Item(ingredient, snatcher, look);
        Position = 1;
    }

    // Line 360: the item you picked up is gone
    public void Take() => Position = 19;

    // Lines 430-480
    public void Scroll(Screen screen)
    {
        stage = (stage + 1) % stages.Length;
        screen.PrintAt(1, 15, stages[stage]);
        screen.PrintAt(Position, 14, " ");
        Position++;
        if (Position == 20) NewItem();
        screen.PrintAt(Position, 14, Item.Look);
    }
}
```

#### Witch.cs

```csharp
// The witch on her broomstick: "-Y-=" at column 16, Height rows above the ground.
public class Witch
{
    public int Height { get; private set; }

    public void Reset(int height) => Height = height;

    public void Draw(Screen screen) => screen.PrintAt(16, 14 - Height, "-Y-=");

    // Rub out the old picture, then draw the new one
    public void MoveTo(int height, Screen screen)
    {
        screen.PrintAt(16, 14 - Height, "    ");
        Height = height;
        Draw(screen);
    }
}
```

#### Broomsticks.cs

```csharp
// NW in the book: you start with four (three spares), and the Snatcher takes them one by one.
public class Broomsticks
{
    private int left = 4;

    public bool IsOut => left == 0;

    public void Lose() => left--;
}
```

#### Screen.cs

```csharp
using System.Text;

// The screen is a grid of characters. PrintAt draws on it, like TAB in BASIC.
public class Screen
{
    private const int Width = 42;
    private const int Rows = 15;

    private readonly char[][] cells = Enumerable.Range(0, Rows).Select(_ => new string(' ', Width).ToCharArray()).ToArray();

    public void PrintAt(int x, int y, string text)
    {
        for (int i = 0; i < text.Length; i++)
            if (x - 1 + i >= 0 && x - 1 + i < Width) cells[y - 1][x - 1 + i] = text[i];
    }

    public void Clear() => Console.Write("\x1b[2J");

    public void Show()
    {
        var frame = new StringBuilder("\x1b[H");
        foreach (char[] row in cells) frame.Append(row).Append('\n');
        frame.Append("Type a letter, press Enter to swoop\n");
        Console.Write(frame.ToString());
    }

    // Lines 620-680
    public void ShowRecipe(Recipe recipe)
    {
        Console.Write("\x1b[2J\x1b[H");
        Console.WriteLine();
        Console.WriteLine();
        Console.WriteLine("THE POTION MUST HAVE");
        Console.WriteLine();
        for (int i = 0; i < Ingredients.Names.Length; i++)
        {
            Console.WriteLine();
            Console.WriteLine(" " + recipe.Needed(i) + " " + Ingredients.Names[i]);
        }
        Console.WriteLine();
        Console.WriteLine();
        Console.WriteLine("PRESS RETURN TO PLAY");
    }
}
```

#### Pace.cs

```csharp
// How long things take. One lap of the main loop is one tick.
public class Pace(int tickMilliseconds)
{
    public void Lap() => Thread.Sleep(tickMilliseconds);

    // The pause when the Snatcher gets your broomstick (line 290)
    public void Mourn() => Thread.Sleep(1000);
}
```

#### IKeyboard.cs

```csharp
// What the game needs from the player. Where it comes from
// (keyboard, test, a very patient witch) is somebody else's problem.
public interface IKeyboard
{
    // Waits for Return. False when there is no more input.
    bool WaitForReturn();

    // Did somebody press a key since the last time we asked?
    bool KeyPressed();

    // Forget keys that were pressed while the witch was busy
    void Forget();

    // True once there will be no more input.
    bool Closed { get; }
}
```

#### ConsoleKeyboard.cs

```csharp
using System.Collections.Concurrent;

public class ConsoleKeyboard : IKeyboard
{
    private readonly ConcurrentQueue<string?> lines = new(); // null marks the end of the input
    private bool closed;

    public ConsoleKeyboard()
    {
        new Thread(ReadLines) { IsBackground = true }.Start();
    }

    public bool Closed => closed;

    public bool WaitForReturn()
    {
        if (closed) return false;
        string? line;
        while (!lines.TryDequeue(out line)) Thread.Sleep(10);
        if (line is null) closed = true;
        return line is not null;
    }

    // Every line is one key press, so "xxx" is still only one swoop
    public bool KeyPressed()
    {
        bool pressed = false;
        while (!closed && lines.TryDequeue(out string? line))
        {
            if (line is null) closed = true;
            else pressed = true;
        }
        return pressed;
    }

    public void Forget() => KeyPressed();

    // The keyboard is read on its own thread, so the game never has to wait for it
    private void ReadLines()
    {
        string? line;
        while ((line = Console.ReadLine()) is not null) lines.Enqueue(line);
        lines.Enqueue(null);
    }
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import queue
import random
import sys
import threading
import time

WIDTH = 42
ROWS = 15
screen = [[" "] * WIDTH for _ in range(ROWS)]  # the screen; print_at draws on it like TAB

P = [""] * 5            # P$(1..4): the ingredients
N = [0] * 5             # N(1..4): how many the recipe needs
G = [0] * 5             # G(1..4): how many we have
GS = [""] * 6           # G$(1..5): the five stages of the ground
gd = 1                  # GD: which stage is showing
nw = 4                  # NW: broomsticks left
m = 0                   # M: objects created so far
fm = 50                 # FM: the object number that is the cauldron
h = hh = nh = 0         # H, HH, NH: height of the witch, new height, target height
ef = ff = 0             # EF: all ingredients, FF: no broomsticks left
r = w = 0               # R, W: kind of the current object, 1 if it is the Snatcher
c = ""                  # C$: what the current object looks like
p = 1                   # P: where the object is
tick = 0.15

lines = queue.Queue()   # lines from the keyboard, None = end of input
eof = False


def read_keyboard():
    for line in sys.stdin:
        lines.put(line)
    lines.put(None)


def key_pressed():
    """Like INKEY$(0) in a loop: True if somebody typed something since last lap."""
    global eof
    pressed = False
    while not eof:
        try:
            line = lines.get_nowait()
        except queue.Empty:
            break
        if line is None:
            eof = True
        else:
            pressed = True
    return pressed


def flush_keys():
    """Keys typed during a swoop are forgotten, as with INKEY$."""
    global eof
    while not eof:
        try:
            if lines.get_nowait() is None:
                eof = True
        except queue.Empty:
            break


def input_line():
    """Like INPUT: waits for a whole line, None when the input has ended."""
    global eof
    if eof:
        return None
    line = lines.get()
    if line is None:
        eof = True
    return line


def print_at(x, y, text):  # line 610
    for i, ch in enumerate(text):
        if 0 <= x - 1 + i < WIDTH:
            screen[y - 1][x - 1 + i] = ch


def show():
    sys.stdout.write("\x1b[H" + "\n".join("".join(row) for row in screen))
    sys.stdout.write("\nType a letter, press Enter to swoop\n")
    sys.stdout.flush()


def lap():
    show()
    time.sleep(tick)


def new_height():  # line 530
    global nh
    nh = int(random.random() * 5 + 3)


def new_object():  # line 550
    global r, w, c, p, m
    r = int(random.random() * 4) + 1
    w = 1 if random.random() > 0.8 else 0
    c = P[r][0]
    p = 1
    m += 1
    if m == fm:
        c = "CAULDRON"


def draw_witch():  # line 490
    print_at(16, 14 - hh, "-Y-=")


def erase_witch():  # line 510
    print_at(16, 14 - h, "    ")


def scroll():  # line 430
    global gd, p
    gd += 1
    if gd == 6:
        gd = 1
    print_at(1, 15, GS[gd])
    print_at(p, 14, " ")
    p += 1
    if p == 20:
        new_object()
    print_at(p, 14, c)
    lap()


def snatcher():  # line 280
    global nw, ff
    print_at(p, 14, "W")
    show()
    time.sleep(1)
    nw -= 1
    if nw == 0:
        ff = 1


def pick_up():  # line 320
    global p, ef
    if w == 1:
        snatcher()
        return
    G[r] += 1
    print_at(17, 1 + r, str(G[r]))
    p = 19
    scroll()
    enough = sum(1 for i in range(1, 5) if G[i] >= N[i])
    if enough == 4:
        ef = 1


def setup():  # line 700
    global gd
    P[1:5] = ["TOES OF NEWTS", "EYES OF LIZARDS", "ROOTS OF IVY", "BRAINS OF BATS"]
    ground = ">====>====>====>====>===="
    for i in range(1, 6):
        GS[6 - i] = ground[i - 1:i - 1 + i + 20]
    gd = 1


def recipe():  # line 620
    sys.stdout.write("\x1b[2J\x1b[H")
    print()
    print()
    print("THE POTION MUST HAVE")
    print()
    for i in range(1, 5):
        N[i] = int(random.random() * 3) + 2
        print()
        print(f" {N[i]} {P[i]}")
    print()
    print()
    print("PRESS RETURN TO PLAY")
    sys.stdout.flush()
    if input_line() is None:
        sys.exit(0)
    sys.stdout.write("\x1b[2J")


def finish(message):  # lines 230-270
    print_at(1, 15, message)
    show()
    sys.exit(0)


def main():
    global tick, h, hh, ef, ff
    if len(sys.argv) > 1 and sys.argv[1].isdigit() and int(sys.argv[1]) > 0:
        tick = int(sys.argv[1]) / 1000
    threading.Thread(target=read_keyboard, daemon=True).start()

    setup()
    recipe()
    new_height()
    h = nh
    new_object()
    ef = ff = 0
    hh = h
    for i in range(1, 5):
        print_at(1, 1 + i, P[i] + ":")

    while True:
        draw_witch()
        scroll()
        if m == fm:
            finish("TOO LATE!")
        if ef == 1:
            finish("WELL DONE! SUPERWITCH IS PLEASED WITH YOU")  # the book forgets the GOTO 260 here
        if not key_pressed():
            if eof:
                return
            continue

        while True:  # swoop down
            hh = h - 1
            erase_witch()
            draw_witch()
            scroll()
            h = hh
            if h <= 0:
                break
        if p == 17:
            pick_up()
        if ff == 1:
            finish("OUT OF BROOMSTICKS!")
        flush_keys()

        new_height()
        while True:  # climb back up
            hh = h + 1
            erase_witch()
            draw_witch()
            h = hh
            if h == nh:
                break
            scroll()


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.Random;
import java.util.concurrent.LinkedBlockingQueue;

public class FlyingWitches {
    static final int WIDTH = 42;
    static final int ROWS = 15;
    static final String END = new String("end of input"); // marks the end of the keyboard

    static final Random rnd = new Random();
    static final char[][] screen = new char[ROWS][]; // printAt draws on it, like TAB

    static final String[] P = new String[5];   // P$(1..4): the ingredients
    static final int[] N = new int[5];         // N(1..4): how many the recipe needs
    static final int[] G = new int[5];         // G(1..4): how many we have
    static final String[] GS = new String[6];  // G$(1..5): the five stages of the ground
    static int gd = 1;                         // GD: which stage is showing
    static int nw = 4;                         // NW: broomsticks left
    static int m = 0;                          // M: objects created so far
    static int fm = 50;                        // FM: the object number that is the cauldron
    static int h, hh, nh;                      // H, HH, NH: height of the witch, new height, target height
    static int ef, ff;                         // EF: all ingredients, FF: no broomsticks left
    static int r, w;                           // R, W: kind of the current object, 1 if it is the Snatcher
    static String c = "";                      // C$: what the current object looks like
    static int p = 1;                          // P: where the object is
    static int tick = 150;

    static final LinkedBlockingQueue<String> lines = new LinkedBlockingQueue<>();
    static boolean eof;

    public static void main(String[] args) throws InterruptedException {
        // Try: java FlyingWitches 100   (milliseconds per lap, lower is faster)
        if (args.length > 0) {
            try {
                int given = Integer.parseInt(args[0]);
                if (given > 0) tick = given;
            } catch (NumberFormatException ignored) {
                // Keep the default speed
            }
        }
        Thread reader = new Thread(FlyingWitches::readKeyboard);
        reader.setDaemon(true);
        reader.start();
        for (int y = 0; y < ROWS; y++) screen[y] = " ".repeat(WIDTH).toCharArray();

        setup();
        recipe();
        newHeight();
        h = nh;
        newObject();
        ef = ff = 0;
        hh = h;
        for (int i = 1; i <= 4; i++) printAt(1, 1 + i, P[i] + ":");

        while (true) {
            drawWitch();
            scroll();
            if (m == fm) finish("TOO LATE!");
            if (ef == 1) finish("WELL DONE! SUPERWITCH IS PLEASED WITH YOU"); // the book forgets the GOTO 260 here
            if (!keyPressed()) {
                if (eof) return;
                continue;
            }

            do { // swoop down
                hh = h - 1;
                eraseWitch();
                drawWitch();
                scroll();
                h = hh;
            } while (h > 0);
            if (p == 17) pickUp();
            if (ff == 1) finish("OUT OF BROOMSTICKS!");
            flushKeys();

            newHeight();
            while (true) { // climb back up
                hh = h + 1;
                eraseWitch();
                drawWitch();
                h = hh;
                if (h == nh) break;
                scroll();
            }
        }
    }

    static void readKeyboard() {
        try (BufferedReader in = new BufferedReader(new InputStreamReader(System.in))) {
            String line;
            while ((line = in.readLine()) != null) lines.add(line);
        } catch (IOException ignored) {
            // Treat a broken keyboard like the end of the input
        }
        lines.add(END);
    }

    // Like INKEY$(0) in a loop: true if somebody typed something since last lap
    static boolean keyPressed() {
        boolean pressed = false;
        String line;
        while (!eof && (line = lines.poll()) != null) {
            if (line == END) eof = true;
            else pressed = true;
        }
        return pressed;
    }

    // Keys typed during a swoop are forgotten, as with INKEY$
    static void flushKeys() {
        String line;
        while (!eof && (line = lines.poll()) != null) {
            if (line == END) eof = true;
        }
    }

    // Like INPUT: waits for a whole line, false when the input has ended
    static boolean inputLine() throws InterruptedException {
        if (eof) return false;
        String line = lines.take();
        if (line == END) eof = true;
        return line != END;
    }

    static void printAt(int x, int y, String text) { // line 610
        for (int i = 0; i < text.length(); i++) {
            if (x - 1 + i >= 0 && x - 1 + i < WIDTH) screen[y - 1][x - 1 + i] = text.charAt(i);
        }
    }

    static void show() {
        StringBuilder sb = new StringBuilder("\u001b[H");
        for (char[] row : screen) sb.append(row).append('\n');
        sb.append("Type a letter, press Enter to swoop\n");
        System.out.print(sb);
        System.out.flush();
    }

    static void lap() throws InterruptedException {
        show();
        Thread.sleep(tick);
    }

    static void newHeight() { // line 530
        nh = (int) (rnd.nextDouble() * 5 + 3);
    }

    static void newObject() { // line 550
        r = (int) (rnd.nextDouble() * 4) + 1;
        w = rnd.nextDouble() > 0.8 ? 1 : 0;
        c = P[r].substring(0, 1);
        p = 1;
        m++;
        if (m == fm) c = "CAULDRON";
    }

    static void drawWitch() { // line 490
        printAt(16, 14 - hh, "-Y-=");
    }

    static void eraseWitch() { // line 510
        printAt(16, 14 - h, "    ");
    }

    static void scroll() throws InterruptedException { // line 430
        gd++;
        if (gd == 6) gd = 1;
        printAt(1, 15, GS[gd]);
        printAt(p, 14, " ");
        p++;
        if (p == 20) newObject();
        printAt(p, 14, c);
        lap();
    }

    static void snatcher() throws InterruptedException { // line 280
        printAt(p, 14, "W");
        show();
        Thread.sleep(1000);
        nw--;
        if (nw == 0) ff = 1;
    }

    static void pickUp() throws InterruptedException { // line 320
        if (w == 1) {
            snatcher();
            return;
        }
        G[r]++;
        printAt(17, 1 + r, String.valueOf(G[r]));
        p = 19;
        scroll();
        int enough = 0;
        for (int i = 1; i <= 4; i++) {
            if (G[i] >= N[i]) enough++;
        }
        if (enough == 4) ef = 1;
    }

    static void setup() { // line 700
        P[1] = "TOES OF NEWTS";
        P[2] = "EYES OF LIZARDS";
        P[3] = "ROOTS OF IVY";
        P[4] = "BRAINS OF BATS";
        String ground = ">====>====>====>====>====";
        for (int i = 1; i <= 5; i++) {
            int end = Math.min(i - 1 + i + 20, ground.length());
            GS[6 - i] = ground.substring(i - 1, end);
        }
        gd = 1;
    }

    static void recipe() throws InterruptedException { // line 620
        System.out.print("\u001b[2J\u001b[H");
        System.out.println();
        System.out.println();
        System.out.println("THE POTION MUST HAVE");
        System.out.println();
        for (int i = 1; i <= 4; i++) {
            N[i] = (int) (rnd.nextDouble() * 3) + 2;
            System.out.println();
            System.out.println(" " + N[i] + " " + P[i]);
        }
        System.out.println();
        System.out.println();
        System.out.println("PRESS RETURN TO PLAY");
        System.out.flush();
        if (!inputLine()) System.exit(0);
        System.out.print("\u001b[2J");
    }

    static void finish(String message) { // lines 230-270
        printAt(1, 15, message);
        show();
        System.exit(0);
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Recipe` knows what Superwitch wants, `Land` scrolls the ground and hands out the items (`Item`), `Witch` flies, `Broomsticks` counts your spares, and `Screen` is the page everything is drawn on. `Pace` is the tick, and `WitchGame` runs the loop. The keyboard hides behind `Keyboard`. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `java Main`, or `java Main 42 100` to replay game 42 with a tick of 100 ms.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same game, and a tick in milliseconds (lower is faster):
    //   java Main 42 100
    public static void main(String[] args) {
        Random random = new Random();
        if (args.length > 0) {
            try {
                random = new Random(Long.parseLong(args[0]));
            } catch (NumberFormatException ignored) {
                // Not a seed, so keep a random game
            }
        }

        int tick = 150;
        if (args.length > 1) {
            try {
                int given = Integer.parseInt(args[1]);
                if (given > 0) tick = given;
            } catch (NumberFormatException ignored) {
                // Keep the default speed
            }
        }

        new WitchGame(random, new ConsoleKeyboard(), new Pace(tick)).run();
    }
}
```

#### WitchGame.java

```java
import java.util.Random;

// The game loop: fly, swoop, pick up, and keep an eye on the cauldron.
public class WitchGame {
    private static final int CAULDRON_NUMBER = 50; // FM in the book: the 50th object is the cauldron
    private static final int PICK_UP_POSITION = 17; // the witch's Y is at column 17

    private final Random random;
    private final Keyboard keyboard;
    private final Pace pace;

    private final Screen screen = new Screen();
    private final Recipe recipe;
    private final Land land;
    private final Witch witch = new Witch();
    private final Broomsticks broomsticks = new Broomsticks();

    public WitchGame(Random random, Keyboard keyboard, Pace pace) {
        this.random = random;
        this.keyboard = keyboard;
        this.pace = pace;
        this.recipe = new Recipe(random);
        this.land = new Land(random, CAULDRON_NUMBER);
    }

    public void run() {
        screen.showRecipe(recipe);
        if (!keyboard.waitForReturn()) return; // no more input: leave quietly
        screen.clear();

        witch.reset(newHeight());
        land.newItem();
        for (int i = 0; i < Ingredients.NAMES.length; i++) {
            screen.printAt(1, 2 + i, Ingredients.NAMES[i] + ":");
        }

        while (true) {
            witch.draw(screen);
            scroll();
            if (land.cauldronAppeared()) { finish("TOO LATE!"); return; }
            if (recipe.isComplete()) { finish("WELL DONE! SUPERWITCH IS PLEASED WITH YOU"); return; }
            if (!keyboard.keyPressed()) {
                if (keyboard.isClosed()) return;
                continue;
            }

            swoop();
            if (land.position() == PICK_UP_POSITION) pickUp();
            if (broomsticks.isOut()) { finish("OUT OF BROOMSTICKS!"); return; }
            keyboard.forget();

            climb(newHeight());
        }
    }

    // Lines 130-160: down to the ground, while the land keeps scrolling
    private void swoop() {
        do {
            witch.moveTo(witch.height() - 1, screen);
            scroll();
        } while (witch.height() > 0);
    }

    // Lines 200-220: back up to a new height
    private void climb(int target) {
        while (true) {
            witch.moveTo(witch.height() + 1, screen);
            if (witch.height() == target) return;
            scroll();
        }
    }

    // Lines 320-420
    private void pickUp() {
        if (land.item().isSnatcher()) {
            screen.printAt(land.position(), 14, "W");
            screen.show();
            pace.mourn();
            broomsticks.lose();
            return;
        }

        int count = recipe.collect(land.item().ingredient());
        screen.printAt(17, 2 + land.item().ingredient(), String.valueOf(count));
        land.take();
        scroll();
    }

    private void scroll() {
        land.scroll(screen);
        screen.show();
        pace.lap();
    }

    private int newHeight() { // line 530
        return (int) (random.nextDouble() * 5 + 3);
    }

    // Lines 230-270
    private void finish(String message) {
        screen.printAt(1, 15, message);
        screen.show();
    }
}
```

#### Ingredients.java

```java
// P$ in the book. The first letter is what you see flying past.
public final class Ingredients {
    public static final String[] NAMES = {
        "TOES OF NEWTS",
        "EYES OF LIZARDS",
        "ROOTS OF IVY",
        "BRAINS OF BATS",
    };

    private Ingredients() {
    }
}
```

#### Recipe.java

```java
import java.util.Random;

// What Superwitch wants (N in the book) and what you have so far (G).
public class Recipe {
    private final int[] needed = new int[Ingredients.NAMES.length];
    private final int[] collected = new int[Ingredients.NAMES.length];

    public Recipe(Random random) {
        for (int i = 0; i < needed.length; i++) needed[i] = random.nextInt(3) + 2; // 2 to 4 of each
    }

    public int needed(int ingredient) {
        return needed[ingredient];
    }

    // Returns how many of that ingredient you have now
    public int collect(int ingredient) {
        return ++collected[ingredient];
    }

    public boolean isComplete() {
        for (int i = 0; i < needed.length; i++) {
            if (collected[i] < needed[i]) return false;
        }
        return true;
    }
}
```

#### Item.java

```java
// Something on the ground: an ingredient, the Snatcher in disguise, or the cauldron.
// look is what you see: one letter, or the whole word CAULDRON.
public record Item(int ingredient, boolean isSnatcher, String look) {
}
```

#### Land.java

```java
import java.util.Random;

// The ground scrolling past, and the items on it, one at a time.
// An item starts at column 1 and walks to the right until it is gone.
public class Land {
    private static final String PATTERN = ">====>====>====>====>====";

    private final Random random;
    private final int cauldronNumber;
    private final String[] stages = new String[5];
    private int stage;
    private int created;
    private Item item = new Item(0, false, " ");
    private int position = 1;

    public Land(Random random, int cauldronNumber) {
        this.random = random;
        this.cauldronNumber = cauldronNumber;
        // Five stages of the same pattern, shifted one step each (lines 740-760)
        for (int i = 1; i <= 5; i++) {
            int end = Math.min(i - 1 + i + 20, PATTERN.length());
            stages[5 - i] = PATTERN.substring(i - 1, end);
        }
    }

    public Item item() {
        return item;
    }

    public int position() {
        return position;
    }

    // The cauldron shows up as object number FM, and then it is too late
    public boolean cauldronAppeared() {
        return created == cauldronNumber;
    }

    // Lines 550-600
    public void newItem() {
        int ingredient = random.nextInt(4);
        boolean snatcher = random.nextDouble() > 0.8;
        created++;
        String look = created == cauldronNumber ? "CAULDRON" : Ingredients.NAMES[ingredient].substring(0, 1);
        item = new Item(ingredient, snatcher, look);
        position = 1;
    }

    // Line 360: the item you picked up is gone
    public void take() {
        position = 19;
    }

    // Lines 430-480
    public void scroll(Screen screen) {
        stage = (stage + 1) % stages.length;
        screen.printAt(1, 15, stages[stage]);
        screen.printAt(position, 14, " ");
        position++;
        if (position == 20) newItem();
        screen.printAt(position, 14, item.look());
    }
}
```

#### Witch.java

```java
// The witch on her broomstick: "-Y-=" at column 16, height rows above the ground.
public class Witch {
    private int height;

    public int height() {
        return height;
    }

    public void reset(int height) {
        this.height = height;
    }

    public void draw(Screen screen) {
        screen.printAt(16, 14 - height, "-Y-=");
    }

    // Rub out the old picture, then draw the new one
    public void moveTo(int newHeight, Screen screen) {
        screen.printAt(16, 14 - height, "    ");
        height = newHeight;
        draw(screen);
    }
}
```

#### Broomsticks.java

```java
// NW in the book: you start with four (three spares), and the Snatcher takes them one by one.
public class Broomsticks {
    private int left = 4;

    public boolean isOut() {
        return left == 0;
    }

    public void lose() {
        left--;
    }
}
```

#### Screen.java

```java
// The screen is a grid of characters. printAt draws on it, like TAB in BASIC.
public class Screen {
    private static final int WIDTH = 42;
    private static final int ROWS = 15;

    private final char[][] cells = new char[ROWS][];

    public Screen() {
        for (int y = 0; y < ROWS; y++) cells[y] = " ".repeat(WIDTH).toCharArray();
    }

    public void printAt(int x, int y, String text) {
        for (int i = 0; i < text.length(); i++) {
            if (x - 1 + i >= 0 && x - 1 + i < WIDTH) cells[y - 1][x - 1 + i] = text.charAt(i);
        }
    }

    public void clear() {
        System.out.print("\u001b[2J");
    }

    public void show() {
        StringBuilder frame = new StringBuilder("\u001b[H");
        for (char[] row : cells) frame.append(row).append('\n');
        frame.append("Type a letter, press Enter to swoop\n");
        System.out.print(frame);
        System.out.flush();
    }

    // Lines 620-680
    public void showRecipe(Recipe recipe) {
        System.out.print("\u001b[2J\u001b[H");
        System.out.println();
        System.out.println();
        System.out.println("THE POTION MUST HAVE");
        System.out.println();
        for (int i = 0; i < Ingredients.NAMES.length; i++) {
            System.out.println();
            System.out.println(" " + recipe.needed(i) + " " + Ingredients.NAMES[i]);
        }
        System.out.println();
        System.out.println();
        System.out.println("PRESS RETURN TO PLAY");
        System.out.flush();
    }
}
```

#### Pace.java

```java
// How long things take. One lap of the main loop is one tick.
public class Pace {
    private final int tickMilliseconds;

    public Pace(int tickMilliseconds) {
        this.tickMilliseconds = tickMilliseconds;
    }

    public void lap() {
        sleep(tickMilliseconds);
    }

    // The pause when the Snatcher gets your broomstick (line 290)
    public void mourn() {
        sleep(1000);
    }

    private static void sleep(long milliseconds) {
        try {
            Thread.sleep(milliseconds);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }
}
```

#### Keyboard.java

```java
// What the game needs from the player. Where it comes from
// (keyboard, test, a very patient witch) is somebody else's problem.
public interface Keyboard {
    // Waits for Return. False when there is no more input.
    boolean waitForReturn();

    // Did somebody press a key since the last time we asked?
    boolean keyPressed();

    // Forget keys that were pressed while the witch was busy
    void forget();

    // True once there will be no more input.
    boolean isClosed();
}
```

#### ConsoleKeyboard.java

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.concurrent.LinkedBlockingQueue;

public class ConsoleKeyboard implements Keyboard {
    private static final String END = new String("end of input"); // marks the end of the keyboard

    private final LinkedBlockingQueue<String> lines = new LinkedBlockingQueue<>();
    private boolean closed;

    public ConsoleKeyboard() {
        Thread reader = new Thread(this::readLines);
        reader.setDaemon(true);
        reader.start();
    }

    @Override
    public boolean isClosed() {
        return closed;
    }

    @Override
    public boolean waitForReturn() {
        if (closed) return false;
        String line;
        try {
            line = lines.take();
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            return false;
        }
        if (line == END) closed = true;
        return line != END;
    }

    // Every line is one key press, so "xxx" is still only one swoop
    @Override
    public boolean keyPressed() {
        boolean pressed = false;
        String line;
        while (!closed && (line = lines.poll()) != null) {
            if (line == END) closed = true;
            else pressed = true;
        }
        return pressed;
    }

    @Override
    public void forget() {
        keyPressed();
    }

    // The keyboard is read on its own thread, so the game never has to wait for it
    private void readLines() {
        try (BufferedReader in = new BufferedReader(new InputStreamReader(System.in))) {
            String line;
            while ((line = in.readLine()) != null) lines.add(line);
        } catch (IOException ignored) {
            // Treat a broken keyboard like the end of the input
        }
        lines.add(END);
    }
}
```

</details>

<details>
<summary>C++</summary>
<!-- compiles ok -->

```cpp
#include <algorithm>
#include <chrono>
#include <cstdlib>
#include <deque>
#include <iostream>
#include <mutex>
#include <optional>
#include <random>
#include <string>
#include <thread>

const int WIDTH = 42;
const int ROWS = 15;

std::mt19937 rng{std::random_device{}()};
std::string screen_[ROWS]; // printAt draws on it, like TAB

std::string P[5];  // P$(1..4): the ingredients
int N[5];          // N(1..4): how many the recipe needs
int G[5];          // G(1..4): how many we have
std::string GS[6]; // G$(1..5): the five stages of the ground
int gd = 1;        // GD: which stage is showing
int nw = 4;        // NW: broomsticks left
int m = 0;         // M: objects created so far
int fm = 50;       // FM: the object number that is the cauldron
int h, hh, nh;     // H, HH, NH: height of the witch, new height, target height
int ef, ff;        // EF: all ingredients, FF: no broomsticks left
int r, w;          // R, W: kind of the current object, 1 if it is the Snatcher
std::string c;     // C$: what the current object looks like
int p = 1;         // P: where the object is
int tick = 150;

// The keyboard is read on its own thread: nullopt marks the end of the input
std::mutex lock_;
std::deque<std::optional<std::string>> lines;
bool eof = false;

// The keyboard thread may still be waiting inside getline, and a normal exit
// would wait for it. So we flush and leave without the usual clean-up.
[[noreturn]] void quit() {
    std::cout << std::flush;
    std::_Exit(0);
}

double rnd01() { return std::uniform_real_distribution<double>(0.0, 1.0)(rng); }

void readKeyboard() {
    std::string line;
    while (std::getline(std::cin, line)) {
        std::lock_guard<std::mutex> guard(lock_);
        lines.push_back(line);
    }
    std::lock_guard<std::mutex> guard(lock_);
    lines.push_back(std::nullopt);
}

// Like INKEY$(0) in a loop: true if somebody typed something since last lap
bool keyPressed() {
    std::lock_guard<std::mutex> guard(lock_);
    bool pressed = false;
    while (!eof && !lines.empty()) {
        if (!lines.front()) eof = true;
        else pressed = true;
        lines.pop_front();
    }
    return pressed;
}

// Keys typed during a swoop are forgotten, as with INKEY$
void flushKeys() {
    std::lock_guard<std::mutex> guard(lock_);
    while (!eof && !lines.empty()) {
        if (!lines.front()) eof = true;
        lines.pop_front();
    }
}

// Like INPUT: waits for a whole line, false when the input has ended
bool inputLine() {
    while (true) {
        {
            std::lock_guard<std::mutex> guard(lock_);
            if (eof) return false;
            if (!lines.empty()) {
                bool got = lines.front().has_value();
                lines.pop_front();
                if (!got) eof = true;
                return got;
            }
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }
}

void printAt(int x, int y, const std::string& text) { // line 610
    for (size_t i = 0; i < text.size(); ++i) {
        int col = x - 1 + static_cast<int>(i);
        if (col >= 0 && col < WIDTH) screen_[y - 1][col] = text[i];
    }
}

void show() {
    std::string out = "\x1b[H";
    for (const auto& row : screen_) out += row + "\n";
    out += "Type a letter, press Enter to swoop\n";
    std::cout << out << std::flush;
}

void lap() {
    show();
    std::this_thread::sleep_for(std::chrono::milliseconds(tick));
}

void newHeight() { nh = static_cast<int>(rnd01() * 5 + 3); } // line 530

void newObject() { // line 550
    r = static_cast<int>(rnd01() * 4) + 1;
    w = rnd01() > 0.8 ? 1 : 0;
    c = P[r].substr(0, 1);
    p = 1;
    ++m;
    if (m == fm) c = "CAULDRON";
}

void drawWitch() { printAt(16, 14 - hh, "-Y-="); } // line 490

void eraseWitch() { printAt(16, 14 - h, "    "); } // line 510

void scroll() { // line 430
    ++gd;
    if (gd == 6) gd = 1;
    printAt(1, 15, GS[gd]);
    printAt(p, 14, " ");
    ++p;
    if (p == 20) newObject();
    printAt(p, 14, c);
    lap();
}

void snatcher() { // line 280
    printAt(p, 14, "W");
    show();
    std::this_thread::sleep_for(std::chrono::seconds(1));
    --nw;
    if (nw == 0) ff = 1;
}

void pickUp() { // line 320
    if (w == 1) {
        snatcher();
        return;
    }
    ++G[r];
    printAt(17, 1 + r, std::to_string(G[r]));
    p = 19;
    scroll();
    int enough = 0;
    for (int i = 1; i <= 4; ++i)
        if (G[i] >= N[i]) ++enough;
    if (enough == 4) ef = 1;
}

void setup() { // line 700
    P[1] = "TOES OF NEWTS";
    P[2] = "EYES OF LIZARDS";
    P[3] = "ROOTS OF IVY";
    P[4] = "BRAINS OF BATS";
    std::string ground = ">====>====>====>====>====";
    for (int i = 1; i <= 5; ++i) GS[6 - i] = ground.substr(i - 1, i + 20);
    gd = 1;
}

void recipe() { // line 620
    std::cout << "\x1b[2J\x1b[H\n\nTHE POTION MUST HAVE\n\n";
    for (int i = 1; i <= 4; ++i) {
        N[i] = static_cast<int>(rnd01() * 3) + 2;
        std::cout << "\n " << N[i] << " " << P[i] << "\n";
    }
    std::cout << "\n\nPRESS RETURN TO PLAY" << std::endl;
    if (!inputLine()) quit();
    std::cout << "\x1b[2J";
}

void finish(const std::string& message) { // lines 230-270
    printAt(1, 15, message);
    show();
    quit();
}

int main(int argc, char* argv[]) {
    // Try: ./flying_witches 100   (milliseconds per lap, lower is faster)
    if (argc > 1) {
        try {
            int given = std::stoi(argv[1]);
            if (given > 0) tick = given;
        } catch (const std::exception&) {
            // Keep the default speed
        }
    }
    std::thread(readKeyboard).detach();
    for (auto& row : screen_) row = std::string(WIDTH, ' ');

    setup();
    recipe();
    newHeight();
    h = nh;
    newObject();
    ef = ff = 0;
    hh = h;
    for (int i = 1; i <= 4; ++i) printAt(1, 1 + i, P[i] + ":");

    while (true) {
        drawWitch();
        scroll();
        if (m == fm) finish("TOO LATE!");
        if (ef == 1) finish("WELL DONE! SUPERWITCH IS PLEASED WITH YOU"); // the book forgets the GOTO 260 here
        if (!keyPressed()) {
            if (eof) quit();
            continue;
        }

        do { // swoop down
            hh = h - 1;
            eraseWitch();
            drawWitch();
            scroll();
            h = hh;
        } while (h > 0);
        if (p == 17) pickUp();
        if (ff == 1) finish("OUT OF BROOMSTICKS!");
        flushKeys();

        newHeight();
        while (true) { // climb back up
            hh = h + 1;
            eraseWitch();
            drawWitch();
            h = hh;
            if (h == nh) break;
            scroll();
        }
    }
}
```

</details>

## Explanation

The recipe screen (lines 620 to 690) picks how many of each ingredient Superwitch wants, 2 to 4, and waits for Return. Then the game screen has four parts: the recipe names on rows 2 to 5 with your count at column 17, the witch `-Y-=` on columns 16 to 19 at row `14-H`, the objects on row 14, and the ground on row 15.

The ground is the clever bit. Lines 740 to 760 cut the string `>====>====>====>====>====` into five slightly shifted copies, `G$(1)` to `G$(5)`. Every time line 430 runs it moves `GD` one step along and prints the next copy, which looks like the ground rushing by. The same subroutine erases the object, moves it one step to the right (`P=P+1`) and draws it again. When `P` reaches 20 the object has left the screen and line 550 makes a new one: a random ingredient `R`, a 20 percent chance (`RND(1)>0.8`) that it is really the Snatcher `W`, and the first letter of the ingredient as its look. Since the Snatcher looks just like an ingredient, you can only guess.

Waiting for a key is the loop on lines 90 to 120: draw, scroll, check, look at the keyboard, repeat. A swoop (lines 130 to 160) lowers the witch one row at a time and scrolls the ground each time, so the objects keep moving while you fall. That is the whole puzzle. The witch's `Y` is on column 17, and line 170 asks `P=17`, so you must press the key when the object is `H` steps (the witch's height) plus one lap from column 17. Pick it up and line 330 counts it, line 360 throws the object away by setting `P=19`, and lines 370 to 410 check if the whole recipe is done. Land on the Snatcher and line 280 prints a `W`, waits, and takes a broomstick (`NW`). Lines 190 to 220 then lift the witch to a new random height, which changes the timing for next time.

`M` counts the objects made. When it reaches `FM` (50) the object is the word `CAULDRON`, and line 100 ends the game with "TOO LATE!" the moment it appears at the left edge.

The listing has a small bug. Line 230 is missing its `:GOTO 260`, so the winning message is replaced by "OUT OF BROOMSTICKS!" on line 240 before it is printed. The listing above is exactly as printed, so add `:GOTO 260` to line 230 if you type it in. The modern ports already show the right message.

## Challenges

1. **Easier or harder**: Make the game easier by increasing `FM` in line 20. That puts more objects between the start and the cauldron.
2. **Graphics instead of letters**: Try changing the letters into graphics symbols.
3. **New ingredients**: Change the `DATA` on line 730. Remember that the first letter is what you see, so no two ingredients may start with the same one.
4. **Superwitch's revenge**: What will Superwitch do to you if you fail? Try adding comments and penalties to the game.

## Copyright

These programs are adaptations of the original _Usborne Computer Guides_ published in the 1980s. The books are free to download for personal or educational use from [Usborne’s Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Weird Computer Games](./).
