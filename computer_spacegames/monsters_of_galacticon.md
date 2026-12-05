# Monsters of Galacticon

**Book**: _[Computer Spacegames](https://drive.google.com/file/d/0Bxv0SsvibDMTNlMwTi1PTlVxc2M/view?resourcekey=0-kaU6eyAmIVhT3_H8RkHfHA)_  

**Author**: [Usborne Publishing](https://usborne.com/)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

Landing on Galacticon was easy, but no one warned you that some of the nastiest monsters in the known Universe are to be found there.

As each monster threatens, you must choose one of your weapons – a ray gun, a trypton blaster, or a sword laser – to use against it. Can you make the right choices? If so, you may live to conquer Galacticon.

## Pseudocode

```plaintext
START
   SET group to 5
   PUT the four monster names in a list and SHUFFLE it
   REPEAT 8 times
      CLEAR screen
      PICK a random monster from the list (its place 1-4 matters)
      PRINT "MONSTER COMING..." and "IT'S A" name
      ASK for a weapon: R=1, S=2, T=3
      W = weapon + place, wrapped back into 1-3
      IF W = 2 THEN PRINT "YOU'VE KILLED IT"
      IF W = 3 THEN
         PRINT "NO EFFECT"
         4 times out of 10: PRINT "YOU ANGERED THE ... AND IT KILLED ONE OF YOUR GROUP", group - 1
      IF W = 1 THEN PRINT "NO USE. IT'S EATEN ONE OF YOUR GROUP", group - 1
      IF group < 1 THEN PRINT "YOU'RE ALL DEAD" and STOP
      WAIT a moment
   END REPEAT
   PRINT "YOU HAVE SURVIVED TO CONQUER GALACTICON"
END
```

## Flowchart

```mermaid
flowchart TD
    Start[Start] --> Init["Group = 5, shuffle the four monster names"]
    Init --> Turn{"8 turns done?"}
    Turn -->|No| Monster["Clear screen, pick a random monster"]
    Monster --> Ask["Ask for weapon R, S or T"]
    Ask --> Calc["W = weapon + place, wrapped into 1-3"]
    Calc --> Which{"W?"}
    Which -->|2| Killed["YOU'VE KILLED IT"]
    Which -->|3| NoEffect["NO EFFECT"]
    Which -->|1| Eaten["NO USE. IT'S EATEN ONE OF YOUR GROUP, group - 1"]
    NoEffect --> Angry{"Random 0.4 or less?"}
    Angry -->|Yes| Angered["YOU ANGERED IT, group - 1"]
    Angry -->|No| Turn
    Eaten --> Alive{"Group left?"}
    Angered --> Alive
    Alive -->|Yes| Turn
    Alive -->|No| Dead["YOU'RE ALL DEAD"]
    Killed --> Turn
    Turn -->|Yes| Win["YOU HAVE SURVIVED TO CONQUER GALACTICON"]
    Dead --> End[End]
    Win --> End
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 PRINT "MONSTERS OF GALACTICON"
20 DIM M$(4)
30 LET N=4
40 LET M=5
50 LET M$(1)="SULFACIDOR"
60 LET M$(2)="FLAMGONDAR"
70 LET M$(3)="BALNOLOTIN"
80 LET M$(4)="GOLANDOR"
90 FOR I=1 TO N
100 LET A=INT(RND*N+1)
110 LET B=INT(RND*N+1)
120 LET T$=M$(A)
130 LET M$(A)=M$(B)
140 LET M$(B)=T$
150 NEXT I
160 FOR T=1 TO 8
170 CLS
180 LET R=INT(RND*N+1)
190 PRINT "MONSTER COMING..."
200 PRINT "IT'S A ";M$(R)
210 PRINT "WHICH WEAPON ? (R,S OR T) "
220 INPUT R$
230 LET W=CODE(R$)-54+R
240 LET W=W-3*(W>3)-3*(W>6)
250 IF W=2 THEN GOTO 300
260 IF W=3 THEN GOTO 320
270 PRINT "NO USE. IT'S EATEN ONE"
280 PRINT "OF YOUR GROUP"
290 GOTO 360
300 PRINT "YOU'VE KILLED IT"
310 GOTO 380
320 PRINT "NO EFFECT"
330 IF RND>.4 THEN GOTO 380
340 PRINT "YOU ANGERED THE ";M$(R);"AND IT"
350 PRINT "KILLED ONE OF YOUR GROUP"
360 LET M=M-1
370 IF M<1 THEN GOTO 440
380 FOR I=1 TO 20
390 NEXT I
400 NEXT T
410 PRINT "YOU HAVE SURVIVED TO"
420 PRINT "CONQUER GALACTICON"
430 STOP
440 PRINT "YOU'RE ALL DEAD"
450 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
class MonstersOfGalacticon
{
    static void Main()
    {
        Random rnd = new Random();
        string[] monsters = { "SULFACIDOR", "FLAMGONDAR", "BALNOLOTIN", "GOLANDOR" };
        int group = 5;

        Console.WriteLine("MONSTERS OF GALACTICON");

        // Shuffle the names, so each game has different weak spots
        for (int i = 0; i < monsters.Length; i++)
        {
            int a = rnd.Next(monsters.Length);
            int b = rnd.Next(monsters.Length);
            (monsters[a], monsters[b]) = (monsters[b], monsters[a]);
        }

        for (int turn = 1; turn <= 8; turn++)
        {
            Console.Write("\u001b[H\u001b[J"); // Clear screen
            int r = rnd.Next(1, monsters.Length + 1);
            Console.WriteLine("MONSTER COMING...");
            Console.WriteLine($"IT'S A {monsters[r - 1]}");

            int? weapon = AskForWeapon();
            if (weapon is null) return; // No more input: give up quietly

            // The book's trick: weapon (1-3) plus monster (1-4), wrapped back into 1-3
            int w = weapon.Value + r;
            w = w - 3 * (w > 3 ? 1 : 0) - 3 * (w > 6 ? 1 : 0);

            if (w == 2)
            {
                Console.WriteLine("YOU'VE KILLED IT");
            }
            else if (w == 3)
            {
                Console.WriteLine("NO EFFECT");
                if (rnd.NextDouble() <= 0.4)
                {
                    Console.WriteLine($"YOU ANGERED THE {monsters[r - 1]} AND IT");
                    Console.WriteLine("KILLED ONE OF YOUR GROUP");
                    group--;
                }
            }
            else
            {
                Console.WriteLine("NO USE. IT'S EATEN ONE");
                Console.WriteLine("OF YOUR GROUP");
                group--;
            }

            if (group < 1)
            {
                Console.WriteLine("YOU'RE ALL DEAD");
                return;
            }

            Thread.Sleep(1500); // Time to read the message
        }

        Console.WriteLine("YOU HAVE SURVIVED TO");
        Console.WriteLine("CONQUER GALACTICON");
    }

    // R, S or T gives 1, 2 or 3. Anything else: ask again.
    static int? AskForWeapon()
    {
        while (true)
        {
            Console.WriteLine("WHICH WEAPON ? (R,S OR T)");
            string? line = Console.ReadLine();
            if (line is null) return null;

            int index = "RST".IndexOf(line.Trim().ToUpper());
            if (line.Trim().Length == 1 && index >= 0) return index + 1;
        }
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. The `Bestiary` shuffles the monsters, each `Monster` knows its place in the line-up and what a `Weapon` does to it, and `GalacticonGame` counts your group. The weapons get their names from the story: R is the ray gun, S the trypton blaster and T the sword laser. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same monsters.

#### Program.cs

```csharp
// Pick a seed to replay the same monsters: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new GalacticonGame(new Bestiary(random), new ConsoleInput(), random);
game.Run();
```

#### GalacticonGame.cs

```csharp
// The game loop: eight monsters, five people, one weapon at a time.
public class GalacticonGame(Bestiary bestiary, IPlayerInput input, Random random)
{
    private const int Turns = 8;
    private const double ChanceToAngerIt = 0.4;

    private int group = 5;

    public void Run()
    {
        Console.WriteLine("MONSTERS OF GALACTICON");

        for (int turn = 1; turn <= Turns; turn++)
        {
            Console.Write("\u001b[H\u001b[J"); // Clear screen
            Monster monster = bestiary.NextMonster();
            Console.WriteLine("MONSTER COMING...");
            Console.WriteLine($"IT'S A {monster.Name}");

            Weapon? weapon = input.AskForWeapon();
            if (weapon is null) return; // No more input: give up quietly

            Fight(monster, weapon.Value);

            if (group < 1)
            {
                Console.WriteLine("YOU'RE ALL DEAD");
                return;
            }

            Thread.Sleep(1500); // Time to read the message
        }

        Console.WriteLine("YOU HAVE SURVIVED TO");
        Console.WriteLine("CONQUER GALACTICON");
    }

    private void Fight(Monster monster, Weapon weapon)
    {
        switch (monster.Face(weapon))
        {
            case Outcome.Killed:
                Console.WriteLine("YOU'VE KILLED IT");
                break;

            case Outcome.NoEffect:
                Console.WriteLine("NO EFFECT");
                if (random.NextDouble() <= ChanceToAngerIt)
                {
                    Console.WriteLine($"YOU ANGERED THE {monster.Name} AND IT");
                    Console.WriteLine("KILLED ONE OF YOUR GROUP");
                    group--;
                }
                break;

            case Outcome.Eaten:
                Console.WriteLine("NO USE. IT'S EATEN ONE");
                Console.WriteLine("OF YOUR GROUP");
                group--;
                break;
        }
    }
}
```

#### Bestiary.cs

```csharp
// The four monsters of Galacticon, shuffled so their weak spots change every game.
public class Bestiary
{
    private readonly Random random;
    private readonly Monster[] monsters;

    public Bestiary(Random random)
    {
        this.random = random;

        string[] names = { "SULFACIDOR", "FLAMGONDAR", "BALNOLOTIN", "GOLANDOR" };
        for (int i = 0; i < names.Length; i++)
        {
            int a = random.Next(names.Length);
            int b = random.Next(names.Length);
            (names[a], names[b]) = (names[b], names[a]);
        }

        // A monster's place in the line-up decides which weapon kills it
        monsters = names.Select((name, index) => new Monster(name, index + 1)).ToArray();
    }

    public Monster NextMonster() => monsters[random.Next(monsters.Length)];
}
```

#### Monster.cs

```csharp
public record Monster(string Name, int Place)
{
    // The book's trick: weapon (1-3) plus place (1-4), wrapped back into 1-3.
    // 2 kills it, 3 does nothing, 1 gets someone eaten.
    public Outcome Face(Weapon weapon)
    {
        int w = (int)weapon + Place;
        if (w > 3) w -= 3;
        if (w > 3) w -= 3;

        return w switch
        {
            2 => Outcome.Killed,
            3 => Outcome.NoEffect,
            _ => Outcome.Eaten,
        };
    }
}
```

#### Weapon.cs

```csharp
// The three weapons from the story, on the keys R, S and T.
public enum Weapon
{
    RayGun = 1,          // R
    TryptonBlaster = 2,  // S
    SwordLaser = 3,      // T
}
```

#### Outcome.cs

```csharp
public enum Outcome
{
    Killed,
    NoEffect,
    Eaten,
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "which weapon?".
// Where the answer comes from is somebody else's problem.
public interface IPlayerInput
{
    // Null when there is no more input
    Weapon? AskForWeapon();
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public Weapon? AskForWeapon()
    {
        while (true)
        {
            Console.WriteLine("WHICH WEAPON ? (R,S OR T)");
            string? line = Console.ReadLine();
            if (line is null) return null;

            switch (line.Trim().ToUpper())
            {
                case "R": return Weapon.RayGun;
                case "S": return Weapon.TryptonBlaster;
                case "T": return Weapon.SwordLaser;
            }
        }
    }
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import random
import time


def ask_for_weapon():
    """R, S or T gives 1, 2 or 3. Anything else: ask again."""
    while True:
        print("WHICH WEAPON ? (R,S OR T)", flush=True)
        try:
            line = input().strip().upper()
        except EOFError:
            return None
        if len(line) == 1 and line in "RST":
            return "RST".index(line) + 1


def main():
    monsters = ["SULFACIDOR", "FLAMGONDAR", "BALNOLOTIN", "GOLANDOR"]
    group = 5

    print("MONSTERS OF GALACTICON")

    # Shuffle the names, so each game has different weak spots
    for _ in range(len(monsters)):
        a = random.randrange(len(monsters))
        b = random.randrange(len(monsters))
        monsters[a], monsters[b] = monsters[b], monsters[a]

    for _ in range(8):
        print("\033[H\033[J", end="")  # Clear screen
        r = random.randint(1, len(monsters))
        print("MONSTER COMING...")
        print(f"IT'S A {monsters[r - 1]}")

        weapon = ask_for_weapon()
        if weapon is None:
            return  # No more input: give up quietly

        # The book's trick: weapon (1-3) plus monster (1-4), wrapped back into 1-3
        w = weapon + r
        w = w - 3 * (w > 3) - 3 * (w > 6)

        if w == 2:
            print("YOU'VE KILLED IT")
        elif w == 3:
            print("NO EFFECT")
            if random.random() <= 0.4:
                print(f"YOU ANGERED THE {monsters[r - 1]} AND IT")
                print("KILLED ONE OF YOUR GROUP")
                group -= 1
        else:
            print("NO USE. IT'S EATEN ONE")
            print("OF YOUR GROUP")
            group -= 1

        if group < 1:
            print("YOU'RE ALL DEAD")
            return

        time.sleep(1.5)  # Time to read the message

    print("YOU HAVE SURVIVED TO")
    print("CONQUER GALACTICON")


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

public class MonstersOfGalacticon {
    private static final BufferedReader IN = new BufferedReader(new InputStreamReader(System.in));

    public static void main(String[] args) throws IOException, InterruptedException {
        Random rnd = new Random();
        String[] monsters = { "SULFACIDOR", "FLAMGONDAR", "BALNOLOTIN", "GOLANDOR" };
        int group = 5;

        System.out.println("MONSTERS OF GALACTICON");

        // Shuffle the names, so each game has different weak spots
        for (int i = 0; i < monsters.length; i++) {
            int a = rnd.nextInt(monsters.length);
            int b = rnd.nextInt(monsters.length);
            String temp = monsters[a];
            monsters[a] = monsters[b];
            monsters[b] = temp;
        }

        for (int turn = 1; turn <= 8; turn++) {
            System.out.print("\033[H\033[J"); // Clear screen
            int r = rnd.nextInt(monsters.length) + 1;
            System.out.println("MONSTER COMING...");
            System.out.println("IT'S A " + monsters[r - 1]);

            int weapon = askForWeapon();
            if (weapon == 0) return; // No more input: give up quietly

            // The book's trick: weapon (1-3) plus monster (1-4), wrapped back into 1-3
            int w = weapon + r;
            w = w - 3 * (w > 3 ? 1 : 0) - 3 * (w > 6 ? 1 : 0);

            if (w == 2) {
                System.out.println("YOU'VE KILLED IT");
            } else if (w == 3) {
                System.out.println("NO EFFECT");
                if (rnd.nextDouble() <= 0.4) {
                    System.out.println("YOU ANGERED THE " + monsters[r - 1] + " AND IT");
                    System.out.println("KILLED ONE OF YOUR GROUP");
                    group--;
                }
            } else {
                System.out.println("NO USE. IT'S EATEN ONE");
                System.out.println("OF YOUR GROUP");
                group--;
            }

            if (group < 1) {
                System.out.println("YOU'RE ALL DEAD");
                return;
            }

            Thread.sleep(1500); // Time to read the message
        }

        System.out.println("YOU HAVE SURVIVED TO");
        System.out.println("CONQUER GALACTICON");
    }

    // R, S or T gives 1, 2 or 3; 0 means no more input. Anything else: ask again.
    private static int askForWeapon() throws IOException {
        while (true) {
            System.out.println("WHICH WEAPON ? (R,S OR T)");
            String line = IN.readLine();
            if (line == null) return 0;

            String key = line.trim().toUpperCase();
            if (key.length() == 1 && "RST".contains(key)) return "RST".indexOf(key) + 1;
        }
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
    public static void main(String[] args) throws InterruptedException {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        GalacticonGame game = new GalacticonGame(new Bestiary(random), new ConsoleInput(), random);
        game.run();
    }
}
```

#### GalacticonGame.java

```java
import java.util.Optional;
import java.util.Random;

// The game loop: eight monsters, five people, one weapon at a time.
public class GalacticonGame {
    private static final int TURNS = 8;
    private static final double CHANCE_TO_ANGER_IT = 0.4;

    private final Bestiary bestiary;
    private final PlayerInput input;
    private final Random random;
    private int group = 5;

    public GalacticonGame(Bestiary bestiary, PlayerInput input, Random random) {
        this.bestiary = bestiary;
        this.input = input;
        this.random = random;
    }

    public void run() throws InterruptedException {
        System.out.println("MONSTERS OF GALACTICON");

        for (int turn = 1; turn <= TURNS; turn++) {
            System.out.print("\033[H\033[J"); // Clear screen
            Monster monster = bestiary.nextMonster();
            System.out.println("MONSTER COMING...");
            System.out.println("IT'S A " + monster.name());

            Optional<Weapon> weapon = input.askForWeapon();
            if (weapon.isEmpty()) return; // No more input: give up quietly

            fight(monster, weapon.get());

            if (group < 1) {
                System.out.println("YOU'RE ALL DEAD");
                return;
            }

            Thread.sleep(1500); // Time to read the message
        }

        System.out.println("YOU HAVE SURVIVED TO");
        System.out.println("CONQUER GALACTICON");
    }

    private void fight(Monster monster, Weapon weapon) {
        switch (monster.face(weapon)) {
            case KILLED -> System.out.println("YOU'VE KILLED IT");
            case NO_EFFECT -> {
                System.out.println("NO EFFECT");
                if (random.nextDouble() <= CHANCE_TO_ANGER_IT) {
                    System.out.println("YOU ANGERED THE " + monster.name() + " AND IT");
                    System.out.println("KILLED ONE OF YOUR GROUP");
                    group--;
                }
            }
            case EATEN -> {
                System.out.println("NO USE. IT'S EATEN ONE");
                System.out.println("OF YOUR GROUP");
                group--;
            }
        }
    }
}
```

#### Bestiary.java

```java
import java.util.Random;

// The four monsters of Galacticon, shuffled so their weak spots change every game.
public class Bestiary {
    private final Random random;
    private final Monster[] monsters;

    public Bestiary(Random random) {
        this.random = random;

        String[] names = { "SULFACIDOR", "FLAMGONDAR", "BALNOLOTIN", "GOLANDOR" };
        for (int i = 0; i < names.length; i++) {
            int a = random.nextInt(names.length);
            int b = random.nextInt(names.length);
            String temp = names[a];
            names[a] = names[b];
            names[b] = temp;
        }

        // A monster's place in the line-up decides which weapon kills it
        monsters = new Monster[names.length];
        for (int i = 0; i < names.length; i++) {
            monsters[i] = new Monster(names[i], i + 1);
        }
    }

    public Monster nextMonster() {
        return monsters[random.nextInt(monsters.length)];
    }
}
```

#### Monster.java

```java
public record Monster(String name, int place) {
    // The book's trick: weapon (1-3) plus place (1-4), wrapped back into 1-3.
    // 2 kills it, 3 does nothing, 1 gets someone eaten.
    public Outcome face(Weapon weapon) {
        int w = weapon.number() + place;
        if (w > 3) w -= 3;
        if (w > 3) w -= 3;

        return switch (w) {
            case 2 -> Outcome.KILLED;
            case 3 -> Outcome.NO_EFFECT;
            default -> Outcome.EATEN;
        };
    }
}
```

#### Weapon.java

```java
// The three weapons from the story, on the keys R, S and T.
public enum Weapon {
    RAY_GUN(1),          // R
    TRYPTON_BLASTER(2),  // S
    SWORD_LASER(3);      // T

    private final int number;

    Weapon(int number) {
        this.number = number;
    }

    public int number() {
        return number;
    }
}
```

#### Outcome.java

```java
public enum Outcome {
    KILLED,
    NO_EFFECT,
    EATEN
}
```

#### PlayerInput.java

```java
import java.util.Optional;

// The game only needs "which weapon?".
// Where the answer comes from is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    Optional<Weapon> askForWeapon();
}
```

#### ConsoleInput.java

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.Optional;

public class ConsoleInput implements PlayerInput {
    private final BufferedReader reader = new BufferedReader(new InputStreamReader(System.in));

    @Override
    public Optional<Weapon> askForWeapon() {
        while (true) {
            System.out.println("WHICH WEAPON ? (R,S OR T)");
            String line;
            try {
                line = reader.readLine();
            } catch (IOException e) {
                line = null; // Treat a broken input like no more input
            }
            if (line == null) return Optional.empty();

            switch (line.trim().toUpperCase()) {
                case "R": return Optional.of(Weapon.RAY_GUN);
                case "S": return Optional.of(Weapon.TRYPTON_BLASTER);
                case "T": return Optional.of(Weapon.SWORD_LASER);
                default: break; // Anything else: ask again
            }
        }
    }
}
```

</details>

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

using namespace std;

// R, S or T gives 1, 2 or 3; 0 means no more input. Anything else: ask again.
int askForWeapon() {
    const string keys = "RST";
    string line;
    while (true) {
        cout << "WHICH WEAPON ? (R,S OR T)" << endl;
        if (!getline(cin, line)) return 0;

        line.erase(remove_if(line.begin(), line.end(), [](unsigned char c) { return isspace(c); }), line.end());
        if (line.size() == 1) {
            size_t index = keys.find(static_cast<char>(toupper(static_cast<unsigned char>(line[0]))));
            if (index != string::npos) return static_cast<int>(index) + 1;
        }
    }
}

int main() {
    mt19937 rng(random_device{}());
    uniform_int_distribution<int> pick(0, 3);
    uniform_real_distribution<double> chance(0.0, 1.0);
    string monsters[] = { "SULFACIDOR", "FLAMGONDAR", "BALNOLOTIN", "GOLANDOR" };
    int group = 5;

    cout << "MONSTERS OF GALACTICON" << endl;

    // Shuffle the names, so each game has different weak spots
    for (int i = 0; i < 4; i++) {
        swap(monsters[pick(rng)], monsters[pick(rng)]);
    }

    for (int turn = 1; turn <= 8; turn++) {
        cout << "\033[H\033[J"; // Clear screen
        int r = pick(rng) + 1;
        cout << "MONSTER COMING..." << endl;
        cout << "IT'S A " << monsters[r - 1] << endl;

        int weapon = askForWeapon();
        if (weapon == 0) return 0; // No more input: give up quietly

        // The book's trick: weapon (1-3) plus monster (1-4), wrapped back into 1-3
        int w = weapon + r;
        w = w - 3 * (w > 3 ? 1 : 0) - 3 * (w > 6 ? 1 : 0);

        if (w == 2) {
            cout << "YOU'VE KILLED IT" << endl;
        } else if (w == 3) {
            cout << "NO EFFECT" << endl;
            if (chance(rng) <= 0.4) {
                cout << "YOU ANGERED THE " << monsters[r - 1] << " AND IT" << endl;
                cout << "KILLED ONE OF YOUR GROUP" << endl;
                group--;
            }
        } else {
            cout << "NO USE. IT'S EATEN ONE" << endl;
            cout << "OF YOUR GROUP" << endl;
            group--;
        }

        if (group < 1) {
            cout << "YOU'RE ALL DEAD" << endl;
            return 0;
        }

        this_thread::sleep_for(chrono::milliseconds(1500)); // Time to read the message
    }

    cout << "YOU HAVE SURVIVED TO" << endl;
    cout << "CONQUER GALACTICON" << endl;
    return 0;
}
```

</details>

## Explanation

In Monsters of Galacticon you meet eight monsters, one at a time, and pick a weapon for each: R, S or T. Your group starts with five people.

The trick is in lines 230 and 240. The weapon (1, 2 or 3) is added to the monster's place in the list (1 to 4), and the sum is wrapped back into 1 to 3. A 2 kills the monster, a 3 has no effect (and four times out of ten the angry monster kills one of your group), and a 1 means it eats one of your group. Because the names are shuffled at the start, each monster has a different weak spot every game, so you have to learn as you go.

The book prints "YOU ANGERED THE ";M$(R);"AND IT" without a space before AND, so the name and the word run together. The modern versions add the space. They also ask again if you type something other than R, S or T, where the ZX81 would have counted it as a wrong weapon.

## Challenges

1. **Weapon Effectiveness**: Adjust the effectiveness calculation for more variability.
2. **Group Size**: Start with fewer group members for increased difficulty.
3. **More Monsters**: Add more monsters to the array to increase variety.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spacegames](./).
