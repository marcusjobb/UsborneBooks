# Spiderwoman

**Book**: _[Creepy Computer Games](https://drive.google.com/file/d/0Bxv0SsvibDMTRUl3SFRONGN0MFk/view?resourcekey=0-kcOvkkPmrMYcDp7xGzxcdg)_   
**Author**: [Brendon Kavanagh, Colin Reynolds, Val Robinson, Alan Ramsey, Keith Campbell, Chris Oxlade](https://github.com/marcusjobb/UsborneBooks)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)  

---

## Story

**Eek! It's Spiderwoman!**
You’ve stumbled into her web, and she’s in a teasing mood.
She has chosen a secret **letter**, and if you can guess it quickly enough, she might set you free.

To find out what letter she’s thinking of, you must give her a **word**.
If your word contains her letter, she’ll tell you so — but if not, she’ll simply giggle and tighten the web.
Take too many turns and you’ll **transform into a fly**, forever trapped in her silky trap.

---

## Pseudocode

```plaintext
START
SET goes = 0
CHOOSE a random secret letter (A-Z)
PRINT "SPIDERWOMAN HAS CHOSEN"

LOOP:
    PRINT "TRY A WORD"
    ASK player for a word
    INCREASE goes by 1
    IF word is shorter than 4 OR longer than 8 THEN
        CONTINUE LOOP (a bad word still costs a go)

    IF word contains the secret letter THEN
        PRINT "YES - IT'S ONE OF THOSE"
        ASK "DO YOU WANT TO GUESS ? (Y OR N)"
        IF answer is not N THEN
            ASK for the guess
            IF guess is the secret letter THEN
                PRINT "OK - YOU CAN GO (THIS TIME)"
            ELSE
                PRINT "YOU ARE NOW A FLY"
            END GAME
    ELSE
        PRINT "IT'S NOT IN THAT WORD"
        WAIT a moment

    IF goes is more than 15 THEN
        PRINT "YOU ARE TOO LATE"
        PRINT "YOU ARE NOW A FLY"
        END GAME
    CLEAR screen
END LOOP
```

---

## Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Set goes to 0 and choose a secret letter A-Z]
    B --> C["Print SPIDERWOMAN HAS CHOSEN"]
    C --> D[Ask for a word and add 1 to goes]
    D --> E{Length 4 to 8?}
    E -->|No, still costs a go| D
    E -->|Yes| F{Does the word contain her letter?}
    F -->|No| G["Print IT'S NOT IN THAT WORD and wait"]
    F -->|Yes| H["Print YES - IT'S ONE OF THOSE and ask if you want to guess"]
    H --> I{Answer N?}
    I -->|Yes| J
    I -->|No| K[Ask for the guess]
    K --> L{Right letter?}
    L -->|Yes| M["Print OK - YOU CAN GO"]
    L -->|No| N["Print YOU ARE NOW A FLY"]
    G --> J{More than 15 goes?}
    J -->|Yes| O["Print YOU ARE TOO LATE and YOU ARE NOW A FLY"]
    J -->|No| P[Clear the screen]
    P --> D
    M --> Z([End])
    N --> Z
    O --> Z
```

---

## Code

---

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 LET G=0
20 CLS
30 LET T=INT(RND*26+38)
40 LET T$=CHR$(T)
50 PRINT "SPIDERWOMAN"
60 PRINT "HAS CHOSEN"
70 PRINT
80 PRINT "TRY A WORD"
90 PRINT
100 PRINT
110 INPUT W$
120 LET G=G+1
130 LET L=LEN(W$)
140 IF L<4 OR L>8 THEN GOTO 70
150 LET F=0
160 FOR I=1 TO L
170 LET A$=W$(I TO I)
180 IF A$=T$ THEN LET F=1
190 NEXT I
200 IF F=1 THEN GOTO 280
210 PRINT
220 PRINT "IT'S NOT IN THAT WORD"
230 FOR A=1 TO 20
240 NEXT A
250 IF G>15 THEN GOTO 400
260 CLS
270 GOTO 70
280 PRINT "YES - IT'S ONE OF THOSE"
290 PRINT
300 PRINT "DO YOU WANT TO GUESS ? (Y OR N)"
310 INPUT R$
320 IF R$="N" THEN GOTO 250
330 PRINT
340 PRINT "WHAT IS YOUR GUESS THEN ? "
350 INPUT G$
360 IF G$<>T$ THEN GOTO 410
370 PRINT "OK - YOU CAN GO"
380 PRINT "(THIS TIME)"
390 STOP
400 PRINT "YOU ARE TOO LATE"
410 PRINT "YOU ARE NOW A FLY"
420 STOP
```

</details>

---

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Threading;

class Spiderwoman
{
    static void Main()
    {
        Random random = new Random();
        char secret = (char)('A' + random.Next(26)); // Her secret letter
        int goes = 0;

        Console.WriteLine("SPIDERWOMAN");
        Console.WriteLine("HAS CHOSEN");

        while (true)
        {
            Console.WriteLine();
            Console.WriteLine("TRY A WORD");
            Console.WriteLine();
            Console.WriteLine();
            string? word = Ask();
            if (word is null) return; // No more input: give up quietly
            goes++;

            if (word.Length < 4 || word.Length > 8)
                continue; // Like the book, a bad word still costs a go

            if (word.Contains(secret))
            {
                Console.WriteLine("YES - IT'S ONE OF THOSE");
                Console.WriteLine();
                Console.WriteLine("DO YOU WANT TO GUESS ? (Y OR N)");
                string? answer = Ask();
                if (answer is null) return;

                if (answer.Trim() != "N")
                {
                    Console.WriteLine();
                    Console.WriteLine("WHAT IS YOUR GUESS THEN ? ");
                    string? guess = Ask();
                    if (guess is null) return;

                    if (guess.Trim() == secret.ToString())
                    {
                        Console.WriteLine("OK - YOU CAN GO");
                        Console.WriteLine("(THIS TIME)");
                    }
                    else
                    {
                        Console.WriteLine("YOU ARE NOW A FLY");
                    }
                    return;
                }
            }
            else
            {
                Console.WriteLine();
                Console.WriteLine("IT'S NOT IN THAT WORD");
                Thread.Sleep(1000);
            }

            if (goes > 15)
            {
                Console.WriteLine("YOU ARE TOO LATE");
                Console.WriteLine("YOU ARE NOW A FLY");
                return;
            }

            Console.Write("\x1b[2J\x1b[H"); // Clear the screen, like CLS
        }
    }

    static string? Ask()
    {
        Console.Write("? ");
        return Console.ReadLine()?.ToUpperInvariant();
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Spider` knows her secret letter and only answers questions about it. `SpiderwomanGame` runs the goes, and the keyboard and the screen hide behind `IPlayerInput` and `IScreen`, so the game never needs to know about them (and a test never has to wait for the pause). Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same Spiderwoman.

#### Program.cs

```csharp
// Pick a seed to replay the same Spiderwoman: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new SpiderwomanGame(new Spider(random), new ConsoleInput(), new ConsoleScreen());
game.Run();
```

#### SpiderwomanGame.cs

```csharp
// The game loop: give Spiderwoman words until she admits her letter is in one.
public class SpiderwomanGame(Spider spider, IPlayerInput input, IScreen screen)
{
    private const int MinLength = 4;
    private const int MaxLength = 8;
    private const int GoesAllowed = 15;

    public void Run()
    {
        Console.WriteLine("SPIDERWOMAN");
        Console.WriteLine("HAS CHOSEN");

        for (int goes = 1; ; goes++)
        {
            Console.WriteLine();
            Console.WriteLine("TRY A WORD");
            Console.WriteLine();
            Console.WriteLine();

            string? word = input.AskForLine();
            if (word is null) return; // No more input: give up quietly

            if (word.Length < MinLength || word.Length > MaxLength)
                continue; // Like the book, a bad word still costs a go

            if (spider.FindsLetterIn(word))
            {
                Console.WriteLine("YES - IT'S ONE OF THOSE");
                Console.WriteLine();
                Console.WriteLine("DO YOU WANT TO GUESS ? (Y OR N)");

                string? answer = input.AskForLine();
                if (answer is null) return;

                if (answer != "N")
                {
                    Console.WriteLine();
                    Console.WriteLine("WHAT IS YOUR GUESS THEN ? ");

                    string? guess = input.AskForLine();
                    if (guess is null) return;

                    Finish(spider.IsHerLetter(guess) ? Ending.Escaped : Ending.WrongGuess);
                    return;
                }
            }
            else
            {
                Console.WriteLine();
                Console.WriteLine("IT'S NOT IN THAT WORD");
                screen.Pause();
            }

            if (goes > GoesAllowed)
            {
                Finish(Ending.TooLate);
                return;
            }

            screen.Clear();
        }
    }

    private static void Finish(Ending ending)
    {
        switch (ending)
        {
            case Ending.Escaped:
                Console.WriteLine("OK - YOU CAN GO");
                Console.WriteLine("(THIS TIME)");
                break;
            case Ending.WrongGuess:
                Console.WriteLine("YOU ARE NOW A FLY");
                break;
            case Ending.TooLate:
                Console.WriteLine("YOU ARE TOO LATE");
                Console.WriteLine("YOU ARE NOW A FLY");
                break;
        }
    }
}
```

#### Spider.cs

```csharp
// Spiderwoman herself. She knows one secret letter and nothing else.
public class Spider
{
    private readonly char secretLetter;

    public Spider(Random random)
    {
        secretLetter = (char)('A' + random.Next(26));
    }

    public bool FindsLetterIn(string word) => word.Contains(secretLetter);

    public bool IsHerLetter(string guess) => guess == secretLetter.ToString();
}
```

#### Ending.cs

```csharp
public enum Ending
{
    Escaped,    // The player guessed her letter
    WrongGuess, // The player guessed wrong
    TooLate,    // More than 15 goes
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "give me a line, in capitals". Where it comes from
// (keyboard, test, a very nervous fly) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    string? AskForLine();
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public string? AskForLine()
    {
        Console.Write("? ");
        return Console.ReadLine()?.Trim().ToUpperInvariant();
    }
}
```

#### IScreen.cs

```csharp
// CLS and the pause, kept out of the game so a test never has to wait.
public interface IScreen
{
    void Clear();
    void Pause();
}
```

#### ConsoleScreen.cs

```csharp
public class ConsoleScreen : IScreen
{
    public void Clear() => Console.Write("\x1b[2J\x1b[H"); // Like CLS

    public void Pause() => Thread.Sleep(1000);
}
```

</details>


---

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import random
import time

secret = chr(random.randint(ord("A"), ord("Z")))  # Her secret letter
goes = 0


def ask():
    try:
        return input("? ").upper()
    except EOFError:
        return None


print("SPIDERWOMAN")
print("HAS CHOSEN")

while True:
    print()
    print("TRY A WORD")
    print()
    print()
    word = ask()
    if word is None:
        break  # No more input: give up quietly
    goes += 1

    if len(word) < 4 or len(word) > 8:
        continue  # Like the book, a bad word still costs a go

    if secret in word:
        print("YES - IT'S ONE OF THOSE")
        print()
        print("DO YOU WANT TO GUESS ? (Y OR N)")
        answer = ask()
        if answer is None:
            break

        if answer.strip() != "N":
            print()
            print("WHAT IS YOUR GUESS THEN ? ")
            guess = ask()
            if guess is None:
                break

            if guess.strip() == secret:
                print("OK - YOU CAN GO")
                print("(THIS TIME)")
            else:
                print("YOU ARE NOW A FLY")
            break
    else:
        print()
        print("IT'S NOT IN THAT WORD")
        time.sleep(1)

    if goes > 15:
        print("YOU ARE TOO LATE")
        print("YOU ARE NOW A FLY")
        break

    print("\x1b[2J\x1b[H", end="")  # Clear the screen, like CLS
```

</details>

---

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class Spiderwoman {
    private static final Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) throws InterruptedException {
        Random random = new Random();
        char secret = (char) ('A' + random.nextInt(26)); // Her secret letter
        int goes = 0;

        System.out.println("SPIDERWOMAN");
        System.out.println("HAS CHOSEN");

        while (true) {
            System.out.println();
            System.out.println("TRY A WORD");
            System.out.println();
            System.out.println();
            String word = ask();
            if (word == null) return; // No more input: give up quietly
            goes++;

            if (word.length() < 4 || word.length() > 8)
                continue; // Like the book, a bad word still costs a go

            if (word.indexOf(secret) >= 0) {
                System.out.println("YES - IT'S ONE OF THOSE");
                System.out.println();
                System.out.println("DO YOU WANT TO GUESS ? (Y OR N)");
                String answer = ask();
                if (answer == null) return;

                if (!answer.trim().equals("N")) {
                    System.out.println();
                    System.out.println("WHAT IS YOUR GUESS THEN ? ");
                    String guess = ask();
                    if (guess == null) return;

                    if (guess.trim().equals(String.valueOf(secret))) {
                        System.out.println("OK - YOU CAN GO");
                        System.out.println("(THIS TIME)");
                    } else {
                        System.out.println("YOU ARE NOW A FLY");
                    }
                    return;
                }
            } else {
                System.out.println();
                System.out.println("IT'S NOT IN THAT WORD");
                Thread.sleep(1000);
            }

            if (goes > 15) {
                System.out.println("YOU ARE TOO LATE");
                System.out.println("YOU ARE NOW A FLY");
                return;
            }

            System.out.print("\u001b[2J\u001b[H"); // Clear the screen, like CLS
        }
    }

    private static String ask() {
        System.out.print("? ");
        System.out.flush();
        if (!scanner.hasNextLine()) return null;
        return scanner.nextLine().toUpperCase();
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same Spiderwoman.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same Spiderwoman: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        SpiderwomanGame game = new SpiderwomanGame(new Spider(random), new ConsoleInput(), new ConsoleScreen());
        game.run();
    }
}
```

#### SpiderwomanGame.java

```java
import java.util.Optional;

// The game loop: give Spiderwoman words until she admits her letter is in one.
public class SpiderwomanGame {
    private static final int MIN_LENGTH = 4;
    private static final int MAX_LENGTH = 8;
    private static final int GOES_ALLOWED = 15;

    private final Spider spider;
    private final PlayerInput input;
    private final Screen screen;

    public SpiderwomanGame(Spider spider, PlayerInput input, Screen screen) {
        this.spider = spider;
        this.input = input;
        this.screen = screen;
    }

    public void run() {
        System.out.println("SPIDERWOMAN");
        System.out.println("HAS CHOSEN");

        for (int goes = 1; ; goes++) {
            System.out.println();
            System.out.println("TRY A WORD");
            System.out.println();
            System.out.println();

            Optional<String> word = input.askForLine();
            if (word.isEmpty()) return; // No more input: give up quietly

            if (word.get().length() < MIN_LENGTH || word.get().length() > MAX_LENGTH)
                continue; // Like the book, a bad word still costs a go

            if (spider.findsLetterIn(word.get())) {
                System.out.println("YES - IT'S ONE OF THOSE");
                System.out.println();
                System.out.println("DO YOU WANT TO GUESS ? (Y OR N)");

                Optional<String> answer = input.askForLine();
                if (answer.isEmpty()) return;

                if (!answer.get().equals("N")) {
                    System.out.println();
                    System.out.println("WHAT IS YOUR GUESS THEN ? ");

                    Optional<String> guess = input.askForLine();
                    if (guess.isEmpty()) return;

                    finish(spider.isHerLetter(guess.get()) ? Ending.ESCAPED : Ending.WRONG_GUESS);
                    return;
                }
            } else {
                System.out.println();
                System.out.println("IT'S NOT IN THAT WORD");
                screen.pause();
            }

            if (goes > GOES_ALLOWED) {
                finish(Ending.TOO_LATE);
                return;
            }

            screen.clear();
        }
    }

    private static void finish(Ending ending) {
        switch (ending) {
            case ESCAPED -> {
                System.out.println("OK - YOU CAN GO");
                System.out.println("(THIS TIME)");
            }
            case WRONG_GUESS -> System.out.println("YOU ARE NOW A FLY");
            case TOO_LATE -> {
                System.out.println("YOU ARE TOO LATE");
                System.out.println("YOU ARE NOW A FLY");
            }
        }
    }
}
```

#### Spider.java

```java
import java.util.Random;

// Spiderwoman herself. She knows one secret letter and nothing else.
public class Spider {
    private final char secretLetter;

    public Spider(Random random) {
        secretLetter = (char) ('A' + random.nextInt(26));
    }

    public boolean findsLetterIn(String word) {
        return word.indexOf(secretLetter) >= 0;
    }

    public boolean isHerLetter(String guess) {
        return guess.equals(String.valueOf(secretLetter));
    }
}
```

#### Ending.java

```java
public enum Ending {
    ESCAPED,     // The player guessed her letter
    WRONG_GUESS, // The player guessed wrong
    TOO_LATE     // More than 15 goes
}
```

#### PlayerInput.java

```java
import java.util.Optional;

// The game only needs "give me a line, in capitals". Where it comes from
// (keyboard, test, a very nervous fly) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    Optional<String> askForLine();
}
```

#### ConsoleInput.java

```java
import java.util.Optional;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public Optional<String> askForLine() {
        System.out.print("? ");
        System.out.flush();

        if (!scanner.hasNextLine())
            return Optional.empty();

        return Optional.of(scanner.nextLine().trim().toUpperCase());
    }
}
```

#### Screen.java

```java
// CLS and the pause, kept out of the game so a test never has to wait.
public interface Screen {
    void clear();
    void pause();
}
```

#### ConsoleScreen.java

```java
public class ConsoleScreen implements Screen {
    @Override
    public void clear() {
        System.out.print("\u001b[2J\u001b[H"); // Like CLS
    }

    @Override
    public void pause() {
        try {
            Thread.sleep(1000);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }
}
```

</details>


---

<details>
<summary>C++</summary>
<!-- compiles ok -->

```cpp
#include <iostream>
#include <string>
#include <cctype>
#include <random>
#include <thread>
#include <chrono>

// Reads one line in capitals. Returns false when there is no more input.
bool ask(std::string& line) {
    std::cout << "? " << std::flush;
    if (!std::getline(std::cin, line)) return false;
    for (char& c : line) c = static_cast<char>(std::toupper(static_cast<unsigned char>(c)));
    return true;
}

std::string trim(const std::string& s) {
    size_t start = s.find_first_not_of(" \t\r");
    if (start == std::string::npos) return "";
    size_t end = s.find_last_not_of(" \t\r");
    return s.substr(start, end - start + 1);
}

int main() {
    std::mt19937 random(std::random_device{}());
    char secret = static_cast<char>('A' + std::uniform_int_distribution<int>(0, 25)(random)); // Her secret letter
    int goes = 0;

    std::cout << "SPIDERWOMAN\n";
    std::cout << "HAS CHOSEN\n";

    while (true) {
        std::cout << "\nTRY A WORD\n\n\n";
        std::string word;
        if (!ask(word)) return 0; // No more input: give up quietly
        goes++;

        if (word.length() < 4 || word.length() > 8)
            continue; // Like the book, a bad word still costs a go

        if (word.find(secret) != std::string::npos) {
            std::cout << "YES - IT'S ONE OF THOSE\n\n";
            std::cout << "DO YOU WANT TO GUESS ? (Y OR N)\n";
            std::string answer;
            if (!ask(answer)) return 0;

            if (trim(answer) != "N") {
                std::cout << "\nWHAT IS YOUR GUESS THEN ? \n";
                std::string guess;
                if (!ask(guess)) return 0;

                if (trim(guess) == std::string(1, secret)) {
                    std::cout << "OK - YOU CAN GO\n";
                    std::cout << "(THIS TIME)\n";
                } else {
                    std::cout << "YOU ARE NOW A FLY\n";
                }
                return 0;
            }
        } else {
            std::cout << "\nIT'S NOT IN THAT WORD\n";
            std::this_thread::sleep_for(std::chrono::seconds(1));
        }

        if (goes > 15) {
            std::cout << "YOU ARE TOO LATE\n";
            std::cout << "YOU ARE NOW A FLY\n";
            return 0;
        }

        std::cout << "\x1b[2J\x1b[H"; // Clear the screen, like CLS
    }
}
```

</details>

---

## Explanation

Spiderwoman secretly picks one letter from **A** to **Z**.
Each go you type a word of 4 to 8 letters, and she tells you whether her letter is in it.
A word of the wrong length is thrown back, but it still counts as a go: the book's program adds 1 to `G` before it checks the length.

When her letter is in your word you may stop and guess it. Anything but `N` counts as a yes.
Guess right and she lets you go. Guess wrong and you become a fly.
Use more than 15 goes, so the sixteenth, and you are too late.

A few things about the original:

- The listing in the book is the ZX81 listing. The lines marked with symbols are the changes for other computers, so there are no extra lines to add for the ZX81.
- `T=INT(RND*26+38)` picks a ZX81 character code. On a ZX81 the codes 38 to 63 are the letters A to Z. The other computers use 65 to 90, which is why the book has conversion lines for them.
- `FOR A=1 TO 20` is a pause, and on a ZX81 it is very short. The conversions wait one second.
- `INPUT` on a ZX81 types in capitals, so the conversions turn what you type into capitals too.

---

## Challenges

1. **Double Chance Rule** – Allow two guesses if the letter is in your word, but lose five turns if wrong.
2. **Spiderweb Timer** – Add a countdown that shortens with every failed guess.
3. **Hint System** – Let Spiderwoman reveal whether her letter is before or after the first letter of your word.
4. **Sound & Color** – Add eerie effects for success and failure.
5. **Word Trap Mode** – If you repeat a word, she automatically wins!

---

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s.
The books are free to download for personal or educational use from
[Usborne’s Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books).
Programs and adaptations may **not** be used for commercial purposes.

Return to [Creepy Computer Games](./).
