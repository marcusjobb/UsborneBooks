# Space Rescue

**Book**: _[Computer Spacegames](https://drive.google.com/file/d/0Bxv0SsvibDMTNlMwTi1PTlVxc2M/view?resourcekey=0-kaU6eyAmIVhT3_H8RkHfHA)_  

**Author**: [Usborne Publishing](https://usborne.com/)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

You must make an urgent trip across the spiral arm of the Galaxy to a developing planet in need of medical supplies. The trip involves such huge distances that for most of it you will be in a deep sleep. Before this, you must program the ship for the journey. The computer will ask how much energy you want to allocate to the engines, life support systems, and shields, and then put you to sleep.

When you wake up, the computer will give you a report on what happened during the trip. If all went well, you will be orbiting the planet. You must now allocate your remaining energy to the landing boosters and shields to make a good landing on the planet.

If you accomplish the mission safely, you stand a good chance of being promoted to Space Admiral. Good luck!

## Pseudocode

```plaintext
START
  DISPLAY "SPACE RESCUE"
  ASK "Do you want instructions?"
  IF answer starts with Y THEN SHOW instructions and WAIT for Enter

  D = random distance 101 to 900
  E = random energy 401 to 800
  T = time limit, D / SQR(E / 5) rounded
  DISPLAY D, E, T

  REPEAT
    ASK energy to engines P, life support L and shields S
  UNTIL P + L + S <= E

  X = E - P - L - S              (surplus for the landing)
  V = INT(SQR(P))                (velocity)
  DISPLAY V
  IF V > 0 THEN DISPLAY ETA = INT(D / V)

  REPEAT 6 to 10 times
    WITH 50 % chance, pick one event:
      ASTEROID STORM: S = S - (21 to 60)
      COMPUTER BREAKDOWN: D = D + (1 to 20)
      ENGINE TROUBLE: V = V - 0.5
      X-RAY DAMAGE: L = L - (21 to 60)
    PAUSE a moment
  END REPEAT

  IF V > 0 THEN DISPLAY "ARRIVED IN" T1 = INT(D / V) "DAYS"
  IF S < 0 THEN DISPLAY "YOU WERE BLOWN UP"
  IF L <= 0 THEN DISPLAY "YOU'RE DEAD"
  IF V <= 0 THEN DISPLAY "ENGINES ARE NON-FUNCTIONAL"
  ELSE IF T1 > T THEN DISPLAY "YOU TOOK TOO LONG ABOUT IT"
  IF any of these happened THEN STOP

  G = random gravity 5 to 14, A = random atmosphere 5 to 14
  DISPLAY X, and G and A as LOW (under 8), MEDIUM (under 12) or HIGH

  REPEAT
    ASK energy to boosters B and heat shields S
  UNTIL B + S <= X

  IF B < G * 10 THEN DISPLAY "YOU MADE A NEW CRATER"
  ELSE IF S < A * 10 THEN DISPLAY "YOU MADE A WONDERFUL SHOOTING STAR"
  ELSE
    DISPLAY "YOU LANDED SUCCESSFULLY - WELL DONE"
    IF X - S - B <= 25 THEN DISPLAY "... NOT ENOUGH ENERGY TO OPEN THE DOOR"
END
```

## Flowchart

```mermaid
flowchart TD
    Start(["Start"]) --> Ask{"Instructions?"}
    Ask -->|Yes| Instr["Show instructions, wait for Enter"]
    Ask -->|No| Setup["D = 101-900, E = 401-800, T = time limit"]
    Instr --> Setup
    Setup --> Alloc[/"Energy to engines P, life support L, shields S"/]
    Alloc --> Fits{"P + L + S > E?"}
    Fits -->|Yes| Alloc
    Fits -->|No| Speed["X = surplus, V = INT of SQR P, show ETA"]
    Speed --> Trip["6-10 rounds: 50% chance of storm, breakdown, engine trouble or X-ray damage"]
    Trip --> Report["Arrived in T1 = D / V days"]
    Report --> Ok{"S < 0, L <= 0, V <= 0 or T1 > T?"}
    Ok -->|Yes| Lost(["Mission failed"])
    Ok -->|No| Orbit["Show surplus X, gravity G and atmosphere A"]
    Orbit --> Land[/"Energy to boosters B and heat shields S"/]
    Land --> Enough{"B + S > X?"}
    Enough -->|Yes| Land
    Enough -->|No| Boost{"B < G * 10?"}
    Boost -->|Yes| Crater(["New crater"])
    Boost -->|No| Heat{"S < A * 10?"}
    Heat -->|Yes| Star(["Shooting star"])
    Heat -->|No| Landed(["Landed successfully"])
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 CLS
20 PRINT "SPACE RESCUE"
30 PRINT
40 PRINT "DO YOU WANT INSTRUCTIONS? "
50 INPUT I$
60 IF I$(1)="Y" THEN GOSUB 1000
70 LET D=INT(RND*800+101)
80 LET E=INT(RND*400+401)
90 LET T=INT(D/SQR(E/5)+.5)
100 PRINT "THE PLANET IS ";D;" UNITS AWAY"
110 PRINT "YOU HAVE ";E;" UNITS OF ENERGY"
120 PRINT "AND A TIME LIMIT OF ";T;" DAYS"
130 PRINT
140 PRINT "ENERGY DISTRIBUTION:"
150 PRINT "TO ENGINES?"
160 INPUT P
170 PRINT "TO LIFE SUPPORT?"
180 INPUT L
190 PRINT "TO SHIELDS?"
200 INPUT S
210 IF P+L+S>E THEN GOTO 140
220 LET X=E-P-L-S
230 LET V=INT(SQR(P))
240 LET T1=INT(D/V)
250 CLS
260 PRINT "YOUR VELOCITY IS ";V
270 PRINT "YOU HAVE AN ETA OF ";T1;" DAYS"
280 PRINT
290 FOR I=1 TO INT(RND*5+6)
300 IF RND>.5 THEN GOTO 430
310 GOTO 320+INT(RND*4)*30
320 PRINT "ASTEROID STORM - SHIELDS DAMAGED"
330 LET S=S-20-INT(RND*40+1)
340 GOTO 430
350 PRINT "COMPUTER BREAKDOWN - DELAY IN REPAIRING"
360 LET D=D+INT(RND*20+1)
370 GOTO 430
380 PRINT "ENGINE TROUBLE - MUST SLOW DOWN"
390 LET V=V-.5
400 GOTO 430
410 PRINT "X-RAY DAMAGE - LIFE SUPPORT DAMAGED"
420 LET L=L-20-INT(RND*40+1)
430 FOR J=1 TO 50
440 NEXT J
450 NEXT I
460 LET T1=INT(D/V)
470 CLS
480 PRINT "ARRIVED IN ";T1;" DAYS"
490 IF S<0 THEN PRINT "SHIELDS DESTROYED"
495 IF S<0 THEN PRINT "YOU WERE BLOWN UP"
500 IF L<=0 THEN PRINT "LIFE SUPPORT INACTIVE"
505 IF L<=0 THEN PRINT "YOU'RE DEAD"
510 IF V<=0 THEN PRINT "ENGINES ARE NON-FUNCTIONAL"
520 IF T1>T THEN PRINT "YOU TOOK TOO LONG ABOUT IT"
530 IF S<0 OR L<=0 OR V<=0 OR T1>T THEN STOP
540 LET G=INT(RND*10+5)
550 LET G$="HIGH"
560 IF G<12 THEN LET G$="MEDIUM"
570 IF G<8 THEN LET G$="LOW"
580 LET A=INT(RND*10+5)
590 LET A$="HIGH"
600 IF A<12 THEN LET A$="MEDIUM"
610 IF A<8 THEN LET A$="LOW"
620 PRINT
630 PRINT "YOU ARE NOW ORBITING THE PLANET"
640 PRINT "SURPLUS ENERGY=";X
650 PRINT "GRAVITY IS ";G$
660 PRINT "ATMOSPHERE IS ";A$
670 PRINT
680 PRINT "HOW MUCH ENERGY TO BOOSTERS?"
690 INPUT B
700 PRINT "HOW MUCH ENERGY TO HEAT SHIELDS?"
710 INPUT S
720 IF B+S>X THEN GOTO 680
730 CLS
740 IF B>=G*10 THEN GOTO 770
750 PRINT "YOU MADE A NEW CRATER"
760 GOTO 840
770 IF S>=A*10 THEN GOTO 800
780 PRINT "YOU MADE A WONDERFUL SHOOTING STAR"
790 GOTO 840
800 PRINT "YOU LANDED SUCCESSFULLY - WELL DONE"
810 IF X-S-B>25 THEN GOTO 840
820 PRINT "PITY YOU DON'T HAVE ENOUGH"
830 PRINT "ENERGY TO OPEN THE DOOR"
840 STOP
1000 PRINT
1010 PRINT "YOU ARE ABOUT TO EMBARK ON A"
1020 PRINT "MISSION TO A DISTANT PLANET"
1030 PRINT "IN URGENT NEED OF MEDICAL"
1040 PRINT "SUPPLIES. YOU MUST FIRST READY"
1050 PRINT "YOUR SHIP FOR THE TRIP BY"
1060 PRINT "ALLOCATING SOME OF THE SHIP'S"
1070 PRINT "ENERGY TO THE ENGINES,SHIELDS"
1080 PRINT "AND LIFE-SUPPORT. YOU ARE"
1090 PRINT "THEN PUT TO SLEEP FOR THE MAIN"
1100 PRINT "PART OF THE TRIP, AFTER WHICH"
1110 PRINT "YOU WILL GET A REPORT OF THE"
1120 PRINT "EVENTS ON THE WAY. YOU MUST"
1130 PRINT "THEN LAND ON THE PLANET....."
1140 PRINT "PRESS ANY KEY"
1150 IF INKEY$="" THEN GOTO 1150
1160 CLS
1170 RETURN
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
class SpaceRescue
{
    static void Main()
    {
        var random = new Random();

        Console.WriteLine("SPACE RESCUE");
        Console.WriteLine();
        Console.WriteLine("DO YOU WANT INSTRUCTIONS? ");
        string? answer = Console.ReadLine();
        if (answer is null) return; // No more input: give up quietly
        if (answer.Trim().ToUpper().StartsWith('Y') && !ShowInstructions()) return;

        int distance = random.Next(101, 901);                          // D
        int energy = random.Next(401, 801);                            // E
        int timeLimit = (int)(distance / Math.Sqrt(energy / 5.0) + 0.5); // T

        Console.WriteLine($"THE PLANET IS {distance} UNITS AWAY");
        Console.WriteLine($"YOU HAVE {energy} UNITS OF ENERGY");
        Console.WriteLine($"AND A TIME LIMIT OF {timeLimit} DAYS");
        Console.WriteLine();

        int engines, lifeSupport, shields;   // P, L, S
        do
        {
            Console.WriteLine("ENERGY DISTRIBUTION:");
            int? p = AskForNumber("TO ENGINES?");
            int? l = p is null ? null : AskForNumber("TO LIFE SUPPORT?");
            int? s = l is null ? null : AskForNumber("TO SHIELDS?");
            if (s is null) return;
            (engines, lifeSupport, shields) = (p!.Value, l!.Value, s.Value);
        } while (engines + lifeSupport + shields > energy);

        int surplus = energy - engines - lifeSupport - shields;          // X
        double velocity = (int)Math.Sqrt(engines);                       // V

        Console.WriteLine();
        Console.WriteLine($"YOUR VELOCITY IS {velocity}");
        if (velocity > 0)
            Console.WriteLine($"YOU HAVE AN ETA OF {(int)(distance / velocity)} DAYS");
        Console.WriteLine();

        // You sleep through the trip, and things happen on the way
        int events = random.Next(6, 11);
        for (int i = 0; i < events; i++)
        {
            if (random.NextDouble() <= 0.5)
            {
                switch (random.Next(4))
                {
                    case 0:
                        Console.WriteLine("ASTEROID STORM - SHIELDS DAMAGED");
                        shields -= 20 + random.Next(1, 41);
                        break;
                    case 1:
                        Console.WriteLine("COMPUTER BREAKDOWN - DELAY IN REPAIRING");
                        distance += random.Next(1, 21);
                        break;
                    case 2:
                        Console.WriteLine("ENGINE TROUBLE - MUST SLOW DOWN");
                        velocity -= 0.5;
                        break;
                    case 3:
                        Console.WriteLine("X-RAY DAMAGE - LIFE SUPPORT DAMAGED");
                        lifeSupport -= 20 + random.Next(1, 41);
                        break;
                }
            }
            Thread.Sleep(300);
        }

        Console.WriteLine();
        int daysTaken = velocity > 0 ? (int)(distance / velocity) : int.MaxValue; // T1
        if (velocity > 0) Console.WriteLine($"ARRIVED IN {daysTaken} DAYS");

        if (shields < 0) Console.WriteLine("SHIELDS DESTROYED\nYOU WERE BLOWN UP");
        if (lifeSupport <= 0) Console.WriteLine("LIFE SUPPORT INACTIVE\nYOU'RE DEAD");
        if (velocity <= 0) Console.WriteLine("ENGINES ARE NON-FUNCTIONAL");
        else if (daysTaken > timeLimit) Console.WriteLine("YOU TOOK TOO LONG ABOUT IT");
        if (shields < 0 || lifeSupport <= 0 || velocity <= 0 || daysTaken > timeLimit) return;

        int gravity = random.Next(5, 15);      // G
        int atmosphere = random.Next(5, 15);   // A

        Console.WriteLine();
        Console.WriteLine("YOU ARE NOW ORBITING THE PLANET");
        Console.WriteLine($"SURPLUS ENERGY={surplus}");
        Console.WriteLine($"GRAVITY IS {Level(gravity)}");
        Console.WriteLine($"ATMOSPHERE IS {Level(atmosphere)}");
        Console.WriteLine();

        int boosters, heatShields;   // B, S
        do
        {
            int? b = AskForNumber("HOW MUCH ENERGY TO BOOSTERS?");
            int? h = b is null ? null : AskForNumber("HOW MUCH ENERGY TO HEAT SHIELDS?");
            if (h is null) return;
            (boosters, heatShields) = (b!.Value, h.Value);
        } while (boosters + heatShields > surplus);

        Console.WriteLine();
        if (boosters < gravity * 10)
        {
            Console.WriteLine("YOU MADE A NEW CRATER");
        }
        else if (heatShields < atmosphere * 10)
        {
            Console.WriteLine("YOU MADE A WONDERFUL SHOOTING STAR");
        }
        else
        {
            Console.WriteLine("YOU LANDED SUCCESSFULLY - WELL DONE");
            if (surplus - heatShields - boosters <= 25)
            {
                Console.WriteLine("PITY YOU DON'T HAVE ENOUGH");
                Console.WriteLine("ENERGY TO OPEN THE DOOR");
            }
        }
    }

    static string Level(int value) => value < 8 ? "LOW" : value < 12 ? "MEDIUM" : "HIGH";

    // Returns false when there is no more input
    static bool ShowInstructions()
    {
        Console.WriteLine();
        Console.WriteLine("YOU ARE ABOUT TO EMBARK ON A");
        Console.WriteLine("MISSION TO A DISTANT PLANET");
        Console.WriteLine("IN URGENT NEED OF MEDICAL");
        Console.WriteLine("SUPPLIES. YOU MUST FIRST READY");
        Console.WriteLine("YOUR SHIP FOR THE TRIP BY");
        Console.WriteLine("ALLOCATING SOME OF THE SHIP'S");
        Console.WriteLine("ENERGY TO THE ENGINES,SHIELDS");
        Console.WriteLine("AND LIFE-SUPPORT. YOU ARE");
        Console.WriteLine("THEN PUT TO SLEEP FOR THE MAIN");
        Console.WriteLine("PART OF THE TRIP, AFTER WHICH");
        Console.WriteLine("YOU WILL GET A REPORT OF THE");
        Console.WriteLine("EVENTS ON THE WAY. YOU MUST");
        Console.WriteLine("THEN LAND ON THE PLANET.....");
        Console.WriteLine("PRESS ENTER");
        bool more = Console.ReadLine() is not null;
        Console.WriteLine();
        return more;
    }

    // Asks until the answer is a whole number of 0 or more.
    // Returns null when there is no more input.
    static int? AskForNumber(string question)
    {
        while (true)
        {
            Console.WriteLine(question);
            string? line = Console.ReadLine();
            if (line is null) return null;

            if (int.TryParse(line.Trim(), out int number) && number >= 0)
                return number;
        }
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Ship` keeps track of the energy and the damage, `Planet` knows how far away it is and how hard it is to land on, and `RescueMission` runs the trip from start to landing. The input hides behind `IPlayerInput`, so the mission never has to know about the keyboard.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same mission.

#### Program.cs

```csharp
// Pick a seed to replay the same mission: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var mission = new RescueMission(random, new ConsoleInput());
mission.Run();
```

#### RescueMission.cs

```csharp
public class RescueMission
{
    private readonly Random _random;
    private readonly IPlayerInput _input;

    public RescueMission(Random random, IPlayerInput input)
    {
        _random = random;
        _input = input;
    }

    public MissionOutcome Run()
    {
        Console.WriteLine("SPACE RESCUE");
        Console.WriteLine();
        string? answer = _input.AskForText("DO YOU WANT INSTRUCTIONS? ");
        if (answer is null) return MissionOutcome.GaveUp;
        if (answer.Trim().ToUpper().StartsWith('Y') && !ShowInstructions()) return MissionOutcome.GaveUp;

        var planet = new Planet(_random);
        var ship = new Ship(_random.Next(401, 801));
        int timeLimit = (int)(planet.Distance / Math.Sqrt(ship.Energy / 5.0) + 0.5);

        Console.WriteLine($"THE PLANET IS {planet.Distance} UNITS AWAY");
        Console.WriteLine($"YOU HAVE {ship.Energy} UNITS OF ENERGY");
        Console.WriteLine($"AND A TIME LIMIT OF {timeLimit} DAYS");
        Console.WriteLine();

        if (!PrepareShip(ship)) return MissionOutcome.GaveUp;

        Console.WriteLine();
        Console.WriteLine($"YOUR VELOCITY IS {ship.Velocity}");
        int? eta = ship.DaysToTravel(planet.Distance);
        if (eta is not null) Console.WriteLine($"YOU HAVE AN ETA OF {eta} DAYS");
        Console.WriteLine();

        SleepThroughTrip(ship, planet);

        if (!Arrive(ship, planet, timeLimit)) return MissionOutcome.LostInSpace;
        return Land(ship, planet);
    }

    // Asks until the energy fits in the ship. Returns false when the input runs out.
    private bool PrepareShip(Ship ship)
    {
        while (true)
        {
            Console.WriteLine("ENERGY DISTRIBUTION:");
            int? engines = _input.AskForNumber("TO ENGINES?");
            int? lifeSupport = engines is null ? null : _input.AskForNumber("TO LIFE SUPPORT?");
            int? shields = lifeSupport is null ? null : _input.AskForNumber("TO SHIELDS?");
            if (shields is null) return false;

            if (ship.TryDistribute(engines!.Value, lifeSupport!.Value, shields.Value)) return true;
        }
    }

    // Things happen on the way while you sleep
    private void SleepThroughTrip(Ship ship, Planet planet)
    {
        int events = _random.Next(6, 11);
        for (int i = 0; i < events; i++)
        {
            if (_random.NextDouble() <= 0.5)
            {
                switch (_random.Next(4))
                {
                    case 0:
                        Console.WriteLine("ASTEROID STORM - SHIELDS DAMAGED");
                        ship.DamageShields(20 + _random.Next(1, 41));
                        break;
                    case 1:
                        Console.WriteLine("COMPUTER BREAKDOWN - DELAY IN REPAIRING");
                        planet.MoveAway(_random.Next(1, 21));
                        break;
                    case 2:
                        Console.WriteLine("ENGINE TROUBLE - MUST SLOW DOWN");
                        ship.SlowDown();
                        break;
                    case 3:
                        Console.WriteLine("X-RAY DAMAGE - LIFE SUPPORT DAMAGED");
                        ship.DamageLifeSupport(20 + _random.Next(1, 41));
                        break;
                }
            }
            Thread.Sleep(300);
        }
    }

    // Prints the trip report. Returns true if you made it to the planet.
    private static bool Arrive(Ship ship, Planet planet, int timeLimit)
    {
        Console.WriteLine();
        int? daysTaken = ship.DaysToTravel(planet.Distance);
        if (daysTaken is not null) Console.WriteLine($"ARRIVED IN {daysTaken} DAYS");

        bool tooLate = daysTaken > timeLimit;
        if (ship.ShieldsDestroyed) Console.WriteLine("SHIELDS DESTROYED\nYOU WERE BLOWN UP");
        if (ship.LifeSupportDead) Console.WriteLine("LIFE SUPPORT INACTIVE\nYOU'RE DEAD");
        if (daysTaken is null) Console.WriteLine("ENGINES ARE NON-FUNCTIONAL");
        if (tooLate) Console.WriteLine("YOU TOOK TOO LONG ABOUT IT");

        return !ship.ShieldsDestroyed && !ship.LifeSupportDead && daysTaken is not null && !tooLate;
    }

    private MissionOutcome Land(Ship ship, Planet planet)
    {
        Console.WriteLine();
        Console.WriteLine("YOU ARE NOW ORBITING THE PLANET");
        Console.WriteLine($"SURPLUS ENERGY={ship.Surplus}");
        Console.WriteLine($"GRAVITY IS {Planet.Level(planet.Gravity)}");
        Console.WriteLine($"ATMOSPHERE IS {Planet.Level(planet.Atmosphere)}");
        Console.WriteLine();

        int boosters, heatShields;
        do
        {
            int? b = _input.AskForNumber("HOW MUCH ENERGY TO BOOSTERS?");
            int? h = b is null ? null : _input.AskForNumber("HOW MUCH ENERGY TO HEAT SHIELDS?");
            if (h is null) return MissionOutcome.GaveUp;
            (boosters, heatShields) = (b!.Value, h.Value);
        } while (boosters + heatShields > ship.Surplus);

        Console.WriteLine();
        if (boosters < planet.Gravity * 10)
        {
            Console.WriteLine("YOU MADE A NEW CRATER");
            return MissionOutcome.Crashed;
        }
        if (heatShields < planet.Atmosphere * 10)
        {
            Console.WriteLine("YOU MADE A WONDERFUL SHOOTING STAR");
            return MissionOutcome.BurnedUp;
        }

        Console.WriteLine("YOU LANDED SUCCESSFULLY - WELL DONE");
        if (ship.Surplus - heatShields - boosters <= 25)
        {
            Console.WriteLine("PITY YOU DON'T HAVE ENOUGH");
            Console.WriteLine("ENERGY TO OPEN THE DOOR");
        }
        return MissionOutcome.Landed;
    }

    // Returns false when there is no more input
    private bool ShowInstructions()
    {
        Console.WriteLine();
        Console.WriteLine("YOU ARE ABOUT TO EMBARK ON A");
        Console.WriteLine("MISSION TO A DISTANT PLANET");
        Console.WriteLine("IN URGENT NEED OF MEDICAL");
        Console.WriteLine("SUPPLIES. YOU MUST FIRST READY");
        Console.WriteLine("YOUR SHIP FOR THE TRIP BY");
        Console.WriteLine("ALLOCATING SOME OF THE SHIP'S");
        Console.WriteLine("ENERGY TO THE ENGINES,SHIELDS");
        Console.WriteLine("AND LIFE-SUPPORT. YOU ARE");
        Console.WriteLine("THEN PUT TO SLEEP FOR THE MAIN");
        Console.WriteLine("PART OF THE TRIP, AFTER WHICH");
        Console.WriteLine("YOU WILL GET A REPORT OF THE");
        Console.WriteLine("EVENTS ON THE WAY. YOU MUST");
        Console.WriteLine("THEN LAND ON THE PLANET.....");
        bool more = _input.AskForText("PRESS ENTER") is not null;
        Console.WriteLine();
        return more;
    }
}
```

#### Ship.cs

```csharp
public class Ship
{
    public int Energy { get; }
    public int Engines { get; private set; }
    public int LifeSupport { get; private set; }
    public int Shields { get; private set; }
    public double Velocity { get; private set; }

    // What is left for the landing
    public int Surplus => Energy - Engines - LifeSupport - Shields;

    public bool ShieldsDestroyed => Shields < 0;
    public bool LifeSupportDead => LifeSupport <= 0;

    public Ship(int energy)
    {
        Energy = energy;
    }

    // Returns false if you try to use more energy than the ship has
    public bool TryDistribute(int engines, int lifeSupport, int shields)
    {
        if (engines + lifeSupport + shields > Energy) return false;

        Engines = engines;
        LifeSupport = lifeSupport;
        Shields = shields;
        Velocity = (int)Math.Sqrt(engines);
        return true;
    }

    // Null when the engines have stopped and you never get there
    public int? DaysToTravel(int distance) =>
        Velocity > 0 ? (int)(distance / Velocity) : null;

    public void DamageShields(int amount) => Shields -= amount;
    public void DamageLifeSupport(int amount) => LifeSupport -= amount;
    public void SlowDown() => Velocity -= 0.5;
}
```

#### Planet.cs

```csharp
public class Planet
{
    public int Distance { get; private set; }
    public int Gravity { get; }
    public int Atmosphere { get; }

    public Planet(Random random)
    {
        Distance = random.Next(101, 901);
        Gravity = random.Next(5, 15);
        Atmosphere = random.Next(5, 15);
    }

    // A computer breakdown makes the trip longer
    public void MoveAway(int units) => Distance += units;

    public static string Level(int value) =>
        value < 8 ? "LOW" : value < 12 ? "MEDIUM" : "HIGH";
}
```

#### MissionOutcome.cs

```csharp
public enum MissionOutcome
{
    GaveUp,
    LostInSpace,
    Crashed,
    BurnedUp,
    Landed
}
```

#### IPlayerInput.cs

```csharp
public interface IPlayerInput
{
    // Null when there is no more input
    string? AskForText(string question);

    // A whole number of 0 or more, or null when there is no more input
    int? AskForNumber(string question);
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public string? AskForText(string question)
    {
        Console.WriteLine(question);
        return Console.ReadLine();
    }

    public int? AskForNumber(string question)
    {
        while (true)
        {
            string? line = AskForText(question);
            if (line is null) return null;

            if (int.TryParse(line.Trim(), out int number) && number >= 0)
                return number;
        }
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
import time


def ask_for_number(question):
    """Asks until the answer is a whole number of 0 or more.
    Returns None when there is no more input."""
    while True:
        print(question)
        try:
            line = input()
        except EOFError:
            return None
        try:
            number = int(line.strip())
        except ValueError:
            continue
        if number >= 0:
            return number


def level(value):
    if value < 8:
        return "LOW"
    if value < 12:
        return "MEDIUM"
    return "HIGH"


def show_instructions():
    """Returns False when there is no more input."""
    print()
    print("YOU ARE ABOUT TO EMBARK ON A")
    print("MISSION TO A DISTANT PLANET")
    print("IN URGENT NEED OF MEDICAL")
    print("SUPPLIES. YOU MUST FIRST READY")
    print("YOUR SHIP FOR THE TRIP BY")
    print("ALLOCATING SOME OF THE SHIP'S")
    print("ENERGY TO THE ENGINES,SHIELDS")
    print("AND LIFE-SUPPORT. YOU ARE")
    print("THEN PUT TO SLEEP FOR THE MAIN")
    print("PART OF THE TRIP, AFTER WHICH")
    print("YOU WILL GET A REPORT OF THE")
    print("EVENTS ON THE WAY. YOU MUST")
    print("THEN LAND ON THE PLANET.....")
    print("PRESS ENTER")
    try:
        input()
    except EOFError:
        return False
    print()
    return True


def main():
    print("SPACE RESCUE")
    print()
    print("DO YOU WANT INSTRUCTIONS? ")
    try:
        answer = input()
    except EOFError:
        return  # No more input: give up quietly
    if answer.strip().upper().startswith("Y") and not show_instructions():
        return

    distance = random.randint(101, 900)                          # D
    energy = random.randint(401, 800)                            # E
    time_limit = int(distance / math.sqrt(energy / 5) + 0.5)     # T

    print(f"THE PLANET IS {distance} UNITS AWAY")
    print(f"YOU HAVE {energy} UNITS OF ENERGY")
    print(f"AND A TIME LIMIT OF {time_limit} DAYS")
    print()

    while True:
        print("ENERGY DISTRIBUTION:")
        engines = ask_for_number("TO ENGINES?")                  # P
        if engines is None:
            return
        life_support = ask_for_number("TO LIFE SUPPORT?")        # L
        if life_support is None:
            return
        shields = ask_for_number("TO SHIELDS?")                  # S
        if shields is None:
            return
        if engines + life_support + shields <= energy:
            break

    surplus = energy - engines - life_support - shields          # X
    velocity = float(int(math.sqrt(engines)))                    # V

    print()
    print(f"YOUR VELOCITY IS {velocity:g}")
    if velocity > 0:
        print(f"YOU HAVE AN ETA OF {int(distance / velocity)} DAYS")
    print()

    # You sleep through the trip, and things happen on the way
    for _ in range(random.randint(6, 10)):
        if random.random() <= 0.5:
            event = random.randint(0, 3)
            if event == 0:
                print("ASTEROID STORM - SHIELDS DAMAGED")
                shields -= 20 + random.randint(1, 40)
            elif event == 1:
                print("COMPUTER BREAKDOWN - DELAY IN REPAIRING")
                distance += random.randint(1, 20)
            elif event == 2:
                print("ENGINE TROUBLE - MUST SLOW DOWN")
                velocity -= 0.5
            else:
                print("X-RAY DAMAGE - LIFE SUPPORT DAMAGED")
                life_support -= 20 + random.randint(1, 40)
        time.sleep(0.3)

    print()
    days_taken = int(distance / velocity) if velocity > 0 else math.inf  # T1
    if velocity > 0:
        print(f"ARRIVED IN {days_taken} DAYS")

    if shields < 0:
        print("SHIELDS DESTROYED")
        print("YOU WERE BLOWN UP")
    if life_support <= 0:
        print("LIFE SUPPORT INACTIVE")
        print("YOU'RE DEAD")
    if velocity <= 0:
        print("ENGINES ARE NON-FUNCTIONAL")
    elif days_taken > time_limit:
        print("YOU TOOK TOO LONG ABOUT IT")
    if shields < 0 or life_support <= 0 or velocity <= 0 or days_taken > time_limit:
        return

    gravity = random.randint(5, 14)      # G
    atmosphere = random.randint(5, 14)   # A

    print()
    print("YOU ARE NOW ORBITING THE PLANET")
    print(f"SURPLUS ENERGY={surplus}")
    print(f"GRAVITY IS {level(gravity)}")
    print(f"ATMOSPHERE IS {level(atmosphere)}")
    print()

    while True:
        boosters = ask_for_number("HOW MUCH ENERGY TO BOOSTERS?")         # B
        if boosters is None:
            return
        heat_shields = ask_for_number("HOW MUCH ENERGY TO HEAT SHIELDS?")  # S
        if heat_shields is None:
            return
        if boosters + heat_shields <= surplus:
            break

    print()
    if boosters < gravity * 10:
        print("YOU MADE A NEW CRATER")
    elif heat_shields < atmosphere * 10:
        print("YOU MADE A WONDERFUL SHOOTING STAR")
    else:
        print("YOU LANDED SUCCESSFULLY - WELL DONE")
        if surplus - heat_shields - boosters <= 25:
            print("PITY YOU DON'T HAVE ENOUGH")
            print("ENERGY TO OPEN THE DOOR")


main()
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class SpaceRescue {
    private static final Scanner scanner = new Scanner(System.in);
    private static final Random random = new Random();

    public static void main(String[] args) throws InterruptedException {
        System.out.println("SPACE RESCUE");
        System.out.println();
        System.out.println("DO YOU WANT INSTRUCTIONS? ");
        if (!scanner.hasNextLine()) return; // No more input: give up quietly
        String answer = scanner.nextLine();
        if (answer.trim().toUpperCase().startsWith("Y") && !showInstructions()) return;

        int distance = random.nextInt(101, 901);                          // D
        int energy = random.nextInt(401, 801);                            // E
        int timeLimit = (int) (distance / Math.sqrt(energy / 5.0) + 0.5); // T

        System.out.println("THE PLANET IS " + distance + " UNITS AWAY");
        System.out.println("YOU HAVE " + energy + " UNITS OF ENERGY");
        System.out.println("AND A TIME LIMIT OF " + timeLimit + " DAYS");
        System.out.println();

        int engines, lifeSupport, shields;   // P, L, S
        do {
            System.out.println("ENERGY DISTRIBUTION:");
            Integer p = askForNumber("TO ENGINES?");
            if (p == null) return;
            Integer l = askForNumber("TO LIFE SUPPORT?");
            if (l == null) return;
            Integer s = askForNumber("TO SHIELDS?");
            if (s == null) return;
            engines = p;
            lifeSupport = l;
            shields = s;
        } while (engines + lifeSupport + shields > energy);

        int surplus = energy - engines - lifeSupport - shields;   // X
        double velocity = (int) Math.sqrt(engines);               // V

        System.out.println();
        System.out.println("YOUR VELOCITY IS " + format(velocity));
        if (velocity > 0)
            System.out.println("YOU HAVE AN ETA OF " + (int) (distance / velocity) + " DAYS");
        System.out.println();

        // You sleep through the trip, and things happen on the way
        int events = random.nextInt(6, 11);
        for (int i = 0; i < events; i++) {
            if (random.nextDouble() <= 0.5) {
                switch (random.nextInt(4)) {
                    case 0 -> {
                        System.out.println("ASTEROID STORM - SHIELDS DAMAGED");
                        shields -= 20 + random.nextInt(1, 41);
                    }
                    case 1 -> {
                        System.out.println("COMPUTER BREAKDOWN - DELAY IN REPAIRING");
                        distance += random.nextInt(1, 21);
                    }
                    case 2 -> {
                        System.out.println("ENGINE TROUBLE - MUST SLOW DOWN");
                        velocity -= 0.5;
                    }
                    default -> {
                        System.out.println("X-RAY DAMAGE - LIFE SUPPORT DAMAGED");
                        lifeSupport -= 20 + random.nextInt(1, 41);
                    }
                }
            }
            Thread.sleep(300);
        }

        System.out.println();
        int daysTaken = velocity > 0 ? (int) (distance / velocity) : Integer.MAX_VALUE; // T1
        if (velocity > 0) System.out.println("ARRIVED IN " + daysTaken + " DAYS");

        if (shields < 0) System.out.println("SHIELDS DESTROYED\nYOU WERE BLOWN UP");
        if (lifeSupport <= 0) System.out.println("LIFE SUPPORT INACTIVE\nYOU'RE DEAD");
        if (velocity <= 0) System.out.println("ENGINES ARE NON-FUNCTIONAL");
        else if (daysTaken > timeLimit) System.out.println("YOU TOOK TOO LONG ABOUT IT");
        if (shields < 0 || lifeSupport <= 0 || velocity <= 0 || daysTaken > timeLimit) return;

        int gravity = random.nextInt(5, 15);      // G
        int atmosphere = random.nextInt(5, 15);   // A

        System.out.println();
        System.out.println("YOU ARE NOW ORBITING THE PLANET");
        System.out.println("SURPLUS ENERGY=" + surplus);
        System.out.println("GRAVITY IS " + level(gravity));
        System.out.println("ATMOSPHERE IS " + level(atmosphere));
        System.out.println();

        int boosters, heatShields;   // B, S
        do {
            Integer b = askForNumber("HOW MUCH ENERGY TO BOOSTERS?");
            if (b == null) return;
            Integer h = askForNumber("HOW MUCH ENERGY TO HEAT SHIELDS?");
            if (h == null) return;
            boosters = b;
            heatShields = h;
        } while (boosters + heatShields > surplus);

        System.out.println();
        if (boosters < gravity * 10) {
            System.out.println("YOU MADE A NEW CRATER");
        } else if (heatShields < atmosphere * 10) {
            System.out.println("YOU MADE A WONDERFUL SHOOTING STAR");
        } else {
            System.out.println("YOU LANDED SUCCESSFULLY - WELL DONE");
            if (surplus - heatShields - boosters <= 25) {
                System.out.println("PITY YOU DON'T HAVE ENOUGH");
                System.out.println("ENERGY TO OPEN THE DOOR");
            }
        }
    }

    // Prints 5.0 as 5 and 4.5 as 4.5, like the ZX81
    private static String format(double value) {
        return value == Math.floor(value) ? String.valueOf((long) value) : String.valueOf(value);
    }

    private static String level(int value) {
        return value < 8 ? "LOW" : value < 12 ? "MEDIUM" : "HIGH";
    }

    // Returns false when there is no more input
    private static boolean showInstructions() {
        System.out.println();
        System.out.println("YOU ARE ABOUT TO EMBARK ON A");
        System.out.println("MISSION TO A DISTANT PLANET");
        System.out.println("IN URGENT NEED OF MEDICAL");
        System.out.println("SUPPLIES. YOU MUST FIRST READY");
        System.out.println("YOUR SHIP FOR THE TRIP BY");
        System.out.println("ALLOCATING SOME OF THE SHIP'S");
        System.out.println("ENERGY TO THE ENGINES,SHIELDS");
        System.out.println("AND LIFE-SUPPORT. YOU ARE");
        System.out.println("THEN PUT TO SLEEP FOR THE MAIN");
        System.out.println("PART OF THE TRIP, AFTER WHICH");
        System.out.println("YOU WILL GET A REPORT OF THE");
        System.out.println("EVENTS ON THE WAY. YOU MUST");
        System.out.println("THEN LAND ON THE PLANET.....");
        System.out.println("PRESS ENTER");
        if (!scanner.hasNextLine()) return false;
        scanner.nextLine();
        System.out.println();
        return true;
    }

    // Asks until the answer is a whole number of 0 or more.
    // Returns null when there is no more input.
    private static Integer askForNumber(String question) {
        while (true) {
            System.out.println(question);
            if (!scanner.hasNextLine()) return null;
            try {
                int number = Integer.parseInt(scanner.nextLine().trim());
                if (number >= 0) return number;
            } catch (NumberFormatException e) {
                // Not a number: ask again
            }
        }
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same mission.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same mission: java Main 42
    public static void main(String[] args) throws InterruptedException {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        RescueMission mission = new RescueMission(random, new ConsoleInput());
        mission.run();
    }
}
```

#### RescueMission.java

```java
import java.util.Optional;
import java.util.OptionalInt;
import java.util.Random;

public class RescueMission {
    private final Random random;
    private final PlayerInput input;

    public RescueMission(Random random, PlayerInput input) {
        this.random = random;
        this.input = input;
    }

    public MissionOutcome run() throws InterruptedException {
        System.out.println("SPACE RESCUE");
        System.out.println();
        Optional<String> answer = input.askForText("DO YOU WANT INSTRUCTIONS? ");
        if (answer.isEmpty()) return MissionOutcome.GAVE_UP;
        if (answer.get().trim().toUpperCase().startsWith("Y") && !showInstructions()) {
            return MissionOutcome.GAVE_UP;
        }

        Planet planet = new Planet(random);
        Ship ship = new Ship(random.nextInt(401, 801));
        int timeLimit = (int) (planet.getDistance() / Math.sqrt(ship.getEnergy() / 5.0) + 0.5);

        System.out.println("THE PLANET IS " + planet.getDistance() + " UNITS AWAY");
        System.out.println("YOU HAVE " + ship.getEnergy() + " UNITS OF ENERGY");
        System.out.println("AND A TIME LIMIT OF " + timeLimit + " DAYS");
        System.out.println();

        if (!prepareShip(ship)) return MissionOutcome.GAVE_UP;

        System.out.println();
        System.out.println("YOUR VELOCITY IS " + ship.getVelocityText());
        OptionalInt eta = ship.daysToTravel(planet.getDistance());
        if (eta.isPresent()) System.out.println("YOU HAVE AN ETA OF " + eta.getAsInt() + " DAYS");
        System.out.println();

        sleepThroughTrip(ship, planet);

        if (!arrive(ship, planet, timeLimit)) return MissionOutcome.LOST_IN_SPACE;
        return land(ship, planet);
    }

    // Asks until the energy fits in the ship. Returns false when the input runs out.
    private boolean prepareShip(Ship ship) {
        while (true) {
            System.out.println("ENERGY DISTRIBUTION:");
            OptionalInt engines = input.askForNumber("TO ENGINES?");
            if (engines.isEmpty()) return false;
            OptionalInt lifeSupport = input.askForNumber("TO LIFE SUPPORT?");
            if (lifeSupport.isEmpty()) return false;
            OptionalInt shields = input.askForNumber("TO SHIELDS?");
            if (shields.isEmpty()) return false;

            if (ship.tryDistribute(engines.getAsInt(), lifeSupport.getAsInt(), shields.getAsInt())) {
                return true;
            }
        }
    }

    // Things happen on the way while you sleep
    private void sleepThroughTrip(Ship ship, Planet planet) throws InterruptedException {
        int events = random.nextInt(6, 11);
        for (int i = 0; i < events; i++) {
            if (random.nextDouble() <= 0.5) {
                switch (random.nextInt(4)) {
                    case 0 -> {
                        System.out.println("ASTEROID STORM - SHIELDS DAMAGED");
                        ship.damageShields(20 + random.nextInt(1, 41));
                    }
                    case 1 -> {
                        System.out.println("COMPUTER BREAKDOWN - DELAY IN REPAIRING");
                        planet.moveAway(random.nextInt(1, 21));
                    }
                    case 2 -> {
                        System.out.println("ENGINE TROUBLE - MUST SLOW DOWN");
                        ship.slowDown();
                    }
                    default -> {
                        System.out.println("X-RAY DAMAGE - LIFE SUPPORT DAMAGED");
                        ship.damageLifeSupport(20 + random.nextInt(1, 41));
                    }
                }
            }
            Thread.sleep(300);
        }
    }

    // Prints the trip report. Returns true if you made it to the planet.
    private static boolean arrive(Ship ship, Planet planet, int timeLimit) {
        System.out.println();
        OptionalInt daysTaken = ship.daysToTravel(planet.getDistance());
        if (daysTaken.isPresent()) System.out.println("ARRIVED IN " + daysTaken.getAsInt() + " DAYS");

        boolean tooLate = daysTaken.isPresent() && daysTaken.getAsInt() > timeLimit;
        if (ship.isShieldsDestroyed()) System.out.println("SHIELDS DESTROYED\nYOU WERE BLOWN UP");
        if (ship.isLifeSupportDead()) System.out.println("LIFE SUPPORT INACTIVE\nYOU'RE DEAD");
        if (daysTaken.isEmpty()) System.out.println("ENGINES ARE NON-FUNCTIONAL");
        if (tooLate) System.out.println("YOU TOOK TOO LONG ABOUT IT");

        return !ship.isShieldsDestroyed() && !ship.isLifeSupportDead() && daysTaken.isPresent() && !tooLate;
    }

    private MissionOutcome land(Ship ship, Planet planet) {
        System.out.println();
        System.out.println("YOU ARE NOW ORBITING THE PLANET");
        System.out.println("SURPLUS ENERGY=" + ship.getSurplus());
        System.out.println("GRAVITY IS " + Planet.level(planet.getGravity()));
        System.out.println("ATMOSPHERE IS " + Planet.level(planet.getAtmosphere()));
        System.out.println();

        int boosters, heatShields;
        do {
            OptionalInt b = input.askForNumber("HOW MUCH ENERGY TO BOOSTERS?");
            if (b.isEmpty()) return MissionOutcome.GAVE_UP;
            OptionalInt h = input.askForNumber("HOW MUCH ENERGY TO HEAT SHIELDS?");
            if (h.isEmpty()) return MissionOutcome.GAVE_UP;
            boosters = b.getAsInt();
            heatShields = h.getAsInt();
        } while (boosters + heatShields > ship.getSurplus());

        System.out.println();
        if (boosters < planet.getGravity() * 10) {
            System.out.println("YOU MADE A NEW CRATER");
            return MissionOutcome.CRASHED;
        }
        if (heatShields < planet.getAtmosphere() * 10) {
            System.out.println("YOU MADE A WONDERFUL SHOOTING STAR");
            return MissionOutcome.BURNED_UP;
        }

        System.out.println("YOU LANDED SUCCESSFULLY - WELL DONE");
        if (ship.getSurplus() - heatShields - boosters <= 25) {
            System.out.println("PITY YOU DON'T HAVE ENOUGH");
            System.out.println("ENERGY TO OPEN THE DOOR");
        }
        return MissionOutcome.LANDED;
    }

    // Returns false when there is no more input
    private boolean showInstructions() {
        System.out.println();
        System.out.println("YOU ARE ABOUT TO EMBARK ON A");
        System.out.println("MISSION TO A DISTANT PLANET");
        System.out.println("IN URGENT NEED OF MEDICAL");
        System.out.println("SUPPLIES. YOU MUST FIRST READY");
        System.out.println("YOUR SHIP FOR THE TRIP BY");
        System.out.println("ALLOCATING SOME OF THE SHIP'S");
        System.out.println("ENERGY TO THE ENGINES,SHIELDS");
        System.out.println("AND LIFE-SUPPORT. YOU ARE");
        System.out.println("THEN PUT TO SLEEP FOR THE MAIN");
        System.out.println("PART OF THE TRIP, AFTER WHICH");
        System.out.println("YOU WILL GET A REPORT OF THE");
        System.out.println("EVENTS ON THE WAY. YOU MUST");
        System.out.println("THEN LAND ON THE PLANET.....");
        boolean more = input.askForText("PRESS ENTER").isPresent();
        System.out.println();
        return more;
    }
}
```

#### Ship.java

```java
import java.util.OptionalInt;

public class Ship {
    private final int energy;
    private int engines;
    private int lifeSupport;
    private int shields;
    private double velocity;

    public Ship(int energy) {
        this.energy = energy;
    }

    public int getEnergy() {
        return energy;
    }

    // What is left for the landing
    public int getSurplus() {
        return energy - engines - lifeSupport - shields;
    }

    // Prints 5.0 as 5 and 4.5 as 4.5, like the ZX81
    public String getVelocityText() {
        return velocity == Math.floor(velocity) ? String.valueOf((long) velocity) : String.valueOf(velocity);
    }

    public boolean isShieldsDestroyed() {
        return shields < 0;
    }

    public boolean isLifeSupportDead() {
        return lifeSupport <= 0;
    }

    // Returns false if you try to use more energy than the ship has
    public boolean tryDistribute(int engines, int lifeSupport, int shields) {
        if (engines + lifeSupport + shields > energy) return false;

        this.engines = engines;
        this.lifeSupport = lifeSupport;
        this.shields = shields;
        this.velocity = (int) Math.sqrt(engines);
        return true;
    }

    // Empty when the engines have stopped and you never get there
    public OptionalInt daysToTravel(int distance) {
        return velocity > 0 ? OptionalInt.of((int) (distance / velocity)) : OptionalInt.empty();
    }

    public void damageShields(int amount) {
        shields -= amount;
    }

    public void damageLifeSupport(int amount) {
        lifeSupport -= amount;
    }

    public void slowDown() {
        velocity -= 0.5;
    }
}
```

#### Planet.java

```java
import java.util.Random;

public class Planet {
    private int distance;
    private final int gravity;
    private final int atmosphere;

    public Planet(Random random) {
        distance = random.nextInt(101, 901);
        gravity = random.nextInt(5, 15);
        atmosphere = random.nextInt(5, 15);
    }

    public int getDistance() {
        return distance;
    }

    public int getGravity() {
        return gravity;
    }

    public int getAtmosphere() {
        return atmosphere;
    }

    // A computer breakdown makes the trip longer
    public void moveAway(int units) {
        distance += units;
    }

    public static String level(int value) {
        return value < 8 ? "LOW" : value < 12 ? "MEDIUM" : "HIGH";
    }
}
```

#### MissionOutcome.java

```java
public enum MissionOutcome {
    GAVE_UP,
    LOST_IN_SPACE,
    CRASHED,
    BURNED_UP,
    LANDED
}
```

#### PlayerInput.java

```java
import java.util.Optional;
import java.util.OptionalInt;

public interface PlayerInput {
    // Empty when there is no more input
    Optional<String> askForText(String question);

    // A whole number of 0 or more, or empty when there is no more input
    OptionalInt askForNumber(String question);
}
```

#### ConsoleInput.java

```java
import java.util.Optional;
import java.util.OptionalInt;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public Optional<String> askForText(String question) {
        System.out.println(question);
        return scanner.hasNextLine() ? Optional.of(scanner.nextLine()) : Optional.empty();
    }

    @Override
    public OptionalInt askForNumber(String question) {
        while (true) {
            Optional<String> line = askForText(question);
            if (line.isEmpty()) return OptionalInt.empty();
            try {
                int number = Integer.parseInt(line.get().trim());
                if (number >= 0) return OptionalInt.of(number);
            } catch (NumberFormatException e) {
                // Not a number: ask again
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
#include <chrono>
#include <cctype>
#include <climits>
#include <cmath>
#include <iostream>
#include <optional>
#include <random>
#include <string>
#include <thread>

std::mt19937 rng{std::random_device{}()};

// A whole number from low to high, both included
int randomBetween(int low, int high) {
    return std::uniform_int_distribution<int>(low, high)(rng);
}

double randomFraction() {
    return std::uniform_real_distribution<double>(0.0, 1.0)(rng);
}

// Asks until the answer is a whole number of 0 or more.
// Returns nothing when there is no more input.
std::optional<int> askForNumber(const std::string& question) {
    while (true) {
        std::cout << question << "\n";
        std::string line;
        if (!std::getline(std::cin, line)) return std::nullopt;
        try {
            size_t used = 0;
            int number = std::stoi(line, &used);
            if (line.find_first_not_of(" \t\r", used) == std::string::npos && number >= 0)
                return number;
        } catch (const std::exception&) {
            // Not a number: ask again
        }
    }
}

std::string level(int value) {
    return value < 8 ? "LOW" : value < 12 ? "MEDIUM" : "HIGH";
}

// Returns false when there is no more input
bool showInstructions() {
    std::cout << "\n"
              << "YOU ARE ABOUT TO EMBARK ON A\n"
              << "MISSION TO A DISTANT PLANET\n"
              << "IN URGENT NEED OF MEDICAL\n"
              << "SUPPLIES. YOU MUST FIRST READY\n"
              << "YOUR SHIP FOR THE TRIP BY\n"
              << "ALLOCATING SOME OF THE SHIP'S\n"
              << "ENERGY TO THE ENGINES,SHIELDS\n"
              << "AND LIFE-SUPPORT. YOU ARE\n"
              << "THEN PUT TO SLEEP FOR THE MAIN\n"
              << "PART OF THE TRIP, AFTER WHICH\n"
              << "YOU WILL GET A REPORT OF THE\n"
              << "EVENTS ON THE WAY. YOU MUST\n"
              << "THEN LAND ON THE PLANET.....\n"
              << "PRESS ENTER\n";
    std::string line;
    if (!std::getline(std::cin, line)) return false;
    std::cout << "\n";
    return true;
}

int main() {
    std::cout << "SPACE RESCUE\n\n";
    std::cout << "DO YOU WANT INSTRUCTIONS? \n";
    std::string answer;
    if (!std::getline(std::cin, answer)) return 0;  // No more input: give up quietly
    size_t first = answer.find_first_not_of(" \t");
    if (first != std::string::npos && std::toupper(answer[first]) == 'Y' && !showInstructions())
        return 0;

    int distance = randomBetween(101, 900);                                     // D
    int energy = randomBetween(401, 800);                                       // E
    int timeLimit = static_cast<int>(distance / std::sqrt(energy / 5.0) + 0.5); // T

    std::cout << "THE PLANET IS " << distance << " UNITS AWAY\n";
    std::cout << "YOU HAVE " << energy << " UNITS OF ENERGY\n";
    std::cout << "AND A TIME LIMIT OF " << timeLimit << " DAYS\n\n";

    int engines, lifeSupport, shields;   // P, L, S
    do {
        std::cout << "ENERGY DISTRIBUTION:\n";
        auto p = askForNumber("TO ENGINES?");
        if (!p) return 0;
        auto l = askForNumber("TO LIFE SUPPORT?");
        if (!l) return 0;
        auto s = askForNumber("TO SHIELDS?");
        if (!s) return 0;
        engines = *p;
        lifeSupport = *l;
        shields = *s;
    } while (engines + lifeSupport + shields > energy);

    int surplus = energy - engines - lifeSupport - shields;                 // X
    double velocity = static_cast<int>(std::sqrt(static_cast<double>(engines))); // V

    std::cout << "\nYOUR VELOCITY IS " << velocity << "\n";
    if (velocity > 0)
        std::cout << "YOU HAVE AN ETA OF " << static_cast<int>(distance / velocity) << " DAYS\n";
    std::cout << "\n" << std::flush;

    // You sleep through the trip, and things happen on the way
    int events = randomBetween(6, 10);
    for (int i = 0; i < events; i++) {
        if (randomFraction() <= 0.5) {
            switch (randomBetween(0, 3)) {
                case 0:
                    std::cout << "ASTEROID STORM - SHIELDS DAMAGED\n";
                    shields -= 20 + randomBetween(1, 40);
                    break;
                case 1:
                    std::cout << "COMPUTER BREAKDOWN - DELAY IN REPAIRING\n";
                    distance += randomBetween(1, 20);
                    break;
                case 2:
                    std::cout << "ENGINE TROUBLE - MUST SLOW DOWN\n";
                    velocity -= 0.5;
                    break;
                default:
                    std::cout << "X-RAY DAMAGE - LIFE SUPPORT DAMAGED\n";
                    lifeSupport -= 20 + randomBetween(1, 40);
                    break;
            }
            std::cout << std::flush;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(300));
    }

    std::cout << "\n";
    int daysTaken = velocity > 0 ? static_cast<int>(distance / velocity) : INT_MAX;  // T1
    if (velocity > 0) std::cout << "ARRIVED IN " << daysTaken << " DAYS\n";

    if (shields < 0) std::cout << "SHIELDS DESTROYED\nYOU WERE BLOWN UP\n";
    if (lifeSupport <= 0) std::cout << "LIFE SUPPORT INACTIVE\nYOU'RE DEAD\n";
    if (velocity <= 0) std::cout << "ENGINES ARE NON-FUNCTIONAL\n";
    else if (daysTaken > timeLimit) std::cout << "YOU TOOK TOO LONG ABOUT IT\n";
    if (shields < 0 || lifeSupport <= 0 || velocity <= 0 || daysTaken > timeLimit) return 0;

    int gravity = randomBetween(5, 14);      // G
    int atmosphere = randomBetween(5, 14);   // A

    std::cout << "\nYOU ARE NOW ORBITING THE PLANET\n";
    std::cout << "SURPLUS ENERGY=" << surplus << "\n";
    std::cout << "GRAVITY IS " << level(gravity) << "\n";
    std::cout << "ATMOSPHERE IS " << level(atmosphere) << "\n\n";

    int boosters, heatShields;   // B, S
    do {
        auto b = askForNumber("HOW MUCH ENERGY TO BOOSTERS?");
        if (!b) return 0;
        auto h = askForNumber("HOW MUCH ENERGY TO HEAT SHIELDS?");
        if (!h) return 0;
        boosters = *b;
        heatShields = *h;
    } while (boosters + heatShields > surplus);

    std::cout << "\n";
    if (boosters < gravity * 10) {
        std::cout << "YOU MADE A NEW CRATER\n";
    } else if (heatShields < atmosphere * 10) {
        std::cout << "YOU MADE A WONDERFUL SHOOTING STAR\n";
    } else {
        std::cout << "YOU LANDED SUCCESSFULLY - WELL DONE\n";
        if (surplus - heatShields - boosters <= 25)
            std::cout << "PITY YOU DON'T HAVE ENOUGH\nENERGY TO OPEN THE DOOR\n";
    }
    return 0;
}
```

</details>

## Explanation

You have to fly medical supplies to a planet far away, and you sleep through most of the trip. Before you go to sleep you split the ship's energy between the engines, life support and shields. Whatever you don't use is saved for the landing.

The engines decide your speed: the velocity is the square root of the engine energy, rounded down. 100 units give velocity 10, 400 units give 20. Spend too little and you arrive after the time limit, spend too much and there is nothing left for the shields, life support or landing.

While you sleep, 6 to 10 things may happen, each with a 50 % chance: an asteroid storm hits the shields, a computer breakdown makes the trip longer, engine trouble slows you down by 0.5, or X-rays damage life support. If the shields go below zero, life support reaches zero, the engines stop or the trip takes longer than the time limit, the mission is over.

If you make it, you orbit the planet and split the surplus between the landing boosters and the heat shields. The boosters need at least 10 times the gravity and the heat shields at least 10 times the atmosphere. LOW means at most 7, MEDIUM at most 11 and HIGH at most 14, so 70, 110 and 140 are always enough. Keep more than 25 units afterwards, or you can't open the door.

Three small changes from the book: the ZX81 would stop with a division error if the velocity were 0, so the conversions only show the ETA and the arrival when the ship actually moves. The instructions say *PRESS ENTER* instead of *PRESS ANY KEY*, because the conversions read whole lines. And the short pause after each event, an empty loop on the ZX81, is a 0.3 second sleep.

## Challenges

1. **Increase difficulty**: Add stricter limits or additional random events.
2. **Upgrade system**: Add upgrades to improve engines or shields.
3. **Planet diversity**: Have different types of planets with unique challenges.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. They are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books).
