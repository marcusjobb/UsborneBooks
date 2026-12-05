# Shootout

**Book**: _[Computer Battlegames](https://drive.google.com/file/d/0Bxv0SsvibDMTVUExUjFhTURCSU0/view?usp=sharing&resourcekey=0-v2liG0G60g8b7DXjJtDBXg)_   
**Author**:  [Usborne Publishing](https://usborne.com/)    
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

You are standing back to back with an opponent in the ultimate cowboy duel. You take 10 paces, turn, and reach for your gun. Can you shoot faster than your opponent? Or will you be too slow?

Your computer prints the numbers 1 to 10 to represent your 10 paces, pauses, and then prints "HE DRAWS....". You must press a key (ENTER in the modern versions) the moment this appears. If you are quick enough, you win. But if you press too early or wait too long, you lose.

## Pseudocode

```plaintext
START
Display game title and instructions
Print numbers 1 to 10 to simulate paces
Pause for a random amount of time
IF key is pressed during pause THEN
    Display "AND SHOOTS. YOU ARE DEAD." (you drew too early)
    End game
ENDIF
Display "HE DRAWS....."
Start timer to check for input
IF key is pressed quickly THEN
    Display "BUT YOU SHOOT FIRST. YOU KILLED HIM."
    End game
ELSE
    Display "AND SHOOTS. YOU ARE DEAD." (too slow)
    End game
ENDIF
END
```

## Flowchart

```mermaid
flowchart TD
    Start --> Title["Display game title and instructions"]
    Title --> Paces["Print numbers 1 to 10"]
    Paces --> Pause["Pause for random time"]
    Pause --> CheckEarly["Check if key pressed during pause"]
    CheckEarly -->|Yes| Early["Display 'AND SHOOTS. YOU ARE DEAD.'"]
    Early --> End
    CheckEarly -->|No| Draws["Display 'HE DRAWS.....'"]
    Draws --> Reaction["Check reaction time"]
    Reaction -->|Quick| Win["Display 'BUT YOU SHOOT FIRST. YOU KILLED HIM.'"]
    Reaction -->|Slow| Lose["Display 'AND SHOOTS. YOU ARE DEAD.'"]
    Win --> End
    Lose --> End
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 CLS
20 PRINT "COWBOY SHOOTOUT -"
30 PRINT "YOU ARE BACK TO BACK"
40 PRINT "TAKE 10 PACES..."
50 FOR I=1 TO 10
60 PRINT I;"..";
70 NEXT I
80 PRINT
90 FOR I=1 TO RND*200
100 NEXT I
110 IF INKEY$<>"" THEN GOTO 160
120 PRINT "HE DRAWS..... ";
130 FOR I=1 TO 5
140 IF INKEY$<>"" THEN GOTO 190
150 NEXT I
160 PRINT "AND SHOOTS."
170 PRINT "YOU ARE DEAD."
180 GOTO 210
190 PRINT "BUT YOU SHOOT FIRST."
200 PRINT "YOU KILLED HIM."
210 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Threading;
using System.Threading.Tasks;

class Program
{
    static void Main()
    {
        Console.WriteLine("COWBOY SHOOTOUT -");
        Console.WriteLine("YOU ARE BACK TO BACK");
        Console.WriteLine("TAKE 10 PACES...");
        Console.WriteLine("(Press ENTER to shoot when he draws)");

        // Listen for ENTER in the background, so we can check it without waiting
        Task<string?> trigger = Task.Run(Console.ReadLine);

        for (int i = 1; i <= 10; i++)
        {
            Console.Write(i + "..");
            Thread.Sleep(500); // One pace
        }
        Console.WriteLine();

        Random rand = new Random();
        Thread.Sleep(rand.Next(1000, 3000)); // He waits a random time

        // Pressed too early: he notices and shoots you
        bool cheated = trigger.IsCompleted && trigger.Result is not null;

        if (!cheated)
        {
            Console.Write("HE DRAWS..... ");
            bool pressed = trigger.Wait(2000) && trigger.Result is not null;

            if (pressed)
            {
                Console.WriteLine("BUT YOU SHOOT FIRST.");
                Console.WriteLine("YOU KILLED HIM.");
                return;
            }
        }

        Console.WriteLine("AND SHOOTS.");
        Console.WriteLine("YOU ARE DEAD.");
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. The tricky part, listening to the keyboard while the paces tick by, hides inside `ConsoleTrigger`. `ShootoutGame` only asks *has the trigger been pulled?*, and `DuelOutcome` tells drawing too early apart from being too slow, even though both end the same way. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same duel.

#### Program.cs

```csharp
// Pick a seed to replay the same duel: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new ShootoutGame(random, new ConsoleTrigger());
game.Run();
```

#### ShootoutGame.cs

```csharp
// The duel: ten paces, a nervous wait, and then whoever is fastest.
public class ShootoutGame(Random random, ITrigger trigger)
{
    private const int Paces = 10;
    private static readonly TimeSpan PaceTime = TimeSpan.FromMilliseconds(500);
    private static readonly TimeSpan ReactionTime = TimeSpan.FromSeconds(2);

    public void Run()
    {
        Console.WriteLine("COWBOY SHOOTOUT -");
        Console.WriteLine("YOU ARE BACK TO BACK");
        Console.WriteLine("TAKE 10 PACES...");
        Console.WriteLine("(Press ENTER to shoot when he draws)");

        trigger.StartListening();
        TakePaces();
        Thread.Sleep(random.Next(1000, 3000)); // He waits a random time

        Console.WriteLine(Describe(Duel()));
    }

    private void TakePaces()
    {
        for (int pace = 1; pace <= Paces; pace++)
        {
            Console.Write($"{pace}..");
            Thread.Sleep(PaceTime);
        }
        Console.WriteLine();
    }

    private DuelOutcome Duel()
    {
        if (trigger.PulledAlready())
            return DuelOutcome.DrewTooEarly;

        Console.Write("HE DRAWS..... ");
        return trigger.PulledWithin(ReactionTime) ? DuelOutcome.YouShotFirst : DuelOutcome.TooSlow;
    }

    // Too early or too slow ends the same way. Only the reason differs.
    private static string Describe(DuelOutcome outcome) => outcome switch
    {
        DuelOutcome.YouShotFirst => "BUT YOU SHOOT FIRST.\nYOU KILLED HIM.",
        _ => "AND SHOOTS.\nYOU ARE DEAD.",
    };
}
```

#### DuelOutcome.cs

```csharp
public enum DuelOutcome
{
    YouShotFirst,
    DrewTooEarly, // He saw you reach for your gun
    TooSlow,
}
```

#### ITrigger.cs

```csharp
// Your trigger finger. The game asks "has it been pulled?" without ever
// waiting for the keyboard itself, so a test can pull it whenever it likes.
public interface ITrigger
{
    void StartListening();
    bool PulledAlready();
    bool PulledWithin(TimeSpan time);
}
```

#### ConsoleTrigger.cs

```csharp
// Pulls the trigger when the player presses ENTER.
public class ConsoleTrigger : ITrigger
{
    private Task<string?> press = Task.FromResult<string?>(null);

    // Read the keyboard in the background, so the game can keep pacing meanwhile
    public void StartListening() => press = Task.Run(Console.ReadLine);

    // A null line means there is no more input, which is not a press
    public bool PulledAlready() => press.IsCompleted && press.Result is not null;

    public bool PulledWithin(TimeSpan time) => press.Wait(time) && press.Result is not null;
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


def listen_for_enter(presses):
    # Runs in the background. None means there is no more input.
    line = sys.stdin.readline()
    presses.put(line if line else None)


def main():
    print("COWBOY SHOOTOUT -")
    print("YOU ARE BACK TO BACK")
    print("TAKE 10 PACES...")
    print("(Press ENTER to shoot when he draws)")

    presses = queue.Queue()
    threading.Thread(target=listen_for_enter, args=(presses,), daemon=True).start()

    for i in range(1, 11):
        print(f"{i}..", end="", flush=True)
        time.sleep(0.5)  # One pace
    print()

    time.sleep(random.uniform(1, 3))  # He waits a random time

    # Pressed too early: he notices and shoots you
    cheated = not presses.empty() and presses.get() is not None

    if not cheated:
        print("HE DRAWS..... ", end="", flush=True)
        try:
            pressed = presses.get(timeout=2) is not None
        except queue.Empty:
            pressed = False

        if pressed:
            print("BUT YOU SHOOT FIRST.")
            print("YOU KILLED HIM.")
            return

    print("AND SHOOTS.")
    print("YOU ARE DEAD.")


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
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;

public class Shootout {
    public static void main(String[] args) throws InterruptedException {
        Random random = new Random();

        System.out.println("COWBOY SHOOTOUT -");
        System.out.println("YOU ARE BACK TO BACK");
        System.out.println("TAKE 10 PACES...");
        System.out.println("(Press ENTER to shoot when he draws)");

        // Listen for ENTER in the background, so we can check it without waiting
        CompletableFuture<String> trigger = new CompletableFuture<>();
        Thread listener = new Thread(() -> {
            try {
                trigger.complete(new BufferedReader(new InputStreamReader(System.in)).readLine());
            } catch (IOException e) {
                trigger.complete(null);
            }
        });
        listener.setDaemon(true);
        listener.start();

        for (int i = 1; i <= 10; i++) {
            System.out.print(i + "..");
            System.out.flush();
            Thread.sleep(500); // One pace
        }
        System.out.println();

        Thread.sleep(random.nextInt(2000) + 1000); // He waits a random time

        // Pressed too early: he notices and shoots you
        boolean cheated = trigger.isDone() && trigger.getNow(null) != null;

        if (!cheated) {
            System.out.print("HE DRAWS..... ");
            System.out.flush();

            boolean pressed;
            try {
                pressed = trigger.get(2, TimeUnit.SECONDS) != null;
            } catch (TimeoutException | ExecutionException e) {
                pressed = false;
            }

            if (pressed) {
                System.out.println("BUT YOU SHOOT FIRST.");
                System.out.println("YOU KILLED HIM.");
                return;
            }
        }

        System.out.println("AND SHOOTS.");
        System.out.println("YOU ARE DEAD.");
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same duel.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same duel: java Main 42
    public static void main(String[] args) throws InterruptedException {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        ShootoutGame game = new ShootoutGame(random, new ConsoleTrigger());
        game.run();
    }
}
```

#### ShootoutGame.java

```java
import java.time.Duration;
import java.util.Random;

// The duel: ten paces, a nervous wait, and then whoever is fastest.
public class ShootoutGame {
    private static final int PACES = 10;
    private static final Duration PACE_TIME = Duration.ofMillis(500);
    private static final Duration REACTION_TIME = Duration.ofSeconds(2);

    private final Random random;
    private final Trigger trigger;

    public ShootoutGame(Random random, Trigger trigger) {
        this.random = random;
        this.trigger = trigger;
    }

    public void run() throws InterruptedException {
        System.out.println("COWBOY SHOOTOUT -");
        System.out.println("YOU ARE BACK TO BACK");
        System.out.println("TAKE 10 PACES...");
        System.out.println("(Press ENTER to shoot when he draws)");

        trigger.startListening();
        takePaces();
        Thread.sleep(random.nextInt(1000, 3000)); // He waits a random time

        System.out.println(describe(duel()));
    }

    private void takePaces() throws InterruptedException {
        for (int pace = 1; pace <= PACES; pace++) {
            System.out.print(pace + "..");
            System.out.flush();
            Thread.sleep(PACE_TIME.toMillis());
        }
        System.out.println();
    }

    private DuelOutcome duel() {
        if (trigger.pulledAlready())
            return DuelOutcome.DREW_TOO_EARLY;

        System.out.print("HE DRAWS..... ");
        System.out.flush();
        return trigger.pulledWithin(REACTION_TIME) ? DuelOutcome.YOU_SHOT_FIRST : DuelOutcome.TOO_SLOW;
    }

    // Too early or too slow ends the same way. Only the reason differs.
    private static String describe(DuelOutcome outcome) {
        return switch (outcome) {
            case YOU_SHOT_FIRST -> "BUT YOU SHOOT FIRST.\nYOU KILLED HIM.";
            case DREW_TOO_EARLY, TOO_SLOW -> "AND SHOOTS.\nYOU ARE DEAD.";
        };
    }
}
```

#### DuelOutcome.java

```java
public enum DuelOutcome {
    YOU_SHOT_FIRST,
    DREW_TOO_EARLY, // He saw you reach for your gun
    TOO_SLOW
}
```

#### Trigger.java

```java
import java.time.Duration;

// Your trigger finger. The game asks "has it been pulled?" without ever
// waiting for the keyboard itself, so a test can pull it whenever it likes.
public interface Trigger {
    void startListening();
    boolean pulledAlready();
    boolean pulledWithin(Duration time);
}
```

#### ConsoleTrigger.java

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.time.Duration;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;

// Pulls the trigger when the player presses ENTER.
public class ConsoleTrigger implements Trigger {
    private final CompletableFuture<String> press = new CompletableFuture<>();

    // Read the keyboard in the background, so the game can keep pacing meanwhile
    @Override
    public void startListening() {
        Thread listener = new Thread(() -> {
            try {
                press.complete(new BufferedReader(new InputStreamReader(System.in)).readLine());
            } catch (IOException e) {
                press.complete(null);
            }
        });
        listener.setDaemon(true);
        listener.start();
    }

    // A null line means there is no more input, which is not a press
    @Override
    public boolean pulledAlready() {
        return press.isDone() && press.getNow(null) != null;
    }

    @Override
    public boolean pulledWithin(Duration time) {
        try {
            return press.get(time.toMillis(), TimeUnit.MILLISECONDS) != null;
        } catch (TimeoutException | ExecutionException e) {
            return false;
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            return false;
        }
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
#include <thread>
#include <chrono>
#include <future>
#include <memory>
#include <cstdlib>
#include <ctime>

using namespace std::chrono_literals;

int main() {
    // Lets the program exit even while the listener below still waits for input
    std::ios::sync_with_stdio(false);

    std::cout << "COWBOY SHOOTOUT -" << std::endl;
    std::cout << "YOU ARE BACK TO BACK" << std::endl;
    std::cout << "TAKE 10 PACES..." << std::endl;
    std::cout << "(Press ENTER to shoot when he draws)" << std::endl;

    // Listen for ENTER in the background, so we can check it without waiting.
    // The value is true for a press, false when there is no more input.
    auto promise = std::make_shared<std::promise<bool>>();
    std::future<bool> trigger = promise->get_future();
    std::thread([promise] {
        std::string line;
        promise->set_value(static_cast<bool>(std::getline(std::cin, line)));
    }).detach();

    for (int i = 1; i <= 10; i++) {
        std::cout << i << ".." << std::flush;
        std::this_thread::sleep_for(500ms); // One pace
    }
    std::cout << std::endl;

    srand(time(0));
    std::this_thread::sleep_for(std::chrono::milliseconds(rand() % 2000 + 1000)); // He waits a random time

    // Pressed too early: he notices and shoots you
    bool cheated = trigger.wait_for(0s) == std::future_status::ready && trigger.get();

    if (!cheated) {
        std::cout << "HE DRAWS..... " << std::flush;
        bool pressed = trigger.valid()
            && trigger.wait_for(2s) == std::future_status::ready
            && trigger.get();

        if (pressed) {
            std::cout << "BUT YOU SHOOT FIRST." << std::endl;
            std::cout << "YOU KILLED HIM." << std::endl;
            return 0;
        }
    }

    std::cout << "AND SHOOTS." << std::endl;
    std::cout << "YOU ARE DEAD." << std::endl;
    return 0;
}
```

</details>

## Explanation

- This game simulates a cowboy shootout by requiring quick reflexes from the player.
- The numbers 1 to 10 represent the paces before the duel.
- Random pauses create suspense and unpredictability.
- The game penalizes players for reacting too early (cheating).
- If the player reacts quickly enough after "HE DRAWS...." is displayed, they win. Otherwise, they lose.

## Challenges

1. **Increase Difficulty**:
   - Reduce the reaction time window from 2 seconds to 1 second.
   - Add distractions during the pacing phase.
2. **Add Features**:
   - Allow for multiplayer mode where two players compete.
   - Introduce a scoring system based on reaction times.
3. **Customize**:
   - Add difficulty levels with varying random pause durations.
   - Include sound effects for added immersion.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Battlegames](./).
