# Iceberg

**Book**: _[Computer Battlegames](https://drive.google.com/file/d/0Bxv0SsvibDMTVUExUjFhTURCSU0/view?usp=sharing&resourcekey=0-v2liG0G60g8b7DXjJtDBXg)_   
**Author**:  [Usborne Publishing](https://usborne.com/)    
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

Your hull is badly damaged and you have no time to speak of. As you limp slowly home through treacherous frozen waters, you become aware that an enemy ship is after you. Strangely, it can only detect you if you stop moving. Your best chance is to lure it into an iceberg and escape. Can you escape?

## Pseudocode

```plaintext
start
place 4 to 11 icebergs at random on an 8x8 sea
place the enemy ship and your ship on free squares
repeat:
    display the sea
    get your move (N, S, E or W, anything else means stay)
    move your ship one square, but not off the edge
    if you sailed into the enemy: you've been caught, end
    if you sailed into an iceberg: you've hit an iceberg, end
    move the enemy one square straight towards you (diagonals too)
    if the enemy reached you: you've been caught, end
    if the enemy hit an iceberg: you're safe, end
end
```

## Flowchart

```mermaid
graph TD
    Start --> Initialize[Place icebergs, enemy and you]
    Initialize --> DisplayGrid[Display the sea]
    DisplayGrid --> GetMove[Get your move]
    GetMove --> UpdatePlayer[Move your ship]
    UpdatePlayer --> CheckCollision{Hit the enemy or an iceberg?}
    CheckCollision -->|Yes| EndGame[Caught or sunk]
    CheckCollision -->|No| UpdateEnemy[Enemy steers towards you]
    UpdateEnemy --> EnemyCheck{Enemy reached you?}
    EnemyCheck -->|Yes| EndGame
    EnemyCheck -->|No| EnemyIce{Enemy hit an iceberg?}
    EnemyIce -->|Yes| Success[You're safe]
    EnemyIce -->|No| DisplayGrid
    Success --> End
    EndGame --> End
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 PRINT "ICEBERG"
20 DIM B(8,8)
30 LET N=INT(RND*8+4)
40 FOR I=1 TO N
50 LET B(INT(RND*8+1),INT(RND*8+1))=23
60 NEXT I
70 LET SX=INT(RND*8+1)
80 LET SY=INT(RND*8+1)
90 IF B(SX,SY)<>0 THEN GOTO 70
100 LET B(SX,SY)=63
110 LET YX=INT(RND*8+1)
120 LET YY=INT(RND*8+1)
130 IF B(YX,YY)<>0 THEN GOTO 110
140 LET B(YX,YY)=62
150 CLS
160 FOR Y=1 TO 8
170 FOR X=1 TO 8
180 IF B(X,Y)=0 THEN GOTO 210
190 PRINT CHR$(B(X,Y));
200 GOTO 220
210 PRINT ".";
220 PRINT " ";
230 NEXT X
240 PRINT
250 NEXT Y
260 LET B(YX,YY)=0
270 PRINT "DIRECTION (N,S,E,W) "
280 INPUT D$
290 LET YY=YY+(D$="S" AND YY<>8)
300 LET YY=YY-(D$="N" AND YY<>1)
310 LET YX=YX+(D$="E" AND YX<>8)
320 LET YX=YX-(D$="W" AND YX<>1)
330 IF B(YX,YY)=63 THEN GOTO 500
340 IF B(YX,YY)=23 THEN GOTO 600
350 LET B(YX,YY)=62
360 LET B(SX,SY)=0
370 LET SX=SX+SGN(YX-SX)
380 LET SY=SY+SGN(YY-SY)
390 IF B(SX,SY)=62 THEN GOTO 500
400 IF B(SX,SY)=23 THEN GOTO 700
410 LET B(SX,SY)=63
420 GOTO 150
500 PRINT "YOU'VE BEEN CAUGHT"
510 GOTO 800
600 PRINT "YOU'VE HIT AN ICEBERG"
610 GOTO 800
700 PRINT "YOU'RE SAFE - HE'S HIT ONE"
800 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;

class Iceberg
{
    const int Size = 8;
    const char Empty = '\0';
    const char IcebergMark = '*';
    const char EnemyShip = 'Z';
    const char YourShip = 'Y';

    static void Main()
    {
        Random random = new Random();
        char[,] sea = new char[Size, Size];

        Console.WriteLine("Iceberg");

        // 4 to 11 icebergs (two can land on the same square)
        int icebergs = random.Next(4, 12);
        for (int i = 0; i < icebergs; i++)
            sea[random.Next(Size), random.Next(Size)] = IcebergMark;

        int enemyX, enemyY;
        do
        {
            enemyX = random.Next(Size);
            enemyY = random.Next(Size);
        } while (sea[enemyX, enemyY] != Empty);
        sea[enemyX, enemyY] = EnemyShip;

        int youX, youY;
        do
        {
            youX = random.Next(Size);
            youY = random.Next(Size);
        } while (sea[youX, youY] != Empty);
        sea[youX, youY] = YourShip;

        while (true)
        {
            Console.WriteLine();
            for (int y = 0; y < Size; y++)
            {
                for (int x = 0; x < Size; x++)
                    Console.Write(sea[x, y] == Empty ? ". " : $"{sea[x, y]} ");
                Console.WriteLine();
            }

            sea[youX, youY] = Empty;

            Console.Write("Direction (N,S,E,W)? ");
            string? line = Console.ReadLine();
            if (line is null) return; // No more input: give up quietly

            // Anything else than N, S, E or W means you stay where you are
            string direction = line.Trim().ToUpper();
            if (direction == "S" && youY < Size - 1) youY++;
            if (direction == "N" && youY > 0) youY--;
            if (direction == "E" && youX < Size - 1) youX++;
            if (direction == "W" && youX > 0) youX--;

            if (sea[youX, youY] == EnemyShip)
            {
                Console.WriteLine("You've been caught");
                return;
            }
            if (sea[youX, youY] == IcebergMark)
            {
                Console.WriteLine("You've hit an iceberg");
                return;
            }
            sea[youX, youY] = YourShip;

            // The enemy steers one square straight towards you, diagonals included
            sea[enemyX, enemyY] = Empty;
            enemyX += Math.Sign(youX - enemyX);
            enemyY += Math.Sign(youY - enemyY);

            if (sea[enemyX, enemyY] == YourShip)
            {
                Console.WriteLine("You've been caught");
                return;
            }
            if (sea[enemyX, enemyY] == IcebergMark)
            {
                Console.WriteLine("You're safe - he's hit one");
                return;
            }
            sea[enemyX, enemyY] = EnemyShip;
        }
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Sea` knows where the icebergs and ships are and enforces the rules, `Position` knows how to take one step, and `IcebergGame` takes turns. The keyboard hides behind `IPlayerInput`. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same sea.

#### Program.cs

```csharp
// Pick a seed to replay the same sea: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new IcebergGame(Sea.Generate(random), new ConsoleInput());
game.Run();
```

#### IcebergGame.cs

```csharp
// The game loop: you move, then the enemy steers towards you.
public class IcebergGame(Sea sea, IPlayerInput input)
{
    public void Run()
    {
        Console.WriteLine("Iceberg");

        GameOutcome outcome = GameOutcome.StillSailing;
        while (outcome == GameOutcome.StillSailing)
        {
            Console.WriteLine();
            Console.Write(sea.Draw());

            Direction? direction = input.AskForDirection("Direction (N,S,E,W)?");
            if (direction is null) return; // No more input: give up quietly

            outcome = sea.MoveYou(direction.Value);
            if (outcome == GameOutcome.StillSailing)
                outcome = sea.MoveEnemy();
        }

        Console.WriteLine(Describe(outcome));
    }

    private static string Describe(GameOutcome outcome) => outcome switch
    {
        GameOutcome.Caught => "You've been caught",
        GameOutcome.HitIceberg => "You've hit an iceberg",
        GameOutcome.EnemyHitIceberg => "You're safe - he's hit one",
        _ => "",
    };
}
```

#### Sea.cs

```csharp
// The 8x8 sea: where the icebergs are, and where the two ships sail.
public class Sea
{
    public const int Size = 8;

    private readonly HashSet<Position> icebergs;
    private Position you;
    private Position enemy;

    private Sea(HashSet<Position> icebergs, Position you, Position enemy)
    {
        this.icebergs = icebergs;
        this.you = you;
        this.enemy = enemy;
    }

    public static Sea Generate(Random random)
    {
        // 4 to 11 icebergs (two can land on the same square)
        var icebergs = new HashSet<Position>();
        int count = random.Next(4, 12);
        for (int i = 0; i < count; i++)
            icebergs.Add(Position.RandomSquare(random, Size));

        Position enemy = FreeSquare(random, icebergs);
        Position you = FreeSquare(random, icebergs, enemy);
        return new Sea(icebergs, you, enemy);
    }

    private static Position FreeSquare(Random random, HashSet<Position> icebergs, params Position[] taken)
    {
        while (true)
        {
            Position square = Position.RandomSquare(random, Size);
            if (!icebergs.Contains(square) && !taken.Contains(square))
                return square;
        }
    }

    public GameOutcome MoveYou(Direction direction)
    {
        you = you.Step(direction, Size);

        if (you == enemy) return GameOutcome.Caught;
        if (icebergs.Contains(you)) return GameOutcome.HitIceberg;
        return GameOutcome.StillSailing;
    }

    public GameOutcome MoveEnemy()
    {
        // The enemy steers one square straight towards you, diagonals included
        enemy = enemy.StepTowards(you);

        if (enemy == you) return GameOutcome.Caught;
        if (icebergs.Contains(enemy)) return GameOutcome.EnemyHitIceberg;
        return GameOutcome.StillSailing;
    }

    public string Draw()
    {
        var picture = new System.Text.StringBuilder();
        for (int y = 0; y < Size; y++)
        {
            for (int x = 0; x < Size; x++)
                picture.Append(SymbolAt(new Position(x, y))).Append(' ');
            picture.AppendLine();
        }
        return picture.ToString();
    }

    private char SymbolAt(Position square)
    {
        if (square == you) return 'Y';
        if (square == enemy) return 'Z';
        if (icebergs.Contains(square)) return '*';
        return '.';
    }
}
```

#### Position.cs

```csharp
// A square on the sea. Records compare by value, so two positions
// with the same X and Y are equal.
public readonly record struct Position(int X, int Y)
{
    public static Position RandomSquare(Random random, int size) =>
        new(random.Next(size), random.Next(size));

    // Steering into the edge of the map means you stay put
    public Position Step(Direction direction, int size) => direction switch
    {
        Direction.North when Y > 0 => this with { Y = Y - 1 },
        Direction.South when Y < size - 1 => this with { Y = Y + 1 },
        Direction.West when X > 0 => this with { X = X - 1 },
        Direction.East when X < size - 1 => this with { X = X + 1 },
        _ => this,
    };

    public Position StepTowards(Position target) =>
        new(X + Math.Sign(target.X - X), Y + Math.Sign(target.Y - Y));
}
```

#### Direction.cs

```csharp
public enum Direction
{
    North,
    South,
    East,
    West,
    Stay, // Anything else than N, S, E or W
}
```

#### GameOutcome.cs

```csharp
public enum GameOutcome
{
    StillSailing,
    Caught,
    HitIceberg,
    EnemyHitIceberg,
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "which way?". Where the answer comes from
// (keyboard, test, a seasick robot) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    Direction? AskForDirection(string question);
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public Direction? AskForDirection(string question)
    {
        Console.Write($"{question} ");
        string? answer = Console.ReadLine();

        if (answer is null)
            return null;

        return answer.Trim().ToUpper() switch
        {
            "N" => Direction.North,
            "S" => Direction.South,
            "E" => Direction.East,
            "W" => Direction.West,
            _ => Direction.Stay,
        };
    }
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import random

SIZE = 8
EMPTY = ""
ICEBERG = "*"
ENEMY_SHIP = "Z"
YOUR_SHIP = "Y"

sea = [[EMPTY] * SIZE for _ in range(SIZE)]  # sea[x][y]

print("Iceberg")

# 4 to 11 icebergs (two can land on the same square)
for _ in range(random.randint(4, 11)):
    sea[random.randrange(SIZE)][random.randrange(SIZE)] = ICEBERG

while True:
    enemy_x, enemy_y = random.randrange(SIZE), random.randrange(SIZE)
    if sea[enemy_x][enemy_y] == EMPTY:
        break
sea[enemy_x][enemy_y] = ENEMY_SHIP

while True:
    you_x, you_y = random.randrange(SIZE), random.randrange(SIZE)
    if sea[you_x][you_y] == EMPTY:
        break
sea[you_x][you_y] = YOUR_SHIP


def sign(n):
    return (n > 0) - (n < 0)


while True:
    print()
    for y in range(SIZE):
        print(" ".join(sea[x][y] or "." for x in range(SIZE)) + " ")

    sea[you_x][you_y] = EMPTY

    try:
        direction = input("Direction (N,S,E,W)? ").strip().upper()
    except EOFError:
        break  # No more input: give up quietly

    # Anything else than N, S, E or W means you stay where you are
    if direction == "S" and you_y < SIZE - 1: you_y += 1
    if direction == "N" and you_y > 0: you_y -= 1
    if direction == "E" and you_x < SIZE - 1: you_x += 1
    if direction == "W" and you_x > 0: you_x -= 1

    if sea[you_x][you_y] == ENEMY_SHIP:
        print("You've been caught")
        break
    if sea[you_x][you_y] == ICEBERG:
        print("You've hit an iceberg")
        break
    sea[you_x][you_y] = YOUR_SHIP

    # The enemy steers one square straight towards you, diagonals included
    sea[enemy_x][enemy_y] = EMPTY
    enemy_x += sign(you_x - enemy_x)
    enemy_y += sign(you_y - enemy_y)

    if sea[enemy_x][enemy_y] == YOUR_SHIP:
        print("You've been caught")
        break
    if sea[enemy_x][enemy_y] == ICEBERG:
        print("You're safe - he's hit one")
        break
    sea[enemy_x][enemy_y] = ENEMY_SHIP
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class Iceberg {
    static final int SIZE = 8;
    static final char EMPTY = '\0';
    static final char ICEBERG = '*';
    static final char ENEMY_SHIP = 'Z';
    static final char YOUR_SHIP = 'Y';

    public static void main(String[] args) {
        Random random = new Random();
        Scanner scanner = new Scanner(System.in);
        char[][] sea = new char[SIZE][SIZE];

        System.out.println("Iceberg");

        // 4 to 11 icebergs (two can land on the same square)
        int icebergs = random.nextInt(4, 12);
        for (int i = 0; i < icebergs; i++)
            sea[random.nextInt(SIZE)][random.nextInt(SIZE)] = ICEBERG;

        int enemyX, enemyY;
        do {
            enemyX = random.nextInt(SIZE);
            enemyY = random.nextInt(SIZE);
        } while (sea[enemyX][enemyY] != EMPTY);
        sea[enemyX][enemyY] = ENEMY_SHIP;

        int youX, youY;
        do {
            youX = random.nextInt(SIZE);
            youY = random.nextInt(SIZE);
        } while (sea[youX][youY] != EMPTY);
        sea[youX][youY] = YOUR_SHIP;

        while (true) {
            System.out.println();
            for (int y = 0; y < SIZE; y++) {
                for (int x = 0; x < SIZE; x++)
                    System.out.print(sea[x][y] == EMPTY ? ". " : sea[x][y] + " ");
                System.out.println();
            }

            sea[youX][youY] = EMPTY;

            System.out.print("Direction (N,S,E,W)? ");
            if (!scanner.hasNextLine()) return; // No more input: give up quietly

            // Anything else than N, S, E or W means you stay where you are
            String direction = scanner.nextLine().trim().toUpperCase();
            if (direction.equals("S") && youY < SIZE - 1) youY++;
            if (direction.equals("N") && youY > 0) youY--;
            if (direction.equals("E") && youX < SIZE - 1) youX++;
            if (direction.equals("W") && youX > 0) youX--;

            if (sea[youX][youY] == ENEMY_SHIP) {
                System.out.println("You've been caught");
                return;
            }
            if (sea[youX][youY] == ICEBERG) {
                System.out.println("You've hit an iceberg");
                return;
            }
            sea[youX][youY] = YOUR_SHIP;

            // The enemy steers one square straight towards you, diagonals included
            sea[enemyX][enemyY] = EMPTY;
            enemyX += Integer.signum(youX - enemyX);
            enemyY += Integer.signum(youY - enemyY);

            if (sea[enemyX][enemyY] == YOUR_SHIP) {
                System.out.println("You've been caught");
                return;
            }
            if (sea[enemyX][enemyY] == ICEBERG) {
                System.out.println("You're safe - he's hit one");
                return;
            }
            sea[enemyX][enemyY] = ENEMY_SHIP;
        }
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same sea.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same sea: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        IcebergGame game = new IcebergGame(Sea.generate(random), new ConsoleInput());
        game.run();
    }
}
```

#### IcebergGame.java

```java
import java.util.Optional;

// The game loop: you move, then the enemy steers towards you.
public class IcebergGame {
    private final Sea sea;
    private final PlayerInput input;

    public IcebergGame(Sea sea, PlayerInput input) {
        this.sea = sea;
        this.input = input;
    }

    public void run() {
        System.out.println("Iceberg");

        GameOutcome outcome = GameOutcome.STILL_SAILING;
        while (outcome == GameOutcome.STILL_SAILING) {
            System.out.println();
            System.out.print(sea.draw());

            Optional<Direction> direction = input.askForDirection("Direction (N,S,E,W)?");
            if (direction.isEmpty()) return; // No more input: give up quietly

            outcome = sea.moveYou(direction.get());
            if (outcome == GameOutcome.STILL_SAILING)
                outcome = sea.moveEnemy();
        }

        System.out.println(describe(outcome));
    }

    private static String describe(GameOutcome outcome) {
        return switch (outcome) {
            case CAUGHT -> "You've been caught";
            case HIT_ICEBERG -> "You've hit an iceberg";
            case ENEMY_HIT_ICEBERG -> "You're safe - he's hit one";
            case STILL_SAILING -> "";
        };
    }
}
```

#### Sea.java

```java
import java.util.HashSet;
import java.util.Random;
import java.util.Set;

// The 8x8 sea: where the icebergs are, and where the two ships sail.
public class Sea {
    public static final int SIZE = 8;

    private final Set<Position> icebergs;
    private Position you;
    private Position enemy;

    private Sea(Set<Position> icebergs, Position you, Position enemy) {
        this.icebergs = icebergs;
        this.you = you;
        this.enemy = enemy;
    }

    public static Sea generate(Random random) {
        // 4 to 11 icebergs (two can land on the same square)
        Set<Position> icebergs = new HashSet<>();
        int count = random.nextInt(4, 12);
        for (int i = 0; i < count; i++)
            icebergs.add(Position.randomSquare(random, SIZE));

        Position enemy = freeSquare(random, icebergs, null);
        Position you = freeSquare(random, icebergs, enemy);
        return new Sea(icebergs, you, enemy);
    }

    private static Position freeSquare(Random random, Set<Position> icebergs, Position taken) {
        while (true) {
            Position square = Position.randomSquare(random, SIZE);
            if (!icebergs.contains(square) && !square.equals(taken))
                return square;
        }
    }

    public GameOutcome moveYou(Direction direction) {
        you = you.step(direction, SIZE);

        if (you.equals(enemy)) return GameOutcome.CAUGHT;
        if (icebergs.contains(you)) return GameOutcome.HIT_ICEBERG;
        return GameOutcome.STILL_SAILING;
    }

    public GameOutcome moveEnemy() {
        // The enemy steers one square straight towards you, diagonals included
        enemy = enemy.stepTowards(you);

        if (enemy.equals(you)) return GameOutcome.CAUGHT;
        if (icebergs.contains(enemy)) return GameOutcome.ENEMY_HIT_ICEBERG;
        return GameOutcome.STILL_SAILING;
    }

    public String draw() {
        StringBuilder picture = new StringBuilder();
        for (int y = 0; y < SIZE; y++) {
            for (int x = 0; x < SIZE; x++)
                picture.append(symbolAt(new Position(x, y))).append(' ');
            picture.append(System.lineSeparator());
        }
        return picture.toString();
    }

    private char symbolAt(Position square) {
        if (square.equals(you)) return 'Y';
        if (square.equals(enemy)) return 'Z';
        if (icebergs.contains(square)) return '*';
        return '.';
    }
}
```

#### Position.java

```java
import java.util.Random;

// A square on the sea. Records compare by value, so two positions
// with the same x and y are equal.
public record Position(int x, int y) {

    public static Position randomSquare(Random random, int size) {
        return new Position(random.nextInt(size), random.nextInt(size));
    }

    // Steering into the edge of the map means you stay put
    public Position step(Direction direction, int size) {
        return switch (direction) {
            case NORTH -> y > 0 ? new Position(x, y - 1) : this;
            case SOUTH -> y < size - 1 ? new Position(x, y + 1) : this;
            case WEST -> x > 0 ? new Position(x - 1, y) : this;
            case EAST -> x < size - 1 ? new Position(x + 1, y) : this;
            case STAY -> this;
        };
    }

    public Position stepTowards(Position target) {
        return new Position(x + Integer.signum(target.x - x), y + Integer.signum(target.y - y));
    }
}
```

#### Direction.java

```java
public enum Direction {
    NORTH,
    SOUTH,
    EAST,
    WEST,
    STAY // Anything else than N, S, E or W
}
```

#### GameOutcome.java

```java
public enum GameOutcome {
    STILL_SAILING,
    CAUGHT,
    HIT_ICEBERG,
    ENEMY_HIT_ICEBERG
}
```

#### PlayerInput.java

```java
import java.util.Optional;

// The game only needs "which way?". Where the answer comes from
// (keyboard, test, a seasick robot) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    Optional<Direction> askForDirection(String question);
}
```

#### ConsoleInput.java

```java
import java.util.Optional;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public Optional<Direction> askForDirection(String question) {
        System.out.print(question + " ");

        if (!scanner.hasNextLine())
            return Optional.empty();

        return Optional.of(switch (scanner.nextLine().trim().toUpperCase()) {
            case "N" -> Direction.NORTH;
            case "S" -> Direction.SOUTH;
            case "E" -> Direction.EAST;
            case "W" -> Direction.WEST;
            default -> Direction.STAY;
        });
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
#include <random>

using namespace std;

const int SIZE = 8;
const char EMPTY = '\0';
const char ICEBERG = '*';
const char ENEMY_SHIP = 'Z';
const char YOUR_SHIP = 'Y';

int sign(int n) { return (n > 0) - (n < 0); }

int main() {
    mt19937 rng(random_device{}());
    uniform_int_distribution<int> square(0, SIZE - 1);
    uniform_int_distribution<int> icebergCount(4, 11);
    char sea[SIZE][SIZE] = {};  // sea[x][y]

    cout << "Iceberg" << endl;

    // 4 to 11 icebergs (two can land on the same square)
    int icebergs = icebergCount(rng);
    for (int i = 0; i < icebergs; i++)
        sea[square(rng)][square(rng)] = ICEBERG;

    int enemyX, enemyY;
    do {
        enemyX = square(rng);
        enemyY = square(rng);
    } while (sea[enemyX][enemyY] != EMPTY);
    sea[enemyX][enemyY] = ENEMY_SHIP;

    int youX, youY;
    do {
        youX = square(rng);
        youY = square(rng);
    } while (sea[youX][youY] != EMPTY);
    sea[youX][youY] = YOUR_SHIP;

    while (true) {
        cout << endl;
        for (int y = 0; y < SIZE; y++) {
            for (int x = 0; x < SIZE; x++)
                cout << (sea[x][y] == EMPTY ? '.' : sea[x][y]) << ' ';
            cout << endl;
        }

        sea[youX][youY] = EMPTY;

        cout << "Direction (N,S,E,W)? ";
        string direction;
        if (!getline(cin, direction)) return 0; // No more input: give up quietly

        // Anything else than N, S, E or W means you stay where you are
        for (char& c : direction) c = toupper(static_cast<unsigned char>(c));
        if (direction == "S" && youY < SIZE - 1) youY++;
        if (direction == "N" && youY > 0) youY--;
        if (direction == "E" && youX < SIZE - 1) youX++;
        if (direction == "W" && youX > 0) youX--;

        if (sea[youX][youY] == ENEMY_SHIP) {
            cout << "You've been caught" << endl;
            return 0;
        }
        if (sea[youX][youY] == ICEBERG) {
            cout << "You've hit an iceberg" << endl;
            return 0;
        }
        sea[youX][youY] = YOUR_SHIP;

        // The enemy steers one square straight towards you, diagonals included
        sea[enemyX][enemyY] = EMPTY;
        enemyX += sign(youX - enemyX);
        enemyY += sign(youY - enemyY);

        if (sea[enemyX][enemyY] == YOUR_SHIP) {
            cout << "You've been caught" << endl;
            return 0;
        }
        if (sea[enemyX][enemyY] == ICEBERG) {
            cout << "You're safe - he's hit one" << endl;
            return 0;
        }
        sea[enemyX][enemyY] = ENEMY_SHIP;
    }
}
```

</details>

## Explanation

- **Objective**: Lure the enemy ship into an iceberg without hitting one yourself.
- **Gameplay**: You move one square north, south, east or west. Then the enemy steers one square straight towards you, diagonals included. It never steers around icebergs.
- **Win Condition**: The enemy hits an iceberg.
- **Story vs. program**: The story says the enemy can only detect you when you stop moving. The original program never did that: the enemy steers towards you every turn, even if you type an invalid direction and stay put. The conversions follow the program, not the story.

## Challenges

1. **Increase Difficulty**:

   - Add more icebergs to the grid.
   - Let the enemy move two squares every other turn.

2. **Add Features**:

   - Introduce power-ups or safe zones.
   - Add multiple enemy ships with varied movement patterns.

3. **Customize**:
   - Change the grid size for more strategic gameplay.
   - Introduce a dynamic grid where obstacles appear or move each turn.

## Book Information

- **Title**: _Computer Battlegames_
- **Publisher**: Usborne Publishing

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Battlegames](./).
