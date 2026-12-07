# Morse Coder

**Book**: _[Computer Spy Games](https://drive.google.com/file/d/0Bxv0SsvibDMTdGY0VEQzSGZnelU/view?resourcekey=0-twRy7ZBMfpwWVPpIrYm3rA)_  

**Author**: [Jenny Tyler and Chris Oxlade](https://github.com/marcusjobb/UsborneBooks)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)  

## Story

If you want to be a really successful spy, you need to know how to send, receive and, of course, intercept messages in Morse Code. This program will help you learn. If you have never used Morse Code before, you will need to make yourself a chart of letters and their Morse equivalents.

In Morse Code, each letter is represented by a series of long and short sounds or flashes. This program uses a flashing star. It will give you the code for a letter and then ask you which it was. You will have to watch carefully to pick out the long and short flashes and remember them.

## Pseudocode

```plaintext
ASK for a level (1 = fast, 5 = slow), ask again if it is not a number
LOOP forever
    CLEAR the screen, print "GET READY" and wait
    PICK a random letter A-Z
    LOOK UP its Morse code (dots and dashes)
    FOR each symbol in the code
        SHOW a star, keep it for 1 unit (dot) or 3 units (dash)
        ERASE the star and wait 1 unit
    CLEAR the screen and ask the player to type the letter
    IF correct THEN print "CORRECT"
    ELSE print "NO. THE ANSWER IS :" and the letter
    WAIT a moment
END LOOP
```

## Flowchart

```mermaid
flowchart TD
    Start --> Level[Ask for level]
    Level --> Valid{A number?}
    Valid -->|No| Level
    Valid -->|Yes| Ready[Clear screen, GET READY, wait]
    Ready --> Pick[Pick a random letter]
    Pick --> Lookup[Look up its Morse code]
    Lookup --> Flash[Flash the star for each dot and dash]
    Flash --> Ask[Ask player to type the letter]
    Ask --> Check{Correct?}
    Check -->|Yes| Correct["Print: CORRECT"]
    Check -->|No| Wrong["Print: NO. THE ANSWER IS :letter"]
    Correct --> Wait[Wait a moment]
    Wrong --> Wait
    Wait --> Ready
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- zx81 ok -->

```basic
10 LET M$=".-  -...-.-.-.. .   ..-.--. ......  .----.- .-..--  -.  --- .--.--.-.-. ... -   ..- ...-.-- -..--.----.."
20 LET L$="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
30 LET S=30
40 RAND 0
50 CLS
60 PRINT
70 PRINT "MORSE TESTER"
80 PRINT
90 PRINT "WHAT LEVEL ?"
100 PRINT
110 PRINT "(1=FAST)"
120 PRINT "(5=SLOW)"
130 INPUT A$
140 IF LEN A$<1 THEN GOTO 130
150 IF LEN A$>2 THEN GOTO 130
160 LET P=0
170 FOR I=1 TO LEN A$
180 IF A$(I)<"0" OR A$(I)>"9" THEN GOTO 130
190 LET P=P*10+CODE A$(I)-28
200 NEXT I
210 IF P<1 THEN GOTO 130
220 LET P=P*S
230 CLS
240 PRINT
250 PRINT "GET READY"
260 FOR T=1 TO 20*S
270 NEXT T
280 LET Q=INT (RND*26)+1
290 LET Q$=L$(Q)
300 LET F$=M$(Q*4-3 TO Q*4)
310 FOR J=1 TO 4
320 IF F$(J)=" " THEN GOTO 380
330 LET K=1
340 IF F$(J)="-" THEN LET K=3
350 GOSUB 500
360 LET K=1
370 GOSUB 510
380 NEXT J
390 CLS
400 PRINT
410 PRINT "TYPE IN YOUR ANSWER"
420 INPUT X$
430 IF X$=Q$ THEN PRINT "CORRECT"
440 IF X$<>Q$ THEN PRINT "NO. THE ANSWER IS :";Q$
450 FOR T=1 TO 30*S
460 NEXT T
470 GOTO 230
500 PRINT AT 10,10;"*"
510 FOR T=1 TO P*K
515 NEXT T
520 PRINT AT 10,10;" "
530 RETURN
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Globalization;
using System.Threading;

class MorseCoder
{
    // A to Z, in order, like the DATA lines in the book
    static readonly string[] Morse = {
        ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---",
        "-.-", ".-..", "--", "-.", "---", ".--.", "--.-", ".-.", "...", "-",
        "..-", "...-", ".--", "-..-", "-.--", "--.."
    };
    // The book counts empty FOR loops. We let one loop take 5 ms.
    const int S = 30;
    const int LoopMs = 5;
    static Random rnd = new Random();

    static void Main()
    {
        ClearScreen();
        Console.WriteLine("\nMORSE TESTER");
        int? level = AskLevel();
        if (level is null) return; // No more input: give up quietly
        int dotMs = level.Value * S * LoopMs;   // P=P*S

        while (true)
        {
            ClearScreen();
            Console.WriteLine("\nGET READY");
            Thread.Sleep(20 * S * LoopMs);   // FOR T=1 TO 20*S

            char letter = (char)('A' + rnd.Next(26));
            Flash(Morse[letter - 'A'], dotMs);

            ClearScreen();
            Console.WriteLine("\nTYPE IN YOUR ANSWER");
            Console.Write("? ");
            string? answer = Console.ReadLine();
            if (answer is null) return;

            if (answer.Trim().ToUpperInvariant() == letter.ToString())
                Console.WriteLine("CORRECT");
            else
                Console.WriteLine($"NO. THE ANSWER IS :{letter}");
            Thread.Sleep(30 * S * LoopMs);   // FOR T=1 TO 30*S
        }
    }

    // Returns null when there is no more input
    static int? AskLevel()
    {
        while (true)
        {
            Console.WriteLine("\nWHAT LEVEL ?");
            Console.WriteLine("\n(1=FAST)");
            Console.WriteLine("(5=SLOW)");
            Console.Write("? ");
            string? line = Console.ReadLine();
            if (line is null) return null;

            if (int.TryParse(line.Trim(), NumberStyles.None, CultureInfo.InvariantCulture, out int level) && level >= 1 && level <= 99)
                return level;
        }
    }

    // The star is on for 1 unit (dot) or 3 units (dash), then off for 1 unit
    static void Flash(string code, int dotMs)
    {
        Console.Write("\n          ");
        foreach (char c in code)
        {
            Console.Write("*");
            Thread.Sleep(c == '.' ? dotMs : dotMs * 3);
            Console.Write("\b \b");
            Thread.Sleep(dotMs);
        }
        Console.WriteLine();
    }

    static void ClearScreen() => Console.Write("\x1b[2J\x1b[H");
}
```

</details>


<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game split into small classes. The game loop lives in `MorseCoder`, the table in `MorseTable`, the flashing star in `FlashDisplay` and input behind `IPlayerInput`. Pass a seed (`dotnet run 7`) to get the same letters every time.

#### Program.cs

```csharp
// Usage: dotnet run [seed]   (the same seed gives the same letters)
int? seed = args.Length > 0 && int.TryParse(args[0], out int s) ? s : null;
var game = new MorseCoder(new ConsoleInput(), new Random(seed ?? Environment.TickCount));
game.Run();
```

#### MorseCoder.cs

```csharp
using System.Globalization;

public class MorseCoder
{
    private readonly IPlayerInput _input;
    private readonly Random _random;
    private readonly FlashDisplay _display = new();

    public MorseCoder(IPlayerInput input, Random random)
    {
        _input = input;
        _random = random;
    }

    public void Run()
    {
        _display.Clear();
        Console.WriteLine("\nMORSE TESTER");
        int? level = AskLevel();
        if (level is null) return; // No more input: give up quietly
        int dotMs = FlashDisplay.Pause(level.Value * FlashDisplay.S);

        while (true)
        {
            _display.Clear();
            Console.WriteLine("\nGET READY");
            Thread.Sleep(FlashDisplay.Pause(20 * FlashDisplay.S));

            char letter = (char)('A' + _random.Next(26));
            _display.Flash(MorseTable.CodeFor(letter), dotMs);

            _display.Clear();
            Console.WriteLine("\nTYPE IN YOUR ANSWER");
            Console.Write("? ");
            string? answer = _input.ReadLine();
            if (answer is null) return;

            if (answer.Trim().ToUpperInvariant() == letter.ToString())
                Console.WriteLine("CORRECT");
            else
                Console.WriteLine($"NO. THE ANSWER IS :{letter}");
            Thread.Sleep(FlashDisplay.Pause(30 * FlashDisplay.S));
        }
    }

    private int? AskLevel()
    {
        while (true)
        {
            Console.WriteLine("\nWHAT LEVEL ?");
            Console.WriteLine("\n(1=FAST)");
            Console.WriteLine("(5=SLOW)");
            Console.Write("? ");
            string? line = _input.ReadLine();
            if (line is null) return null;

            if (int.TryParse(line.Trim(), NumberStyles.None, CultureInfo.InvariantCulture, out int level)
                && level >= 1 && level <= 99)
                return level;
        }
    }
}
```

#### MorseTable.cs

```csharp
public static class MorseTable
{
    // A to Z, in order, like the DATA lines in the book
    private static readonly string[] Codes =
    {
        ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---",
        "-.-", ".-..", "--", "-.", "---", ".--.", "--.-", ".-.", "...", "-",
        "..-", "...-", ".--", "-..-", "-.--", "--.."
    };

    public static string CodeFor(char letter) => Codes[letter - 'A'];
}
```

#### FlashDisplay.cs

```csharp
// Shows a Morse code as a flashing star
public class FlashDisplay
{
    // The book counts empty FOR loops. We let one loop take 5 ms.
    public const int S = 30;
    private const int LoopMs = 5;

    public static int Pause(int loops) => loops * LoopMs;

    public void Clear() => Console.Write("\x1b[2J\x1b[H");

    // The star is on for 1 unit (dot) or 3 units (dash), then off for 1 unit
    public void Flash(string code, int dotMs)
    {
        Console.Write("\n          ");
        foreach (char c in code)
        {
            Console.Write("*");
            Thread.Sleep(c == '.' ? dotMs : dotMs * 3);
            Console.Write("\b \b");
            Thread.Sleep(dotMs);
        }
        Console.WriteLine();
    }
}
```

#### IPlayerInput.cs

```csharp
public interface IPlayerInput
{
    // Returns null when there is no more input
    string? ReadLine();
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public string? ReadLine() => Console.ReadLine();
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import random
import time

# A to Z, in order, like the DATA lines in the book
MORSE = [
    ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---",
    "-.-", ".-..", "--", "-.", "---", ".--.", "--.-", ".-.", "...", "-",
    "..-", "...-", ".--", "-..-", "-.--", "--..",
]
# The book counts empty FOR loops. We let one loop take 5 ms.
S = 30
LOOP = 0.005


def clear_screen():
    print("\x1b[2J\x1b[H", end="", flush=True)


def ask_level():
    while True:
        print("\nWHAT LEVEL ?")
        print("\n(1=FAST)")
        print("(5=SLOW)")
        answer = input("? ").strip()
        if answer.isascii() and answer.isdigit() and 1 <= int(answer) <= 99:
            return int(answer)


def flash(code, dot):
    """The star is on for 1 unit (dot) or 3 units (dash), then off for 1 unit."""
    print("\n          ", end="", flush=True)
    for ch in code:
        print("*", end="", flush=True)
        time.sleep(dot if ch == "." else dot * 3)
        print("\b \b", end="", flush=True)
        time.sleep(dot)
    print()


def morse_coder():
    clear_screen()
    print("\nMORSE TESTER")
    dot = ask_level() * S * LOOP  # P=P*S

    while True:
        clear_screen()
        print("\nGET READY")
        time.sleep(20 * S * LOOP)  # FOR T=1 TO 20*S

        letter = chr(ord("A") + random.randint(0, 25))
        flash(MORSE[ord(letter) - ord("A")], dot)

        clear_screen()
        print("\nTYPE IN YOUR ANSWER")
        answer = input("? ").strip().upper()
        if answer == letter:
            print("CORRECT")
        else:
            print(f"NO. THE ANSWER IS :{letter}")
        time.sleep(30 * S * LOOP)  # FOR T=1 TO 30*S


if __name__ == "__main__":
    try:
        morse_coder()
    except EOFError:
        pass  # No more input: give up quietly
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class MorseCoder {
    // A to Z, in order, like the DATA lines in the book
    static final String[] MORSE = {
        ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---",
        "-.-", ".-..", "--", "-.", "---", ".--.", "--.-", ".-.", "...", "-",
        "..-", "...-", ".--", "-..-", "-.--", "--.."
    };
    // The book counts empty FOR loops. We let one loop take 5 ms.
    static final int S = 30;
    static final int LOOP_MS = 5;
    static Random rnd = new Random();
    static Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) throws InterruptedException {
        clearScreen();
        System.out.println("\nMORSE TESTER");
        Integer level = askLevel();
        if (level == null) return; // No more input: give up quietly
        int dotMs = level * S * LOOP_MS;   // P=P*S

        while (true) {
            clearScreen();
            System.out.println("\nGET READY");
            Thread.sleep(20 * S * LOOP_MS);   // FOR T=1 TO 20*S

            char letter = (char) ('A' + rnd.nextInt(26));
            flash(MORSE[letter - 'A'], dotMs);

            clearScreen();
            System.out.println("\nTYPE IN YOUR ANSWER");
            System.out.print("? ");
            if (!scanner.hasNextLine()) return;
            String answer = scanner.nextLine().trim().toUpperCase();

            if (answer.equals(String.valueOf(letter)))
                System.out.println("CORRECT");
            else
                System.out.println("NO. THE ANSWER IS :" + letter);
            Thread.sleep(30 * S * LOOP_MS);   // FOR T=1 TO 30*S
        }
    }

    // Returns null when there is no more input
    static Integer askLevel() {
        while (true) {
            System.out.println("\nWHAT LEVEL ?");
            System.out.println("\n(1=FAST)");
            System.out.println("(5=SLOW)");
            System.out.print("? ");
            if (!scanner.hasNextLine()) return null;
            String answer = scanner.nextLine().trim();
            if (answer.matches("[0-9]{1,2}") && Integer.parseInt(answer) >= 1)
                return Integer.parseInt(answer);
        }
    }

    // The star is on for 1 unit (dot) or 3 units (dash), then off for 1 unit
    static void flash(String code, int dotMs) throws InterruptedException {
        System.out.print("\n          ");
        System.out.flush();
        for (char c : code.toCharArray()) {
            System.out.print("*");
            System.out.flush();
            Thread.sleep(c == '.' ? dotMs : dotMs * 3L);
            System.out.print("\b \b");
            System.out.flush();
            Thread.sleep(dotMs);
        }
        System.out.println();
    }

    static void clearScreen() {
        System.out.print("\033[2J\033[H");
        System.out.flush();
    }
}
```

</details>


<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same game split into small classes. The game loop lives in `MorseCoder`, the table in `MorseTable`, the flashing star in `FlashDisplay` and input behind `PlayerInput`. Pass a seed (`java Main 7`) to get the same letters every time.

#### Main.java

```java
import java.util.Random;

// Usage: java Main [seed]   (the same seed gives the same letters)
public class Main {
    public static void main(String[] args) {
        Random random;
        try {
            random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();
        } catch (NumberFormatException e) {
            random = new Random();
        }
        new MorseCoder(new ConsolePlayerInput(), random).run();
    }
}
```

#### MorseCoder.java

```java
import java.util.Optional;
import java.util.Random;

public class MorseCoder {
    private final PlayerInput input;
    private final Random random;
    private final FlashDisplay display = new FlashDisplay();

    public MorseCoder(PlayerInput input, Random random) {
        this.input = input;
        this.random = random;
    }

    public void run() {
        display.clear();
        System.out.println("\nMORSE TESTER");
        Optional<Integer> level = askLevel();
        if (level.isEmpty()) return; // No more input: give up quietly
        int dotMs = FlashDisplay.pause(level.get() * FlashDisplay.S);

        while (true) {
            display.clear();
            System.out.println("\nGET READY");
            FlashDisplay.sleep(FlashDisplay.pause(20 * FlashDisplay.S));

            char letter = (char) ('A' + random.nextInt(26));
            display.flash(MorseTable.codeFor(letter), dotMs);

            display.clear();
            System.out.println("\nTYPE IN YOUR ANSWER");
            System.out.print("? ");
            Optional<String> answer = input.readLine();
            if (answer.isEmpty()) return;

            if (answer.get().trim().toUpperCase().equals(String.valueOf(letter)))
                System.out.println("CORRECT");
            else
                System.out.println("NO. THE ANSWER IS :" + letter);
            FlashDisplay.sleep(FlashDisplay.pause(30 * FlashDisplay.S));
        }
    }

    private Optional<Integer> askLevel() {
        while (true) {
            System.out.println("\nWHAT LEVEL ?");
            System.out.println("\n(1=FAST)");
            System.out.println("(5=SLOW)");
            System.out.print("? ");
            Optional<String> line = input.readLine();
            if (line.isEmpty()) return Optional.empty();

            String text = line.get().trim();
            if (text.matches("[0-9]{1,2}") && Integer.parseInt(text) >= 1)
                return Optional.of(Integer.parseInt(text));
        }
    }
}
```

#### MorseTable.java

```java
public final class MorseTable {
    // A to Z, in order, like the DATA lines in the book
    private static final String[] CODES = {
        ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---",
        "-.-", ".-..", "--", "-.", "---", ".--.", "--.-", ".-.", "...", "-",
        "..-", "...-", ".--", "-..-", "-.--", "--.."
    };

    private MorseTable() {}

    public static String codeFor(char letter) {
        return CODES[letter - 'A'];
    }
}
```

#### FlashDisplay.java

```java
// Shows a Morse code as a flashing star
public class FlashDisplay {
    // The book counts empty FOR loops. We let one loop take 5 ms.
    public static final int S = 30;
    private static final int LOOP_MS = 5;

    public static int pause(int loops) {
        return loops * LOOP_MS;
    }

    public void clear() {
        System.out.print("\033[2J\033[H");
        System.out.flush();
    }

    // The star is on for 1 unit (dot) or 3 units (dash), then off for 1 unit
    public void flash(String code, int dotMs) {
        System.out.print("\n          ");
        System.out.flush();
        for (char c : code.toCharArray()) {
            System.out.print("*");
            System.out.flush();
            sleep(c == '.' ? dotMs : dotMs * 3);
            System.out.print("\b \b");
            System.out.flush();
            sleep(dotMs);
        }
        System.out.println();
    }

    public static void sleep(int ms) {
        try {
            Thread.sleep(ms);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }
}
```

#### PlayerInput.java

```java
import java.util.Optional;

public interface PlayerInput {
    // Empty when there is no more input
    Optional<String> readLine();
}
```

#### ConsolePlayerInput.java

```java
import java.util.Optional;
import java.util.Scanner;

public class ConsolePlayerInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public Optional<String> readLine() {
        return scanner.hasNextLine() ? Optional.of(scanner.nextLine()) : Optional.empty();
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
#include <cstdlib>
#include <ctime>
#include <cctype>
#include <thread>
#include <chrono>

// A to Z, in order, like the DATA lines in the book
const std::string MORSE[26] = {
    ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---",
    "-.-", ".-..", "--", "-.", "---", ".--.", "--.-", ".-.", "...", "-",
    "..-", "...-", ".--", "-..-", "-.--", "--.."
};
// The book counts empty FOR loops. We let one loop take 5 ms.
const int S = 30;
const int LOOP_MS = 5;

void sleepMs(int ms) {
    std::this_thread::sleep_for(std::chrono::milliseconds(ms));
}

void clearScreen() {
    std::cout << "\x1b[2J\x1b[H" << std::flush;
}

std::string trim(std::string text) {
    text.erase(0, text.find_first_not_of(" \t\r"));
    text.erase(text.find_last_not_of(" \t\r") + 1);
    return text;
}

// Returns false when there is no more input
bool askLevel(int& level) {
    while (true) {
        std::cout << "\nWHAT LEVEL ?" << std::endl;
        std::cout << "\n(1=FAST)" << std::endl;
        std::cout << "(5=SLOW)" << std::endl;
        std::cout << "? ";
        std::string line;
        if (!std::getline(std::cin, line)) return false;

        line = trim(line);
        bool digits = !line.empty() && line.size() <= 2;
        for (char c : line)
            if (!std::isdigit(static_cast<unsigned char>(c))) digits = false;
        if (digits && std::stoi(line) >= 1) {
            level = std::stoi(line);
            return true;
        }
    }
}

// The star is on for 1 unit (dot) or 3 units (dash), then off for 1 unit
void flash(const std::string& code, int dotMs) {
    std::cout << "\n          " << std::flush;
    for (char c : code) {
        std::cout << "*" << std::flush;
        sleepMs(c == '.' ? dotMs : dotMs * 3);
        std::cout << "\b \b" << std::flush;
        sleepMs(dotMs);
    }
    std::cout << std::endl;
}

int main() {
    srand(static_cast<unsigned>(time(0)));

    clearScreen();
    std::cout << "\nMORSE TESTER" << std::endl;
    int level;
    if (!askLevel(level)) return 0; // No more input: give up quietly
    int dotMs = level * S * LOOP_MS;   // P=P*S

    while (true) {
        clearScreen();
        std::cout << "\nGET READY" << std::endl;
        sleepMs(20 * S * LOOP_MS);   // FOR T=1 TO 20*S

        char letter = static_cast<char>('A' + rand() % 26);
        flash(MORSE[letter - 'A'], dotMs);

        clearScreen();
        std::cout << "\nTYPE IN YOUR ANSWER" << std::endl;
        std::cout << "? ";
        std::string answer;
        if (!std::getline(std::cin, answer)) return 0;
        answer = trim(answer);
        for (char& c : answer) c = static_cast<char>(std::toupper(static_cast<unsigned char>(c)));

        if (answer.size() == 1 && answer[0] == letter)
            std::cout << "CORRECT" << std::endl;
        else
            std::cout << "NO. THE ANSWER IS :" << letter << std::endl;
        sleepMs(30 * S * LOOP_MS);   // FOR T=1 TO 30*S
    }
}
```

</details>

## Explanation

A random letter's Morse code flashes on screen, timed to the speed level you chose, and you have to type which letter it was. Watch the pattern of short and long flashes carefully — a dash lasts three times as long as a dot, and a pause of one dot separates the flashes. The level is a multiplier: level 1 is fast, level 5 is five times slower. The program asks again if you type something that is not a number, and it stops quietly if the input ends.

The ZX-81 BASIC listing is converted by hand from the book's standard BASIC for a real ZX-81, and was run on the real ZX-81 ROM in the ZEsarUX emulator. The real changes: one statement per line (no `:`), `DATA`/`READ` replaced by one string `M$` that holds the 26 codes padded to four characters each (cut out with `M$(Q*4-3 TO Q*4)`), `RND(1)` and `CHR$` replaced by `INT (RND*26)+1` and a letter lookup in `L$`, `MID$` replaced by `F$(J)`, `TAB(10,10)` replaced by `PRINT AT 10,10;`, and `RAND 0` added so the letters differ on every start. The level is read as text and checked, so it asks again for anything that is not a number from 1 to 99, as the other versions do.

## Challenges

1. **Scoring**: Add a scoring routine, as the book itself suggests — the Robospy program should give you an idea of how to do it.
2. **Sound**: Add sound as well as, or instead of, the flashing star.
3. **Reverse mode**: Show the letter and ask the player to type the Morse code back.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spy Games](./).
