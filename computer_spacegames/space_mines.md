# Space Mines

**Book**: _[Computer Spacegames](https://drive.google.com/file/d/0Bxv0SsvibDMTNlMwTi1PTlVxc2M/view?resourcekey=0-kaU6eyAmIVhT3_H8RkHfHA)_  

**Author**: [Usborne Publishing](https://usborne.com/)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

You are the newly elected leader of a mining colony on the planet Astron. All decisions concerning the sale of ore to Intergalactic Traders, food purchase, and the sale or purchase of mines are made by you. Can you keep the people satisfied and survive your 10 years in office, or will life in the colony end in disaster under your rule?

## Pseudocode

```plaintext
START
SET mines L = 5 to 7, people P = 40 to 99
SET money M = (10 to 59) x P
SET ore per mine CE = 80 to 119, ore in store C = 0
SET satisfaction S = 1, year Y = 1

REPEAT for 10 years
    SET mine price LP = 2000 to 3999, ore price CP = 7 to 18
    SHOW people, mines, money and satisfaction
    ADD CE x L tons to the store and show it

    SELLING
    ASK how much ore to sell (0 to C), add it to M at CP per ton
    ASK how many mines to sell (0 to L), add them to M at LP each

    BUYING
    ASK how much to spend on food (0 to M)
        more than 120 per person: S = S + 0.1
        less than 80 per person:  S = S - 0.2
    ASK how many mines to buy (as many as M allows at LP each)

    IF S < 0.6 THEN "THE PEOPLE REVOLTED", END
    IF S > 1.1 THEN CE goes up by 1 to 20, IF S < 0.9 THEN CE goes down by 1 to 20
    IF fewer than 10 people per mine THEN "YOU'VE OVERWORKED EVERYONE", END
    IF S > 1.1 THEN P goes up by 1 to 10, IF S < 0.9 THEN P goes down by 1 to 10
    IF P < 30 THEN "NOT ENOUGH PEOPLE LEFT", END
    ONE CHANCE IN 100: "RADIOACTIVE LEAK....MANY DIE", P is halved
    IF CE is 150 or more THEN "MARKET GLUT - PRICE DROPS", CE is halved
END REPEAT

PRINT "YOU SURVIVED YOUR TERM OF OFFICE"
END
```

## Flowchart

```mermaid
graph TD
    A[Start] --> B[Set mines, people, money, ore per mine]
    B --> C[New year: new mine and ore prices]
    C --> D[Show colony, dig ore into the store]
    D --> E[Sell ore, then sell mines]
    E --> F[Spend money on food]
    F --> G[Buy mines]
    G --> H{Satisfaction below 0.6?}
    H -->|Yes| R1[THE PEOPLE REVOLTED]
    H -->|No| I[Ore per mine follows satisfaction]
    I --> J{Fewer than 10 people per mine?}
    J -->|Yes| R2[YOU'VE OVERWORKED EVERYONE]
    J -->|No| K[Population follows satisfaction]
    K --> L{Fewer than 30 people?}
    L -->|Yes| R3[NOT ENOUGH PEOPLE LEFT]
    L -->|No| M[1 in 100: radioactive leak halves the people]
    M --> N[150 tons or more per mine: market glut halves it]
    N --> O{Ten years done?}
    O -->|No| C
    O -->|Yes| W[YOU SURVIVED YOUR TERM OF OFFICE]
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 LET L=INT(RND*3+5)
20 LET P=INT(RND*60+40)
30 LET M=INT(RND*50+10)*P
40 LET FP=INT(RND*40+80)
50 LET CE=INT(RND*40+80)
60 LET C=0
70 LET S=1
80 LET Y=1
90 LET LP=INT(RND*2000+2000)
100 LET CP=INT(RND*12+7)
110 CLS
120 PRINT "YEAR";Y
130 PRINT
140 PRINT "THERE ARE ";P;" PEOPLE IN THE COLONY."
150 PRINT "YOU HAVE ";L;" MINES,AND $"M
160 PRINT "SATISFACTION FACTOR ";S
170 PRINT
180 PRINT "YOUR MINES PRODUCED ";CE;" TONS EACH"
190 LET C=C+CE*L
200 PRINT "ORE IN STORE=";C;" TONS"
210 PRINT "SELLING"
220 PRINT "ORE SELLING PRICE=";CP
230 PRINT "MINE SELLING PRICE=";LP;"/MINE"
240 PRINT "HOW MUCH ORE TO SELL?"
250 INPUT CS
260 IF CS<0 OR CS>C THEN GOTO 240
270 LET C=C-CS
280 LET M=M+CS*CP
290 PRINT "HOW MANY MINES TO SELL?"
300 INPUT LS
310 IF LS<0 OR LS>L THEN GOTO 290
320 LET L=L-LS
330 LET M=M+LS*LP
340 PRINT
350 PRINT "YOU HAVE $";M
360 PRINT
370 PRINT "BUYING"
380 PRINT "HOW MUCH TO SPEND ON FOOD ? (APPR. $100 EA.) "
390 INPUT FB
400 IF FB<0 OR FB>M THEN GOTO 380
410 LET M=M-FB
420 IF FB/P>120 THEN LET S=S+.1
430 IF FB/P<80 THEN LET S=S-.2
440 PRINT "HOW MANY MORE MINES TO BUY?"
450 INPUT LB
460 IF LB<0 OR LB*LP>M THEN GOTO 440
470 LET L=L+LB
480 LET M=M-LB*LP
490 IF S<.6 THEN GOTO 660
500 IF S>1.1 THEN LET CE=CE+INT(RND*20+1)
510 IF S<.9 THEN LET CE=CE-INT(RND*20+1)
520 IF P/L<10 THEN GOTO 680
530 IF S>1.1 THEN LET P=P+INT(RND*10+1)
540 IF S<.9 THEN LET P=P-INT(RND*10+1)
550 IF P<30 THEN GOTO 700
560 IF RND>.01 THEN GOTO 590
570 PRINT "RADIOACTIVE LEAK....MANY DIE"
580 LET P=INT(P/2)
590 IF CE<150 THEN GOTO 620
600 PRINT "MARKET GLUT - PRICE DROPS"
610 LET CE=INT(CE/2)
620 LET Y=Y+1
630 IF Y<11 THEN GOTO 90
640 PRINT "YOU SURVIVED YOUR TERM OF OFFICE"
650 STOP
660 PRINT "THE PEOPLE REVOLTED"
670 STOP
680 PRINT "YOU'VE OVERWORKED EVERYONE"
690 STOP
700 PRINT "NOT ENOUGH PEOPLE LEFT"
710 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
class SpaceMines
{
    static void Main()
    {
        var random = new Random();

        int mines = random.Next(5, 8);                     // L
        int people = random.Next(40, 100);                 // P
        int money = random.Next(10, 60) * people;          // M
        int orePerMine = random.Next(80, 120);             // CE
        int oreInStore = 0;                                // C
        double satisfaction = 1.0;                         // S

        for (int year = 1; year <= 10; year++)
        {
            int minePrice = random.Next(2000, 4000);       // LP
            int orePrice = random.Next(7, 19);             // CP

            Console.WriteLine();
            Console.WriteLine($"YEAR {year}");
            Console.WriteLine();
            Console.WriteLine($"THERE ARE {people} PEOPLE IN THE COLONY.");
            Console.WriteLine($"YOU HAVE {mines} MINES,AND ${money}");
            Console.WriteLine($"SATISFACTION FACTOR {satisfaction:0.0}");
            Console.WriteLine();
            Console.WriteLine($"YOUR MINES PRODUCED {orePerMine} TONS EACH");
            oreInStore += orePerMine * mines;
            Console.WriteLine($"ORE IN STORE={oreInStore} TONS");

            Console.WriteLine("SELLING");
            Console.WriteLine($"ORE SELLING PRICE={orePrice}");
            Console.WriteLine($"MINE SELLING PRICE={minePrice}/MINE");

            int? oreToSell = AskForNumber("HOW MUCH ORE TO SELL?", n => n >= 0 && n <= oreInStore);
            if (oreToSell is null) return; // No more input: give up quietly
            oreInStore -= oreToSell.Value;
            money += oreToSell.Value * orePrice;

            int? minesToSell = AskForNumber("HOW MANY MINES TO SELL?", n => n >= 0 && n <= mines);
            if (minesToSell is null) return;
            mines -= minesToSell.Value;
            money += minesToSell.Value * minePrice;

            Console.WriteLine();
            Console.WriteLine($"YOU HAVE ${money}");
            Console.WriteLine();

            Console.WriteLine("BUYING");
            int? food = AskForNumber("HOW MUCH TO SPEND ON FOOD ? (APPR. $100 EA.)", n => n >= 0 && n <= money);
            if (food is null) return;
            money -= food.Value;
            double foodPerPerson = (double)food.Value / people;
            if (foodPerPerson > 120) satisfaction += 0.1;
            if (foodPerPerson < 80) satisfaction -= 0.2;

            int? minesToBuy = AskForNumber("HOW MANY MORE MINES TO BUY?", n => n >= 0 && (long)n * minePrice <= money);
            if (minesToBuy is null) return;
            mines += minesToBuy.Value;
            money -= minesToBuy.Value * minePrice;

            if (satisfaction < 0.6)
            {
                Console.WriteLine("THE PEOPLE REVOLTED");
                return;
            }

            // Happy miners dig more ore, unhappy ones dig less (but never less than nothing)
            if (satisfaction > 1.1) orePerMine += random.Next(1, 21);
            if (satisfaction < 0.9) orePerMine = Math.Max(0, orePerMine - random.Next(1, 21));

            // With no mines left, nobody can be overworked
            if (mines > 0 && (double)people / mines < 10)
            {
                Console.WriteLine("YOU'VE OVERWORKED EVERYONE");
                return;
            }

            if (satisfaction > 1.1) people += random.Next(1, 11);
            if (satisfaction < 0.9) people -= random.Next(1, 11);

            if (people < 30)
            {
                Console.WriteLine("NOT ENOUGH PEOPLE LEFT");
                return;
            }

            if (random.NextDouble() <= 0.01)
            {
                Console.WriteLine("RADIOACTIVE LEAK....MANY DIE");
                people /= 2;
            }

            if (orePerMine >= 150)
            {
                Console.WriteLine("MARKET GLUT - PRICE DROPS");
                orePerMine /= 2;
            }
        }

        Console.WriteLine("YOU SURVIVED YOUR TERM OF OFFICE");
    }

    // Asks until the answer is a whole number that isAllowed accepts.
    // Returns null when there is no more input.
    static int? AskForNumber(string question, Func<int, bool> isAllowed)
    {
        while (true)
        {
            Console.WriteLine(question);
            string? line = Console.ReadLine();
            if (line is null) return null;

            if (int.TryParse(line.Trim(), out int number) && isAllowed(number))
                return number;
        }
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Colony` owns the rules, `MiningGame` runs the years, and the input hides behind `IPlayerInput` so the game never has to know about the keyboard. It is longer than the straight conversion. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same colony.

#### Program.cs

```csharp
// Pick a seed to replay the same colony: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new MiningGame(
    new Colony(random),
    new Market(random),
    new ConsoleInput(),
    random);

game.Run();
```

#### MiningGame.cs

```csharp
// The game loop: show the colony, let the leader decide, move on a year.
public class MiningGame(Colony colony, Market market, IPlayerInput input, Random random)
{
    private const int TermInYears = 10;
    private readonly YearEnd yearEnd = new(random);

    public void Run()
    {
        GameOutcome outcome = GameOutcome.StillInOffice;

        for (int year = 1; year <= TermInYears && outcome == GameOutcome.StillInOffice; year++)
        {
            market.NewYear();
            ShowStatus(year);
            if (!Sell() || !Buy()) return; // No more input: give up quietly
            outcome = yearEnd.Apply(colony);
        }

        if (outcome == GameOutcome.StillInOffice)
            outcome = GameOutcome.SurvivedTerm;

        Console.WriteLine(Describe(outcome));
    }

    private void ShowStatus(int year)
    {
        Console.WriteLine();
        Console.WriteLine($"YEAR {year}");
        Console.WriteLine();
        Console.WriteLine($"THERE ARE {colony.People} PEOPLE IN THE COLONY.");
        Console.WriteLine($"YOU HAVE {colony.Mines} MINES,AND ${colony.Money}");
        Console.WriteLine($"SATISFACTION FACTOR {colony.Satisfaction:0.0}");
        Console.WriteLine();
        Console.WriteLine($"YOUR MINES PRODUCED {colony.OrePerMine} TONS EACH");
        colony.DigOre();
        Console.WriteLine($"ORE IN STORE={colony.OreInStore} TONS");
    }

    // Returns false when there is no more input
    private bool Sell()
    {
        Console.WriteLine("SELLING");
        Console.WriteLine($"ORE SELLING PRICE={market.OrePrice}");
        Console.WriteLine($"MINE SELLING PRICE={market.MinePrice}/MINE");

        int? ore = input.AskForNumber("HOW MUCH ORE TO SELL?", colony.CanSellOre);
        if (ore is null) return false;
        colony.SellOre(ore.Value, market.OrePrice);

        int? mines = input.AskForNumber("HOW MANY MINES TO SELL?", colony.CanSellMines);
        if (mines is null) return false;
        colony.SellMines(mines.Value, market.MinePrice);

        Console.WriteLine();
        Console.WriteLine($"YOU HAVE ${colony.Money}");
        Console.WriteLine();
        return true;
    }

    // Returns false when there is no more input
    private bool Buy()
    {
        Console.WriteLine("BUYING");

        int? food = input.AskForNumber("HOW MUCH TO SPEND ON FOOD ? (APPR. $100 EA.)", budget => colony.CanAfford(budget));
        if (food is null) return false;
        colony.BuyFood(food.Value);

        int? mines = input.AskForNumber("HOW MANY MORE MINES TO BUY?",
            count => count >= 0 && colony.CanAfford((long)count * market.MinePrice));
        if (mines is null) return false;
        colony.BuyMines(mines.Value, market.MinePrice);
        return true;
    }

    private static string Describe(GameOutcome outcome) => outcome switch
    {
        GameOutcome.SurvivedTerm => "YOU SURVIVED YOUR TERM OF OFFICE",
        GameOutcome.Revolt => "THE PEOPLE REVOLTED",
        GameOutcome.Overworked => "YOU'VE OVERWORKED EVERYONE",
        GameOutcome.TooFewPeople => "NOT ENOUGH PEOPLE LEFT",
        _ => "",
    };
}
```

#### Colony.cs

```csharp
// Everything the leader is responsible for, and the rules for changing it.
public class Colony
{
    public int People { get; private set; }         // P
    public int Mines { get; private set; }          // L
    public int Money { get; private set; }          // M
    public int OreInStore { get; private set; }     // C
    public int OrePerMine { get; private set; }     // CE
    public double Satisfaction { get; private set; } = 1.0; // S

    public Colony(Random random)
    {
        Mines = random.Next(5, 8);
        People = random.Next(40, 100);
        Money = random.Next(10, 60) * People;
        OrePerMine = random.Next(80, 120);
    }

    public bool IsHappy => Satisfaction > 1.1;
    public bool IsGrumpy => Satisfaction < 0.9;

    // With no mines left, nobody can be overworked
    public bool IsOverworked => Mines > 0 && (double)People / Mines < 10;

    public void DigOre() => OreInStore += OrePerMine * Mines;

    public bool CanSellOre(int tons) => tons >= 0 && tons <= OreInStore;
    public bool CanSellMines(int count) => count >= 0 && count <= Mines;
    public bool CanAfford(long cost) => cost >= 0 && cost <= Money;

    public void SellOre(int tons, int pricePerTon)
    {
        OreInStore -= tons;
        Money += tons * pricePerTon;
    }

    public void SellMines(int count, int pricePerMine)
    {
        Mines -= count;
        Money += count * pricePerMine;
    }

    public void BuyMines(int count, int pricePerMine)
    {
        Mines += count;
        Money -= count * pricePerMine;
    }

    public void BuyFood(int budget)
    {
        Money -= budget;
        double perPerson = (double)budget / People;

        if (perPerson > 120) Satisfaction += 0.1;
        if (perPerson < 80) Satisfaction -= 0.2;
    }

    // Ore per mine never drops below nothing
    public void ChangeOrePerMine(int tons) => OrePerMine = Math.Max(0, OrePerMine + tons);
    public void ChangePopulation(int people) => People = Math.Max(0, People + people);
    public void HalvePopulation() => People /= 2;
    public void HalveOrePerMine() => OrePerMine /= 2;
}
```

#### Market.cs

```csharp
// The Intergalactic Traders set new prices every year.
public class Market(Random random)
{
    public int OrePrice { get; private set; }
    public int MinePrice { get; private set; }

    public void NewYear()
    {
        OrePrice = random.Next(7, 19);
        MinePrice = random.Next(2000, 4000);
    }
}
```

#### YearEnd.cs

```csharp
// What happens to the colony after the leader's decisions: production,
// population, and the occasional disaster.
public class YearEnd(Random random)
{
    public GameOutcome Apply(Colony colony)
    {
        if (colony.Satisfaction < 0.6)
            return GameOutcome.Revolt;

        if (colony.IsHappy) colony.ChangeOrePerMine(random.Next(1, 21));
        if (colony.IsGrumpy) colony.ChangeOrePerMine(-random.Next(1, 21));

        if (colony.IsOverworked)
            return GameOutcome.Overworked;

        if (colony.IsHappy) colony.ChangePopulation(random.Next(1, 11));
        if (colony.IsGrumpy) colony.ChangePopulation(-random.Next(1, 11));

        if (colony.People < 30)
            return GameOutcome.TooFewPeople;

        if (random.NextDouble() <= 0.01)
        {
            Console.WriteLine("RADIOACTIVE LEAK....MANY DIE");
            colony.HalvePopulation();
        }

        if (colony.OrePerMine >= 150)
        {
            Console.WriteLine("MARKET GLUT - PRICE DROPS");
            colony.HalveOrePerMine();
        }

        return GameOutcome.StillInOffice;
    }
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "ask for a number". Where the number comes from
// (keyboard, test, AI player) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    int? AskForNumber(string question, Func<int, bool> isAllowed);
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    // Like the ZX81 version: keep asking until the answer is allowed
    public int? AskForNumber(string question, Func<int, bool> isAllowed)
    {
        while (true)
        {
            Console.WriteLine(question);
            string? answer = Console.ReadLine();
            if (answer is null) return null;

            if (int.TryParse(answer.Trim(), out int number) && isAllowed(number))
                return number;
        }
    }
}
```

#### GameOutcome.cs

```csharp
public enum GameOutcome
{
    StillInOffice,
    SurvivedTerm,
    Revolt,
    Overworked,
    TooFewPeople,
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import random


def ask_for_number(question, is_allowed):
    """Asks until the answer is a whole number that is_allowed accepts.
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
        if is_allowed(number):
            return number


def main():
    mines = random.randint(5, 7)                    # L
    people = random.randint(40, 99)                 # P
    money = random.randint(10, 59) * people         # M
    ore_per_mine = random.randint(80, 119)          # CE
    ore_in_store = 0                                # C
    satisfaction = 1.0                              # S

    for year in range(1, 11):
        mine_price = random.randint(2000, 3999)     # LP
        ore_price = random.randint(7, 18)           # CP

        print()
        print(f"YEAR {year}")
        print()
        print(f"THERE ARE {people} PEOPLE IN THE COLONY.")
        print(f"YOU HAVE {mines} MINES,AND ${money}")
        print(f"SATISFACTION FACTOR {satisfaction:.1f}")
        print()
        print(f"YOUR MINES PRODUCED {ore_per_mine} TONS EACH")
        ore_in_store += ore_per_mine * mines
        print(f"ORE IN STORE={ore_in_store} TONS")

        print("SELLING")
        print(f"ORE SELLING PRICE={ore_price}")
        print(f"MINE SELLING PRICE={mine_price}/MINE")

        ore_to_sell = ask_for_number("HOW MUCH ORE TO SELL?", lambda n: 0 <= n <= ore_in_store)
        if ore_to_sell is None:
            return  # No more input: give up quietly
        ore_in_store -= ore_to_sell
        money += ore_to_sell * ore_price

        mines_to_sell = ask_for_number("HOW MANY MINES TO SELL?", lambda n: 0 <= n <= mines)
        if mines_to_sell is None:
            return
        mines -= mines_to_sell
        money += mines_to_sell * mine_price

        print()
        print(f"YOU HAVE ${money}")
        print()

        print("BUYING")
        food = ask_for_number("HOW MUCH TO SPEND ON FOOD ? (APPR. $100 EA.)", lambda n: 0 <= n <= money)
        if food is None:
            return
        money -= food
        food_per_person = food / people
        if food_per_person > 120:
            satisfaction += 0.1
        if food_per_person < 80:
            satisfaction -= 0.2

        mines_to_buy = ask_for_number("HOW MANY MORE MINES TO BUY?", lambda n: n >= 0 and n * mine_price <= money)
        if mines_to_buy is None:
            return
        mines += mines_to_buy
        money -= mines_to_buy * mine_price

        if satisfaction < 0.6:
            print("THE PEOPLE REVOLTED")
            return

        # Happy miners dig more ore, unhappy ones dig less (but never less than nothing)
        if satisfaction > 1.1:
            ore_per_mine += random.randint(1, 20)
        if satisfaction < 0.9:
            ore_per_mine = max(0, ore_per_mine - random.randint(1, 20))

        # With no mines left, nobody can be overworked
        if mines > 0 and people / mines < 10:
            print("YOU'VE OVERWORKED EVERYONE")
            return

        if satisfaction > 1.1:
            people += random.randint(1, 10)
        if satisfaction < 0.9:
            people -= random.randint(1, 10)

        if people < 30:
            print("NOT ENOUGH PEOPLE LEFT")
            return

        if random.random() <= 0.01:
            print("RADIOACTIVE LEAK....MANY DIE")
            people //= 2

        if ore_per_mine >= 150:
            print("MARKET GLUT - PRICE DROPS")
            ore_per_mine //= 2

    print("YOU SURVIVED YOUR TERM OF OFFICE")


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;
import java.util.function.IntPredicate;

public class SpaceMines {
    static final Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) {
        Random random = new Random();

        int mines = random.nextInt(5, 8);                  // L
        int people = random.nextInt(40, 100);              // P
        int money = random.nextInt(10, 60) * people;       // M
        int orePerMine = random.nextInt(80, 120);          // CE
        int oreInStore = 0;                                // C
        double satisfaction = 1.0;                         // S

        for (int year = 1; year <= 10; year++) {
            int minePrice = random.nextInt(2000, 4000);    // LP
            int orePrice = random.nextInt(7, 19);          // CP

            System.out.println();
            System.out.println("YEAR " + year);
            System.out.println();
            System.out.println("THERE ARE " + people + " PEOPLE IN THE COLONY.");
            System.out.println("YOU HAVE " + mines + " MINES,AND $" + money);
            System.out.printf("SATISFACTION FACTOR %.1f%n", satisfaction);
            System.out.println();
            System.out.println("YOUR MINES PRODUCED " + orePerMine + " TONS EACH");
            oreInStore += orePerMine * mines;
            System.out.println("ORE IN STORE=" + oreInStore + " TONS");

            System.out.println("SELLING");
            System.out.println("ORE SELLING PRICE=" + orePrice);
            System.out.println("MINE SELLING PRICE=" + minePrice + "/MINE");

            final int store = oreInStore;
            Integer oreToSell = askForNumber("HOW MUCH ORE TO SELL?", n -> n >= 0 && n <= store);
            if (oreToSell == null) return; // No more input: give up quietly
            oreInStore -= oreToSell;
            money += oreToSell * orePrice;

            final int owned = mines;
            Integer minesToSell = askForNumber("HOW MANY MINES TO SELL?", n -> n >= 0 && n <= owned);
            if (minesToSell == null) return;
            mines -= minesToSell;
            money += minesToSell * minePrice;

            System.out.println();
            System.out.println("YOU HAVE $" + money);
            System.out.println();

            System.out.println("BUYING");
            final int cash = money;
            Integer food = askForNumber("HOW MUCH TO SPEND ON FOOD ? (APPR. $100 EA.)", n -> n >= 0 && n <= cash);
            if (food == null) return;
            money -= food;
            double foodPerPerson = (double) food / people;
            if (foodPerPerson > 120) satisfaction += 0.1;
            if (foodPerPerson < 80) satisfaction -= 0.2;

            final int cashLeft = money;
            final int price = minePrice;
            Integer minesToBuy = askForNumber("HOW MANY MORE MINES TO BUY?", n -> n >= 0 && (long) n * price <= cashLeft);
            if (minesToBuy == null) return;
            mines += minesToBuy;
            money -= minesToBuy * minePrice;

            if (satisfaction < 0.6) {
                System.out.println("THE PEOPLE REVOLTED");
                return;
            }

            // Happy miners dig more ore, unhappy ones dig less (but never less than nothing)
            if (satisfaction > 1.1) orePerMine += random.nextInt(1, 21);
            if (satisfaction < 0.9) orePerMine = Math.max(0, orePerMine - random.nextInt(1, 21));

            // With no mines left, nobody can be overworked
            if (mines > 0 && (double) people / mines < 10) {
                System.out.println("YOU'VE OVERWORKED EVERYONE");
                return;
            }

            if (satisfaction > 1.1) people += random.nextInt(1, 11);
            if (satisfaction < 0.9) people -= random.nextInt(1, 11);

            if (people < 30) {
                System.out.println("NOT ENOUGH PEOPLE LEFT");
                return;
            }

            if (random.nextDouble() <= 0.01) {
                System.out.println("RADIOACTIVE LEAK....MANY DIE");
                people /= 2;
            }

            if (orePerMine >= 150) {
                System.out.println("MARKET GLUT - PRICE DROPS");
                orePerMine /= 2;
            }
        }

        System.out.println("YOU SURVIVED YOUR TERM OF OFFICE");
    }

    // Asks until the answer is a whole number that isAllowed accepts.
    // Returns null when there is no more input.
    static Integer askForNumber(String question, IntPredicate isAllowed) {
        while (true) {
            System.out.println(question);
            if (!scanner.hasNextLine()) return null;

            try {
                int number = Integer.parseInt(scanner.nextLine().trim());
                if (isAllowed.test(number)) return number;
            } catch (NumberFormatException ignored) {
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

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same colony.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same colony: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        MiningGame game = new MiningGame(
                new Colony(random),
                new Market(random),
                new ConsoleInput(),
                random);

        game.run();
    }
}
```

#### MiningGame.java

```java
import java.util.Optional;
import java.util.Random;

// The game loop: show the colony, let the leader decide, move on a year.
public class MiningGame {
    private static final int TERM_IN_YEARS = 10;

    private final Colony colony;
    private final Market market;
    private final PlayerInput input;
    private final YearEnd yearEnd;

    public MiningGame(Colony colony, Market market, PlayerInput input, Random random) {
        this.colony = colony;
        this.market = market;
        this.input = input;
        this.yearEnd = new YearEnd(random);
    }

    public void run() {
        GameOutcome outcome = GameOutcome.STILL_IN_OFFICE;

        for (int year = 1; year <= TERM_IN_YEARS && outcome == GameOutcome.STILL_IN_OFFICE; year++) {
            market.newYear();
            showStatus(year);
            if (!sell() || !buy()) return; // No more input: give up quietly
            outcome = yearEnd.apply(colony);
        }

        if (outcome == GameOutcome.STILL_IN_OFFICE)
            outcome = GameOutcome.SURVIVED_TERM;

        System.out.println(describe(outcome));
    }

    private void showStatus(int year) {
        System.out.println();
        System.out.println("YEAR " + year);
        System.out.println();
        System.out.println("THERE ARE " + colony.people() + " PEOPLE IN THE COLONY.");
        System.out.println("YOU HAVE " + colony.mines() + " MINES,AND $" + colony.money());
        System.out.printf("SATISFACTION FACTOR %.1f%n", colony.satisfaction());
        System.out.println();
        System.out.println("YOUR MINES PRODUCED " + colony.orePerMine() + " TONS EACH");
        colony.digOre();
        System.out.println("ORE IN STORE=" + colony.oreInStore() + " TONS");
    }

    // Returns false when there is no more input
    private boolean sell() {
        System.out.println("SELLING");
        System.out.println("ORE SELLING PRICE=" + market.orePrice());
        System.out.println("MINE SELLING PRICE=" + market.minePrice() + "/MINE");

        Optional<Integer> ore = input.askForNumber("HOW MUCH ORE TO SELL?", colony::canSellOre);
        if (ore.isEmpty()) return false;
        colony.sellOre(ore.get(), market.orePrice());

        Optional<Integer> mines = input.askForNumber("HOW MANY MINES TO SELL?", colony::canSellMines);
        if (mines.isEmpty()) return false;
        colony.sellMines(mines.get(), market.minePrice());

        System.out.println();
        System.out.println("YOU HAVE $" + colony.money());
        System.out.println();
        return true;
    }

    // Returns false when there is no more input
    private boolean buy() {
        System.out.println("BUYING");

        Optional<Integer> food = input.askForNumber("HOW MUCH TO SPEND ON FOOD ? (APPR. $100 EA.)", colony::canAfford);
        if (food.isEmpty()) return false;
        colony.buyFood(food.get());

        Optional<Integer> mines = input.askForNumber("HOW MANY MORE MINES TO BUY?",
                count -> count >= 0 && colony.canAfford((long) count * market.minePrice()));
        if (mines.isEmpty()) return false;
        colony.buyMines(mines.get(), market.minePrice());
        return true;
    }

    private static String describe(GameOutcome outcome) {
        return switch (outcome) {
            case SURVIVED_TERM -> "YOU SURVIVED YOUR TERM OF OFFICE";
            case REVOLT -> "THE PEOPLE REVOLTED";
            case OVERWORKED -> "YOU'VE OVERWORKED EVERYONE";
            case TOO_FEW_PEOPLE -> "NOT ENOUGH PEOPLE LEFT";
            case STILL_IN_OFFICE -> "";
        };
    }
}
```

#### Colony.java

```java
import java.util.Random;

// Everything the leader is responsible for, and the rules for changing it.
public class Colony {
    private int people;
    private int mines;
    private int money;
    private int oreInStore = 0;
    private int orePerMine;
    private double satisfaction = 1.0;

    public Colony(Random random) {
        mines = random.nextInt(5, 8);
        people = random.nextInt(40, 100);
        money = random.nextInt(10, 60) * people;
        orePerMine = random.nextInt(80, 120);
    }

    public int people() { return people; }
    public int mines() { return mines; }
    public int money() { return money; }
    public int oreInStore() { return oreInStore; }
    public int orePerMine() { return orePerMine; }
    public double satisfaction() { return satisfaction; }

    public boolean isHappy() { return satisfaction > 1.1; }
    public boolean isGrumpy() { return satisfaction < 0.9; }

    // With no mines left, nobody can be overworked
    public boolean isOverworked() { return mines > 0 && (double) people / mines < 10; }

    public int digOre() {
        int produced = orePerMine * mines;
        oreInStore += produced;
        return produced;
    }

    public boolean canSellOre(int tons) { return tons >= 0 && tons <= oreInStore; }
    public boolean canSellMines(int count) { return count >= 0 && count <= mines; }
    public boolean canAfford(long cost) { return cost >= 0 && cost <= money; }

    public void sellOre(int tons, int pricePerTon) {
        oreInStore -= tons;
        money += tons * pricePerTon;
    }

    public void sellMines(int count, int pricePerMine) {
        mines -= count;
        money += count * pricePerMine;
    }

    public void buyMines(int count, int pricePerMine) {
        mines += count;
        money -= count * pricePerMine;
    }

    public void buyFood(int budget) {
        money -= budget;
        double perPerson = (double) budget / people;

        if (perPerson > 120) satisfaction += 0.1;
        if (perPerson < 80) satisfaction -= 0.2;
    }

    // Ore per mine never drops below nothing
    public void changeOrePerMine(int tons) { orePerMine = Math.max(0, orePerMine + tons); }
    public void changePopulation(int change) { people = Math.max(0, people + change); }
    public void halvePopulation() { people /= 2; }
    public void halveOrePerMine() { orePerMine /= 2; }
}
```

#### Market.java

```java
import java.util.Random;

// The Intergalactic Traders set new prices every year.
public class Market {
    private final Random random;
    private int orePrice;
    private int minePrice;

    public Market(Random random) {
        this.random = random;
    }

    public void newYear() {
        orePrice = random.nextInt(7, 19);
        minePrice = random.nextInt(2000, 4000);
    }

    public int orePrice() { return orePrice; }
    public int minePrice() { return minePrice; }
}
```

#### YearEnd.java

```java
import java.util.Random;

// What happens to the colony after the leader's decisions: production,
// population, and the occasional disaster.
public class YearEnd {
    private final Random random;

    public YearEnd(Random random) {
        this.random = random;
    }

    public GameOutcome apply(Colony colony) {
        if (colony.satisfaction() < 0.6)
            return GameOutcome.REVOLT;

        if (colony.isHappy()) colony.changeOrePerMine(random.nextInt(1, 21));
        if (colony.isGrumpy()) colony.changeOrePerMine(-random.nextInt(1, 21));

        if (colony.isOverworked())
            return GameOutcome.OVERWORKED;

        if (colony.isHappy()) colony.changePopulation(random.nextInt(1, 11));
        if (colony.isGrumpy()) colony.changePopulation(-random.nextInt(1, 11));

        if (colony.people() < 30)
            return GameOutcome.TOO_FEW_PEOPLE;

        if (random.nextDouble() <= 0.01) {
            System.out.println("RADIOACTIVE LEAK....MANY DIE");
            colony.halvePopulation();
        }

        if (colony.orePerMine() >= 150) {
            System.out.println("MARKET GLUT - PRICE DROPS");
            colony.halveOrePerMine();
        }

        return GameOutcome.STILL_IN_OFFICE;
    }
}
```

#### PlayerInput.java

```java
import java.util.Optional;
import java.util.function.IntPredicate;

// The game only needs "ask for a number". Where the number comes from
// (keyboard, test, AI player) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    Optional<Integer> askForNumber(String question, IntPredicate isAllowed);
}
```

#### ConsoleInput.java

```java
import java.util.Optional;
import java.util.Scanner;
import java.util.function.IntPredicate;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    // Like the ZX81 version: keep asking until the answer is allowed
    @Override
    public Optional<Integer> askForNumber(String question, IntPredicate isAllowed) {
        while (true) {
            System.out.println(question);
            if (!scanner.hasNextLine()) return Optional.empty();

            try {
                int number = Integer.parseInt(scanner.nextLine().trim());
                if (isAllowed.test(number)) return Optional.of(number);
            } catch (NumberFormatException ignored) {
                // Not a number: ask again
            }
        }
    }
}
```

#### GameOutcome.java

```java
public enum GameOutcome {
    STILL_IN_OFFICE,
    SURVIVED_TERM,
    REVOLT,
    OVERWORKED,
    TOO_FEW_PEOPLE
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
#include <functional>
#include <algorithm>
#include <cstdio>

using namespace std;

mt19937 rng(random_device{}());

int randomBetween(int low, int high) {
    return uniform_int_distribution<int>(low, high)(rng);
}

// Asks until the answer is a whole number that isAllowed accepts.
// Returns nothing when there is no more input.
optional<int> askForNumber(const string& question, const function<bool(int)>& isAllowed) {
    while (true) {
        cout << question << endl;
        string line;
        if (!getline(cin, line)) return nullopt;

        try {
            size_t used = 0;
            int number = stoi(line, &used);
            if (line.find_first_not_of(" \t\r", used) == string::npos && isAllowed(number))
                return number;
        } catch (...) {
            // Not a number: ask again
        }
    }
}

int main() {
    int mines = randomBetween(5, 7);                    // L
    int people = randomBetween(40, 99);                 // P
    int money = randomBetween(10, 59) * people;         // M
    int orePerMine = randomBetween(80, 119);            // CE
    int oreInStore = 0;                                 // C
    double satisfaction = 1.0;                          // S

    for (int year = 1; year <= 10; ++year) {
        int minePrice = randomBetween(2000, 3999);      // LP
        int orePrice = randomBetween(7, 18);            // CP

        cout << "\nYEAR " << year << "\n\n";
        cout << "THERE ARE " << people << " PEOPLE IN THE COLONY.\n";
        cout << "YOU HAVE " << mines << " MINES,AND $" << money << "\n";
        printf("SATISFACTION FACTOR %.1f\n", satisfaction);
        fflush(stdout);
        cout << "\nYOUR MINES PRODUCED " << orePerMine << " TONS EACH\n";
        oreInStore += orePerMine * mines;
        cout << "ORE IN STORE=" << oreInStore << " TONS\n";

        cout << "SELLING\n";
        cout << "ORE SELLING PRICE=" << orePrice << "\n";
        cout << "MINE SELLING PRICE=" << minePrice << "/MINE\n";

        auto oreToSell = askForNumber("HOW MUCH ORE TO SELL?", [&](int n) { return n >= 0 && n <= oreInStore; });
        if (!oreToSell) return 0; // No more input: give up quietly
        oreInStore -= *oreToSell;
        money += *oreToSell * orePrice;

        auto minesToSell = askForNumber("HOW MANY MINES TO SELL?", [&](int n) { return n >= 0 && n <= mines; });
        if (!minesToSell) return 0;
        mines -= *minesToSell;
        money += *minesToSell * minePrice;

        cout << "\nYOU HAVE $" << money << "\n\n";

        cout << "BUYING\n";
        auto food = askForNumber("HOW MUCH TO SPEND ON FOOD ? (APPR. $100 EA.)", [&](int n) { return n >= 0 && n <= money; });
        if (!food) return 0;
        money -= *food;
        double foodPerPerson = static_cast<double>(*food) / people;
        if (foodPerPerson > 120) satisfaction += 0.1;
        if (foodPerPerson < 80) satisfaction -= 0.2;

        auto minesToBuy = askForNumber("HOW MANY MORE MINES TO BUY?",
            [&](int n) { return n >= 0 && static_cast<long long>(n) * minePrice <= money; });
        if (!minesToBuy) return 0;
        mines += *minesToBuy;
        money -= *minesToBuy * minePrice;

        if (satisfaction < 0.6) {
            cout << "THE PEOPLE REVOLTED" << endl;
            return 0;
        }

        // Happy miners dig more ore, unhappy ones dig less (but never less than nothing)
        if (satisfaction > 1.1) orePerMine += randomBetween(1, 20);
        if (satisfaction < 0.9) orePerMine = max(0, orePerMine - randomBetween(1, 20));

        // With no mines left, nobody can be overworked
        if (mines > 0 && static_cast<double>(people) / mines < 10) {
            cout << "YOU'VE OVERWORKED EVERYONE" << endl;
            return 0;
        }

        if (satisfaction > 1.1) people += randomBetween(1, 10);
        if (satisfaction < 0.9) people -= randomBetween(1, 10);

        if (people < 30) {
            cout << "NOT ENOUGH PEOPLE LEFT" << endl;
            return 0;
        }

        if (uniform_real_distribution<double>(0.0, 1.0)(rng) <= 0.01) {
            cout << "RADIOACTIVE LEAK....MANY DIE\n";
            people /= 2;
        }

        if (orePerMine >= 150) {
            cout << "MARKET GLUT - PRICE DROPS\n";
            orePerMine /= 2;
        }
    }

    cout << "YOU SURVIVED YOUR TERM OF OFFICE" << endl;
    return 0;
}
```

</details>

## Explanation

You lead a mining colony for ten years. Every year your mines dig ore, the Intergalactic Traders offer new prices, and you decide how much ore and how many mines to sell, how much to spend on food and how many mines to buy.

Food is what keeps the people happy. Spend more than 120 per person and satisfaction rises; spend less than 80 and it falls. Happy people dig more ore and the colony grows, unhappy people dig less and leave. If satisfaction drops below 0.6 the people revolt, and if there are fewer than 10 people per mine they are overworked. A tip: if your colony starts with few people and many mines, sell some mines in the first year.

Two small changes from the book: the ZX81 would stop with a division error if you sold every mine, so in the conversions nobody is overworked when there are no mines left. And ore per mine never drops below zero, because a negative store of ore would leave you stuck at the first question.

## Challenges

1. **Dynamic Pricing**: Introduce fluctuating market prices for ore and food to make planning harder.
2. **Natural Disasters**: Add more random events, such as earthquakes, that can damage mines or reduce population.
3. **Population Growth**: Introduce mechanics where population increases or decreases based on player decisions.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spacegames](./).
