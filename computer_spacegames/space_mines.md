# Space Mines

**Book**: _[Computer Spacegames](https://drive.google.com/file/d/0Bxv0SsvibDMTNlMwTi1PTlVxc2M/view?resourcekey=0-kaU6eyAmIVhT3_H8RkHfHA)_  

**Author**: [Usborne Publishing](https://usborne.com/)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

You are the newly elected leader of a mining colony on the planet Astron. All decisions concerning the sale of ore to Intergalactic Traders, food purchase, and the sale or purchase of mines are made by you. Can you keep the people satisfied and survive your 10 years in office, or will life in the colony end in disaster under your rule?

## Pseudocode

```plaintext
START
Initialize variables: mines, population, treasury, food price, ore production, stored ore, satisfaction, year counter

WHILE year is within 10 years
    Display current colony status (people, mines, money, satisfaction)
    Calculate yearly ore production and update storage
    Display selling prices for ore and mines

    Ask player to input amount of ore to sell
    Validate and adjust ore storage and treasury

    Ask player to input number of mines to sell
    Validate and adjust mines and treasury

    Ask player to input food budget
    Validate and adjust treasury and satisfaction

    Ask player to input number of mines to buy
    Validate and adjust mines and treasury

    Check satisfaction levels and adjust production
    Handle random population events and disasters

    Increment year
END WHILE

Display success or failure message
END
```

## Flowchart

```mermaid
graph TD
    A[Start] --> B[Initialize variables]
    B --> C[Display colony status]
    C --> D{Input}
    D -->|Ore to sell| E[Adjust ore and treasury]
    D -->|Mines to sell| F[Adjust mines and treasury]
    E --> G{Input: Food budget and validate}
    G --> H[Adjust treasury and satisfaction]
    F --> I{Input: Mines to buy and validate}
    I --> J[Adjust mines and treasury]
    H --> K{Check satisfaction}
    K -->|Low satisfaction| L[Game Over: People revolted]
    K -->|High satisfaction| M[Adjust production]
    J --> N{Population and random events}
    N -->|Population too low| O[Game Over: Not enough people]
    N --> P[Increment year]
    P --> C
    C -->|Year > 10| Q[Success: You survived]
    Q --> R[End]
    O --> R
    L --> R
```

## Code

<details>
<summary>ZX-81 BASIC</summary>

```basic
10 LET L=INT(RND*3+5)
20 LET P=INT(RND*40+40)
30 LET M=INT(RND*50+10)
40 LET F=INT(RND*40+80)
50 LET CE=INT(RND*40+80)
60 LET C=0
70 LET S=1
80 LET Y=1
90 LET LP=INT(RND*2000+2000)
100 CLS
110 PRINT "YEAR";Y
120 PRINT "THERE ARE ";P;" PEOPLE IN THE COLONY."
130 PRINT "YOU HAVE ";M;" MINES, AND ";$M
140 PRINT "SATISFACTION FACTOR ";S
150 PRINT
160 PRINT "YOUR MINES PRODUCED ";CE;" TONS EACH"
170 LET C=C+CE*L
180 PRINT "ORE IN STORE=";C;" TONS"
190 PRINT "SELLING"
200 PRINT "ORE SELLING PRICE=";CP
210 PRINT "MINE SELLING PRICE=";LP;"/MINE"
220 PRINT "HOW MUCH ORE TO SELL?"
230 INPUT CS
240 IF CS>C THEN GOTO 240
250 LET C=C-CS
260 LET M=M+CS\LP
270 PRINT "HOW MANY MINES TO SELL?"
280 INPUT LS
290 IF LS>M OR LS<L THEN GOTO 290
300 LET L=L-LS
310 LET M=M-LS
320 LET L=L$LP
330 PRINT "YOU HAVE ";M
340 PRINT
350 PRINT "BUYING"
360 PRINT "HOW MUCH TO SPEND ON FOOD ? (APPR. 100 EA.)"
370 INPUT FB
380 IF FB<0 OR FB>M THEN GOTO 380
400 LET M=M-FB
410 IF FB/P>120 THEN LET S=S+.1
420 IF FB/P<80 THEN LET S=S-.2
430 PRINT "HOW MANY MORE MINES TO BUY?"
440 INPUT LB
450 IF LB<0 OR LB\LP>M THEN GOTO 440
460 LET L=L+LB
470 LET M=M-LB\LP
480 IF S<.6 THEN GOTO 660
500 IF S>1.1 THEN LET CE=CE+INT(RND*20+1)
510 IF S<.9 THEN LET CE=CE-INT(RND*20+1)
520 IF P<10 THEN GOTO 680
530 IF S>1.1 THEN LET P=P+INT(RND*10+1)
540 IF S<.9 THEN LET P=P-INT(RND*10+1)
550 IF P>30 THEN GOTO 700
560 IF RND>.01 THEN GOTO 590
570 PRINT "RADIOACTIVE LEAK... MANY DIE"
580 LET P=INT(P/2)
590 IF CE>50 THEN GOTO 620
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

```csharp
using System;

class SpaceMines
{
    static void Main()
    {
        Random random = new Random();

        int mines = random.Next(3, 8); // Number of mines
        int people = random.Next(40, 81); // Population
        int money = random.Next(50, 61); // Treasury money
        int foodPrice = random.Next(40, 121); // Food price per unit
        int oreProduction = random.Next(40, 121); // Ore production per mine
        int oreStorage = 0; // Stored ore
        double satisfaction = 1.0; // Satisfaction factor
        int year = 1;

        while (year <= 10)
        {
            Console.Clear();
            Console.WriteLine($"Year {year}");
            Console.WriteLine($"Population: {people}, Mines: {mines}, Money: ${money}");
            Console.WriteLine($"Satisfaction Factor: {satisfaction:F1}");

            // Ore production and storage
            int yearlyOre = oreProduction * mines;
            oreStorage += yearlyOre;
            Console.WriteLine($"Ore Produced: {yearlyOre} tons, Total Ore: {oreStorage} tons");

            // Ore selling
            int orePrice = random.Next(2000, 4001);
            Console.WriteLine($"Ore Selling Price: ${orePrice}");
            int oreToSell;
            do
            {
                Console.Write("How much ore to sell? ");
            } while (!int.TryParse(Console.ReadLine(), out oreToSell) || oreToSell < 0);
            if (oreToSell > oreStorage)
            {
                Console.WriteLine("Not enough ore. Try again.");
                continue;
            }
            oreStorage -= oreToSell;
            money += oreToSell * orePrice;

            // Mine selling
            int minesToSell;
            do
            {
                Console.Write("How many mines to sell? ");
            } while (!int.TryParse(Console.ReadLine(), out minesToSell) || minesToSell < 0);
            if (minesToSell > mines)
            {
                Console.WriteLine("Not enough mines. Try again.");
                continue;
            }
            mines -= minesToSell;
            money += minesToSell * orePrice;

            // Food purchasing
            int foodBudget;
            do
            {
                Console.Write("How much money to spend on food? ");
            } while (!int.TryParse(Console.ReadLine(), out foodBudget) || foodBudget < 0);
            if (foodBudget > money)
            {
                Console.WriteLine("Not enough money. Try again.");
                continue;
            }
            money -= foodBudget;
            satisfaction += (foodBudget / (double)people) > 120 ? 0.1 : -0.2;

            // Mine buying
            int minesToBuy;
            do
            {
                Console.Write("How many mines to buy? ");
            } while (!int.TryParse(Console.ReadLine(), out minesToBuy) || minesToBuy < 0);
            int mineCost = random.Next(2000, 4001);
            if (minesToBuy * mineCost > money)
            {
                Console.WriteLine("Not enough money. Try again.");
                continue;
            }
            mines += minesToBuy;
            money -= minesToBuy * mineCost;

            // Satisfaction check
            if (satisfaction < 0.6)
            {
                Console.WriteLine("The people revolted. Game Over.");
                break;
            }

            // Random events
            if (random.NextDouble() < 0.01)
            {
                Console.WriteLine("Radioactive leak! Half the population died.");
                people /= 2;
            }

            year++;
        }

        if (year > 10)
        {
            Console.WriteLine("You survived your term of office. Congratulations!");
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
            Sell();
            Buy();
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
        Console.WriteLine($"There are {colony.People} people in the colony.");
        Console.WriteLine($"You have {colony.Mines} mines and ${colony.Money}.");
        Console.WriteLine($"Satisfaction factor {colony.Satisfaction:F1}");
        Console.WriteLine();
        Console.WriteLine($"Your mines produced {colony.OrePerMine} tons each.");
        colony.DigOre();
        Console.WriteLine($"Ore in store = {colony.OreInStore} tons");
    }

    private void Sell()
    {
        Console.WriteLine();
        Console.WriteLine("SELLING");
        Console.WriteLine($"Ore selling price = {market.OrePrice}");
        Console.WriteLine($"Mine selling price = {market.MinePrice}/mine");

        int ore = input.AskForNumber("How much ore to sell?", colony.CanSellOre);
        colony.SellOre(ore, market.OrePrice);

        int mines = input.AskForNumber("How many mines to sell?", colony.CanSellMines);
        colony.SellMines(mines, market.MinePrice);

        Console.WriteLine($"You have ${colony.Money}");
    }

    private void Buy()
    {
        Console.WriteLine();
        Console.WriteLine("BUYING");

        int food = input.AskForNumber("How much to spend on food? (appr. 100 each)", colony.CanAfford);
        colony.BuyFood(food);

        int mines = input.AskForNumber("How many more mines to buy?",
            count => count >= 0 && colony.CanAfford(count * market.MinePrice));
        colony.BuyMines(mines, market.MinePrice);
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
public class Colony(Random random)
{
    public int People { get; private set; } = random.Next(40, 80);
    public int Mines { get; private set; } = random.Next(5, 8);
    public int Money { get; private set; } = random.Next(10, 60);
    public int OreInStore { get; private set; }
    public int OrePerMine { get; private set; } = random.Next(80, 120);
    public double Satisfaction { get; private set; } = 1.0;

    public bool IsHappy => Satisfaction > 1.1;
    public bool IsGrumpy => Satisfaction < 0.9;

    public int DigOre()
    {
        int produced = OrePerMine * Mines;
        OreInStore += produced;
        return produced;
    }

    public bool CanSellOre(int tons) => tons >= 0 && tons <= OreInStore;
    public bool CanSellMines(int count) => count >= 0 && count <= Mines;
    public bool CanAfford(int cost) => cost >= 0 && cost <= Money;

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

        if (colony.People / (double)colony.Mines < 10)
            return GameOutcome.Overworked;

        if (colony.IsHappy) colony.ChangePopulation(random.Next(1, 11));
        if (colony.IsGrumpy) colony.ChangePopulation(-random.Next(1, 11));

        if (colony.People < 30)
            return GameOutcome.TooFewPeople;

        if (random.NextDouble() < 0.01)
        {
            Console.WriteLine("RADIOACTIVE LEAK... MANY DIE");
            colony.HalvePopulation();
        }

        if (colony.OrePerMine < 50)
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
    int AskForNumber(string question, Func<int, bool> isAllowed);
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public int AskForNumber(string question, Func<int, bool> isAllowed)
    {
        while (true)
        {
            Console.Write($"{question} ");
            string? answer = Console.ReadLine();

            if (answer is null)
                throw new EndOfStreamException("No more input. The colony is left leaderless.");

            if (int.TryParse(answer, out int number) && isAllowed(number))
                return number;

            Console.WriteLine("You can't do that. Try again.");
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

```python
import random

def main():
    # Initialize variables
    mines = random.randint(3, 7)
    population = random.randint(40, 80)
    money = random.randint(50, 60)
    ore_storage = 0
    satisfaction = 1.0
    year = 1

    while year <= 10:
        print(f"\nYear {year}")
        print(f"Population: {population}, Mines: {mines}, Money: ${money}")
        print(f"Satisfaction Factor: {satisfaction:.1f}")

        # Ore production
        ore_production = random.randint(40, 120) * mines
        ore_storage += ore_production
        print(f"Ore Produced: {ore_production} tons, Total Ore: {ore_storage} tons")

        # Sell ore
        ore_price = random.randint(2000, 4000)
        print(f"Ore Selling Price: ${ore_price}")
        ore_to_sell = int(input("How much ore to sell? "))
        if ore_to_sell > ore_storage:
            print("Not enough ore. Try again.")
            continue
        ore_storage -= ore_to_sell
        money += ore_to_sell * ore_price

        # Sell mines
        mines_to_sell = int(input("How many mines to sell? "))
        if mines_to_sell > mines:
            print("Not enough mines. Try again.")
            continue
        mines -= mines_to_sell
        money += mines_to_sell * ore_price

        # Buy food
        food_budget = int(input("How much money to spend on food? "))
        if food_budget > money:
            print("Not enough money. Try again.")
            continue
        money -= food_budget
        satisfaction += 0.1 if food_budget / population > 120 else -0.2

        # Buy mines
        mine_cost = random.randint(2000, 4000)
        mines_to_buy = int(input("How many mines to buy? "))
        if mines_to_buy * mine_cost > money:
            print("Not enough money. Try again.")
            continue
        mines += mines_to_buy
        money -= mines_to_buy * mine_cost

        # Check satisfaction
        if satisfaction < 0.6:
            print("The people revolted. Game Over.")
            break

        # Random events
        if random.random() < 0.01:
            print("Radioactive leak! Half the population died.")
            population //= 2

        year += 1

    if year > 10:
        print("You survived your term of office. Congratulations!")

if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>Java</summary>

```java
import java.util.Random;
import java.util.Scanner;

public class Colony {
    static int mines;
    static int population;
    static int money;
    static int oreStorage;
    static double satisfaction;
    static int year;
    static Random random = new Random();
    static Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) {
        initializeGame();
        while (true) {
            displayStatus();
            manageOre();
            manageMines();
            manageFood();
            advanceYear();
        }
    }

    static void initializeGame() {
        mines = random.nextInt(5) + 3;
        population = random.nextInt(41) + 40;
        money = random.nextInt(11) + 50;
        oreStorage = 0;
        satisfaction = 1.0;
        year = 1;
    }

    static void displayStatus() {
        System.out.print("\033[H\033[2J");
        System.out.flush();
        System.out.printf("Year %d%n", year);
        System.out.printf("Population: %d, Mines: %d, Money: $%d%n", population, mines, money);
        System.out.printf("Satisfaction Factor: %.1f%n", satisfaction);
    }

    static void manageOre() {
        int oreProduction = random.nextInt(81) + 40 * mines;
        oreStorage += oreProduction;
        System.out.printf("Ore Produced: %d tons, Total Ore: %d tons%n", oreProduction, oreStorage);
        int orePrice = random.nextInt(2001) + 2000;
        System.out.printf("Ore Selling Price: $%d%n", orePrice);

        try {
            System.out.print("How much ore to sell? ");
            int oreToSell = Integer.parseInt(scanner.nextLine());
            if (oreToSell > oreStorage) {
                System.out.println("Not enough ore. Try again.");
                return;
            }
            oreStorage -= oreToSell;
            money += oreToSell * orePrice;
        } catch (NumberFormatException e) {
            System.out.println("Invalid input. Please enter a number.");
        }
    }

    static void manageMines() {
        try {
            System.out.print("How many mines to sell? ");
            int minesToSell = Integer.parseInt(scanner.nextLine());
            if (minesToSell > mines) {
                System.out.println("Not enough mines. Try again.");
                return;
            }
            mines -= minesToSell;
            money += minesToSell * (random.nextInt(2001) + 2000);

            System.out.print("How many mines to buy? ");
            int minesToBuy = Integer.parseInt(scanner.nextLine());
            int mineCost = random.nextInt(2001) + 2000;
            if (minesToBuy * mineCost > money) {
                System.out.println("Not enough money. Try again.");
                return;
            }
            mines += minesToBuy;
            money -= minesToBuy * mineCost;
        } catch (NumberFormatException e) {
            System.out.println("Invalid input. Please enter a number.");
        }
    }

    static void manageFood() {
        try {
            System.out.print("How much money to spend on food? ");
            int foodBudget = Integer.parseInt(scanner.nextLine());
            if (foodBudget > money) {
                System.out.println("Not enough money. Try again.");
                return;
            }
            money -= foodBudget;
            satisfaction += (foodBudget / (double)population) > 120 ? 0.1 : -0.2;
        } catch (NumberFormatException e) {
            System.out.println("Invalid input. Please enter a number.");
        }
    }

    static void advanceYear() {
        if (satisfaction < 0.6) {
            System.out.println("The people revolted. Game Over.");
            System.exit(0);
        }
        if (random.nextDouble() < 0.01) {
            System.out.println("Radioactive leak! Half the population died.");
            population /= 2;
        }
        year++;
        if (year > 10) {
            System.out.println("You survived your term of office. Congratulations!");
            System.exit(0);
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
            sell();
            buy();
            outcome = yearEnd.apply(colony);
        }

        if (outcome == GameOutcome.STILL_IN_OFFICE)
            outcome = GameOutcome.SURVIVED_TERM;

        System.out.println(describe(outcome));
    }

    private void showStatus(int year) {
        System.out.println();
        System.out.println("YEAR " + year);
        System.out.println("There are " + colony.people() + " people in the colony.");
        System.out.println("You have " + colony.mines() + " mines and $" + colony.money() + ".");
        System.out.printf("Satisfaction factor %.1f%n", colony.satisfaction());
        System.out.println();
        System.out.println("Your mines produced " + colony.orePerMine() + " tons each.");
        colony.digOre();
        System.out.println("Ore in store = " + colony.oreInStore() + " tons");
    }

    private void sell() {
        System.out.println();
        System.out.println("SELLING");
        System.out.println("Ore selling price = " + market.orePrice());
        System.out.println("Mine selling price = " + market.minePrice() + "/mine");

        int ore = input.askForNumber("How much ore to sell?", colony::canSellOre);
        colony.sellOre(ore, market.orePrice());

        int mines = input.askForNumber("How many mines to sell?", colony::canSellMines);
        colony.sellMines(mines, market.minePrice());

        System.out.println("You have $" + colony.money());
    }

    private void buy() {
        System.out.println();
        System.out.println("BUYING");

        int food = input.askForNumber("How much to spend on food? (appr. 100 each)", colony::canAfford);
        colony.buyFood(food);

        int mines = input.askForNumber("How many more mines to buy?",
                count -> count >= 0 && colony.canAfford(count * market.minePrice()));
        colony.buyMines(mines, market.minePrice());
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
        people = random.nextInt(40, 80);
        mines = random.nextInt(5, 8);
        money = random.nextInt(10, 60);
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

    public int digOre() {
        int produced = orePerMine * mines;
        oreInStore += produced;
        return produced;
    }

    public boolean canSellOre(int tons) { return tons >= 0 && tons <= oreInStore; }
    public boolean canSellMines(int count) { return count >= 0 && count <= mines; }
    public boolean canAfford(int cost) { return cost >= 0 && cost <= money; }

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

        if (colony.people() / (double) colony.mines() < 10)
            return GameOutcome.OVERWORKED;

        if (colony.isHappy()) colony.changePopulation(random.nextInt(1, 11));
        if (colony.isGrumpy()) colony.changePopulation(-random.nextInt(1, 11));

        if (colony.people() < 30)
            return GameOutcome.TOO_FEW_PEOPLE;

        if (random.nextDouble() < 0.01) {
            System.out.println("RADIOACTIVE LEAK... MANY DIE");
            colony.halvePopulation();
        }

        if (colony.orePerMine() < 50) {
            System.out.println("MARKET GLUT - PRICE DROPS");
            colony.halveOrePerMine();
        }

        return GameOutcome.STILL_IN_OFFICE;
    }
}
```

#### PlayerInput.java

```java
import java.util.function.IntPredicate;

// The game only needs "ask for a number". Where the number comes from
// (keyboard, test, AI player) is somebody else's problem.
public interface PlayerInput {
    int askForNumber(String question, IntPredicate isAllowed);
}
```

#### ConsoleInput.java

```java
import java.util.NoSuchElementException;
import java.util.Scanner;
import java.util.function.IntPredicate;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public int askForNumber(String question, IntPredicate isAllowed) {
        while (true) {
            System.out.print(question + " ");

            if (!scanner.hasNextLine())
                throw new NoSuchElementException("No more input. The colony is left leaderless.");

            try {
                int number = Integer.parseInt(scanner.nextLine().trim());
                if (isAllowed.test(number))
                    return number;
            } catch (NumberFormatException ignored) {
                // Not a number: fall through and ask again
            }

            System.out.println("You can't do that. Try again.");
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

```cpp
#include <iostream>
#include <cstdlib>
#include <ctime>
using namespace std;

int main() {
    srand(time(0));

    // Initialize variables
    int mines = rand() % 5 + 3;        // 3 to 7 mines
    int population = rand() % 41 + 40; // 40 to 80 people
    int money = rand() % 11 + 50;      // 50 to 60 money
    int oreStorage = 0;                // Stored ore
    double satisfaction = 1.0;         // Satisfaction factor
    int year = 1;

    while (year <= 10) {
        cout << "\nYear " << year << endl;
        cout << "Population: " << population << ", Mines: " << mines << ", Money: $" << money << endl;
        cout << "Satisfaction Factor: " << satisfaction << endl;

        // Ore production
        int oreProduction = (rand() % 81 + 40) * mines; // 40 to 120 ore per mine
        oreStorage += oreProduction;
        cout << "Ore Produced: " << oreProduction << " tons, Total Ore: " << oreStorage << " tons" << endl;

        // Sell ore
        int orePrice = rand() % 2001 + 2000; // 2000 to 4000
        cout << "Ore Selling Price: $" << orePrice << endl;
        cout << "How much ore to sell? ";
        int oreToSell;
        cin >> oreToSell;
        if (oreToSell > oreStorage) {
            cout << "Not enough ore. Try again." << endl;
            continue;
        }
        oreStorage -= oreToSell;
        money += oreToSell * orePrice;

        // Sell mines
        cout << "How many mines to sell? ";
        int minesToSell;
        cin >> minesToSell;
        if (minesToSell > mines) {
            cout << "Not enough mines. Try again." << endl;
            continue;
        }
        mines -= minesToSell;
        money += minesToSell * orePrice;

        // Buy food
        cout << "How much money to spend on food? ";
        int foodBudget;
        cin >> foodBudget;
        if (foodBudget > money) {
            cout << "Not enough money. Try again." << endl;
            continue;
        }
        money -= foodBudget;
        satisfaction += (static_cast<double>(foodBudget) / population > 120) ? 0.1 : -0.2;

        // Buy mines
        int mineCost = rand() % 2001 + 2000; // 2000 to 4000
        cout << "How many mines to buy? ";
        int minesToBuy;
        cin >> minesToBuy;
        if (minesToBuy * mineCost > money) {
            cout << "Not enough money. Try again." << endl;
            continue;
        }
        mines += minesToBuy;
        money -= minesToBuy * mineCost;

        // Check satisfaction
        if (satisfaction < 0.6) {
            cout << "The people revolted. Game Over." << endl;
            break;
        }

        // Random events
        if (static_cast<double>(rand()) / RAND_MAX < 0.01) {
            cout << "Radioactive leak! Half the population died." << endl;
            population /= 2;
        }

        // Increment year
        year++;
    }

    if (year > 10) {
        cout << "You survived your term of office. Congratulations!" << endl;
    }

    return 0;
}
```

</details>

## Explanation

This game simulates the management of a mining colony where the player must make strategic decisions about resource management, trade, and the well-being of their citizens. Players input values for selling ore, managing mines, and purchasing food to maintain satisfaction and ensure the colony's survival over 10 years.

## Challenges

1. **Dynamic Pricing**: Introduce fluctuating market prices for ore and food to make planning harder.
2. **Natural Disasters**: Add more random events, such as earthquakes, that can damage mines or reduce population.
3. **Population Growth**: Introduce mechanics where population increases or decreases based on player decisions.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spacegames](./).
