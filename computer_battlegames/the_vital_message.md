# The Vital Message

**Book**: _[Computer Battlegames](https://drive.google.com/file/d/0Bxv0SsvibDMTVUExUjFhTURCSU0/view?usp=sharing&resourcekey=0-v2liG0G60g8b7DXjJtDBXg)_   
**Author**:  [Usborne Publishing](https://usborne.com/)    
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

You are a laser communications operator. Your job is to intercept robot messages and relay them to Command HQ. A vital code message is expected. If you relay it correctly, the Robot attack will be crushed.

This game tests your skill at remembering a group of letters which you see for only a very short time. The computer will ask you for a difficulty from 4 to 10. When you have typed in your answer, letters will appear top left of your screen and disappear again fairly quickly. Memorize them and then type them into the computer and see if you were right.

## Pseudocode

```plaintext
START
Clear screen
Display game title
Prompt player for difficulty level (4-10)
Validate difficulty level
Generate random message of given length
Clear screen
Display the generated message
Pause for a few seconds
Clear screen
Prompt player to input the message
Compare player input with the original message
IF input matches THEN
    Display success message
    End game
ELSE
    Display failure message
    Show correct message
    End game
END
```

## Flowchart

```mermaid
flowchart TD
    Start --> ClearScreen["Clear screen"]
    ClearScreen --> Title["Display game title"]
    Title --> Difficulty["Prompt player for difficulty level"]
    Difficulty --> Validate["Validate difficulty level"]
    Validate --> Generate["Generate random message"]
    Generate --> ShowMessage["Display the generated message"]
    ShowMessage --> Pause["Pause for a few seconds"]
    Pause --> ClearScreen2["Clear screen"]
    ClearScreen2 --> InputMessage["Prompt player to input the message"]
    InputMessage --> Compare["Compare input with original message"]
    Compare -->|Match| Success["Display success message"]
    Compare -->|No Match| Failure["Display failure message"]
    Success --> End["End game"]
    Failure --> ShowCorrect["Show correct message"]
    ShowCorrect --> End
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 CLS
20 PRINT "VITAL MESSAGE"
30 PRINT
40 PRINT "HOW DIFFICULT? (4-10)"
50 INPUT D
60 IF D<4 OR D>10 THEN GOTO 40
70 LET M$=""
80 FOR I=1 TO D
90 LET M$=M$+CHR$(INT(RND*26+38))
100 NEXT I
110 CLS
120 PRINT "SEND THIS MESSAGE:"
130 PRINT
140 PRINT M$
150 FOR I=1 TO D*8
160 NEXT I
170 CLS
180 INPUT N$
190 IF N$=M$ THEN GOTO 240
200 PRINT "YOU GOT IT WRONG"
210 PRINT "YOU SHOULD HAVE SENT:"
220 PRINT M$
230 GOTO 260
240 PRINT "MESSAGE CORRECT"
250 PRINT "THE WAR IS OVER"
260 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Text;

class Program
{
    static void Main()
    {
        ClearScreen();
        Console.WriteLine("VITAL MESSAGE");
        Console.WriteLine();

        int difficulty;
        while (true)
        {
            Console.WriteLine("HOW DIFFICULT? (4-10)");
            string? line = Console.ReadLine();
            if (line is null) return; // No more input: give up quietly

            if (int.TryParse(line, out difficulty) && difficulty >= 4 && difficulty <= 10)
                break;
        }

        string message = GenerateMessage(difficulty);
        ClearScreen();
        Console.WriteLine("SEND THIS MESSAGE:");
        Console.WriteLine();
        Console.WriteLine(message);

        System.Threading.Thread.Sleep(difficulty * 1000); // The message stays on screen for a while
        ClearScreen();

        Console.WriteLine("Enter the message:");
        string? userInput = Console.ReadLine();
        if (userInput is null) return;

        if (userInput.Trim().ToUpper() == message)
        {
            Console.WriteLine("MESSAGE CORRECT");
            Console.WriteLine("THE WAR IS OVER");
        }
        else
        {
            Console.WriteLine("YOU GOT IT WRONG");
            Console.WriteLine("YOU SHOULD HAVE SENT:");
            Console.WriteLine(message);
        }
    }

    static string GenerateMessage(int length)
    {
        StringBuilder sb = new StringBuilder();
        Random rand = new Random();
        for (int i = 0; i < length; i++)
        {
            char letter = (char)(rand.Next(26) + 'A'); // Random letter A-Z
            sb.Append(letter);
        }
        return sb.ToString();
    }

    // ANSI escape code: clear the screen and move the cursor to the top
    static void ClearScreen() => Console.Write("\x1b[2J\x1b[H");
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `SecretMessage` makes the message and decides what counts as correct. The keyboard hides behind `IPlayerInput` and the screen behind `IScreen`, so a test could flash the message without waiting ten seconds. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to get the same message every time.

#### Program.cs

```csharp
// Pick a seed to replay the same message: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new VitalMessageGame(random, new ConsoleInput(), new ConsoleScreen());
game.Run();
```

#### VitalMessageGame.cs

```csharp
// The game loop: pick a difficulty, flash the message, check what was sent.
public class VitalMessageGame(Random random, IPlayerInput input, IScreen screen)
{
    private const int EasiestLength = 4;
    private const int HardestLength = 10;

    public void Run()
    {
        screen.Clear();
        screen.Show("VITAL MESSAGE\n");

        int? difficulty = input.AskForNumber(
            $"HOW DIFFICULT? ({EasiestLength}-{HardestLength})",
            number => number >= EasiestLength && number <= HardestLength);
        if (difficulty is null) return; // No more input: give up quietly

        SecretMessage message = SecretMessage.Random(random, difficulty.Value);
        screen.Flash($"SEND THIS MESSAGE:\n\n{message.Text}", seconds: difficulty.Value);

        string? sent = input.AskForText("Enter the message:");
        if (sent is null) return;

        if (message.Matches(sent))
        {
            screen.Show("MESSAGE CORRECT");
            screen.Show("THE WAR IS OVER");
        }
        else
        {
            screen.Show("YOU GOT IT WRONG");
            screen.Show("YOU SHOULD HAVE SENT:");
            screen.Show(message.Text);
        }
    }
}
```

#### SecretMessage.cs

```csharp
// A random message of capital letters, and the rule for when it was sent correctly.
public class SecretMessage
{
    public string Text { get; }

    private SecretMessage(string text)
    {
        Text = text;
    }

    public static SecretMessage Random(Random random, int length)
    {
        var letters = new char[length];
        for (int i = 0; i < length; i++)
            letters[i] = (char)('A' + random.Next(26));

        return new SecretMessage(new string(letters));
    }

    // Spaces and lower case don't matter. The ZX81 only had capitals anyway.
    public bool Matches(string attempt) => attempt.Trim().ToUpper() == Text;
}
```

#### IPlayerInput.cs

```csharp
// The game only asks for numbers and text. Where they come from
// (keyboard, test, a spy on the other side) is somebody else's problem.
public interface IPlayerInput
{
    // Both return null when there is no more input
    int? AskForNumber(string question, Func<int, bool> isAllowed);
    string? AskForText(string question);
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public int? AskForNumber(string question, Func<int, bool> isAllowed)
    {
        while (true)
        {
            string? answer = AskForText(question);
            if (answer is null)
                return null;

            if (int.TryParse(answer, out int number) && isAllowed(number))
                return number;
        }
    }

    public string? AskForText(string question)
    {
        Console.WriteLine(question);
        return Console.ReadLine();
    }
}
```

#### IScreen.cs

```csharp
// Everything the game shows. A test can swap this for a screen
// that doesn't make you wait ten seconds.
public interface IScreen
{
    void Clear();
    void Show(string text);
    void Flash(string text, int seconds);
}
```

#### ConsoleScreen.cs

```csharp
public class ConsoleScreen : IScreen
{
    // ANSI escape code: clear the screen and move the cursor to the top
    public void Clear() => Console.Write("\x1b[2J\x1b[H");

    public void Show(string text) => Console.WriteLine(text);

    // Show the text, wait, then wipe it so it has to be remembered
    public void Flash(string text, int seconds)
    {
        Clear();
        Show(text);
        Thread.Sleep(seconds * 1000);
        Clear();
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


def main():
    clear_screen()
    print("VITAL MESSAGE")
    print()

    while True:
        try:
            answer = input("HOW DIFFICULT? (4-10)\n")
        except EOFError:
            return  # No more input: give up quietly
        if answer.strip().isdigit() and 4 <= int(answer) <= 10:
            difficulty = int(answer)
            break

    message = generate_message(difficulty)
    clear_screen()
    print("SEND THIS MESSAGE:")
    print()
    print(message, flush=True)
    time.sleep(difficulty)  # The message stays on screen for a while
    clear_screen()

    try:
        user_input = input("Enter the message:\n")
    except EOFError:
        return

    if user_input.strip().upper() == message:
        print("MESSAGE CORRECT")
        print("THE WAR IS OVER")
    else:
        print("YOU GOT IT WRONG")
        print("YOU SHOULD HAVE SENT:")
        print(message)


def generate_message(length):
    return ''.join(chr(random.randint(ord('A'), ord('Z'))) for _ in range(length))


def clear_screen():
    # ANSI escape code: clear the screen and move the cursor to the top
    print("\x1b[2J\x1b[H", end="")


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

public class VitalMessage {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        Random random = new Random();

        clearScreen();
        System.out.println("VITAL MESSAGE");
        System.out.println();

        int difficulty;
        while (true) {
            System.out.println("HOW DIFFICULT? (4-10)");
            if (!scanner.hasNextLine()) return; // No more input: give up quietly

            try {
                difficulty = Integer.parseInt(scanner.nextLine().trim());
                if (difficulty >= 4 && difficulty <= 10) break;
            } catch (NumberFormatException ignored) {
                // Not a number: ask again
            }
        }

        String message = generateMessage(difficulty, random);
        clearScreen();
        System.out.println("SEND THIS MESSAGE:");
        System.out.println();
        System.out.println(message);

        try {
            Thread.sleep(difficulty * 1000L); // The message stays on screen for a while
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
        clearScreen();

        System.out.println("Enter the message:");
        if (!scanner.hasNextLine()) return;
        String userInput = scanner.nextLine().trim().toUpperCase();

        if (userInput.equals(message)) {
            System.out.println("MESSAGE CORRECT");
            System.out.println("THE WAR IS OVER");
        } else {
            System.out.println("YOU GOT IT WRONG");
            System.out.println("YOU SHOULD HAVE SENT:");
            System.out.println(message);
        }
    }

    private static String generateMessage(int length, Random random) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < length; i++) {
            char letter = (char) (random.nextInt(26) + 'A'); // Random letter A-Z
            sb.append(letter);
        }
        return sb.toString();
    }

    // ANSI escape code: clear the screen and move the cursor to the top
    private static void clearScreen() {
        System.out.print("\033[2J\033[H");
        System.out.flush();
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to get the same message every time.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same message: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        VitalMessageGame game = new VitalMessageGame(random, new ConsoleInput(), new ConsoleScreen());
        game.run();
    }
}
```

#### VitalMessageGame.java

```java
import java.util.Optional;
import java.util.Random;

// The game loop: pick a difficulty, flash the message, check what was sent.
public class VitalMessageGame {
    private static final int EASIEST_LENGTH = 4;
    private static final int HARDEST_LENGTH = 10;

    private final Random random;
    private final PlayerInput input;
    private final Screen screen;

    public VitalMessageGame(Random random, PlayerInput input, Screen screen) {
        this.random = random;
        this.input = input;
        this.screen = screen;
    }

    public void run() {
        screen.clear();
        screen.show("VITAL MESSAGE\n");

        Optional<Integer> difficulty = input.askForNumber(
                "HOW DIFFICULT? (" + EASIEST_LENGTH + "-" + HARDEST_LENGTH + ")",
                number -> number >= EASIEST_LENGTH && number <= HARDEST_LENGTH);
        if (difficulty.isEmpty()) return; // No more input: give up quietly

        SecretMessage message = SecretMessage.random(random, difficulty.get());
        screen.flash("SEND THIS MESSAGE:\n\n" + message.text(), difficulty.get());

        Optional<String> sent = input.askForText("Enter the message:");
        if (sent.isEmpty()) return;

        if (message.matches(sent.get())) {
            screen.show("MESSAGE CORRECT");
            screen.show("THE WAR IS OVER");
        } else {
            screen.show("YOU GOT IT WRONG");
            screen.show("YOU SHOULD HAVE SENT:");
            screen.show(message.text());
        }
    }
}
```

#### SecretMessage.java

```java
import java.util.Random;

// A random message of capital letters, and the rule for when it was sent correctly.
public class SecretMessage {
    private final String text;

    private SecretMessage(String text) {
        this.text = text;
    }

    public static SecretMessage random(Random random, int length) {
        char[] letters = new char[length];
        for (int i = 0; i < length; i++)
            letters[i] = (char) ('A' + random.nextInt(26));

        return new SecretMessage(new String(letters));
    }

    public String text() {
        return text;
    }

    // Spaces and lower case don't matter. The ZX81 only had capitals anyway.
    public boolean matches(String attempt) {
        return attempt.trim().toUpperCase().equals(text);
    }
}
```

#### PlayerInput.java

```java
import java.util.Optional;
import java.util.function.IntPredicate;

// The game only asks for numbers and text. Where they come from
// (keyboard, test, a spy on the other side) is somebody else's problem.
public interface PlayerInput {
    // Both are empty when there is no more input
    Optional<Integer> askForNumber(String question, IntPredicate isAllowed);
    Optional<String> askForText(String question);
}
```

#### ConsoleInput.java

```java
import java.util.Optional;
import java.util.Scanner;
import java.util.function.IntPredicate;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public Optional<Integer> askForNumber(String question, IntPredicate isAllowed) {
        while (true) {
            Optional<String> answer = askForText(question);
            if (answer.isEmpty())
                return Optional.empty();

            try {
                int number = Integer.parseInt(answer.get().trim());
                if (isAllowed.test(number))
                    return Optional.of(number);
            } catch (NumberFormatException ignored) {
                // Not a number: ask again
            }
        }
    }

    @Override
    public Optional<String> askForText(String question) {
        System.out.println(question);
        return scanner.hasNextLine() ? Optional.of(scanner.nextLine()) : Optional.empty();
    }
}
```

#### Screen.java

```java
// Everything the game shows. A test can swap this for a screen
// that doesn't make you wait ten seconds.
public interface Screen {
    void clear();
    void show(String text);
    void flash(String text, int seconds);
}
```

#### ConsoleScreen.java

```java
public class ConsoleScreen implements Screen {
    // ANSI escape code: clear the screen and move the cursor to the top
    @Override
    public void clear() {
        System.out.print("\033[2J\033[H");
        System.out.flush();
    }

    @Override
    public void show(String text) {
        System.out.println(text);
    }

    // Show the text, wait, then wipe it so it has to be remembered
    @Override
    public void flash(String text, int seconds) {
        clear();
        show(text);
        try {
            Thread.sleep(seconds * 1000L);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
        clear();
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
#include <cstdlib>
#include <ctime>
#include <thread>
#include <chrono>

std::string generateMessage(int length) {
    std::string message;
    for (int i = 0; i < length; i++) {
        message += char('A' + rand() % 26); // Random letter A-Z
    }
    return message;
}

// ANSI escape code: clear the screen and move the cursor to the top
void clearScreen() {
    std::cout << "\x1b[2J\x1b[H" << std::flush;
}

int main() {
    srand(time(0));
    clearScreen();
    std::cout << "VITAL MESSAGE\n" << std::endl;

    int difficulty = 0;
    while (true) {
        std::cout << "HOW DIFFICULT? (4-10)" << std::endl;
        std::string line;
        if (!std::getline(std::cin, line)) return 0; // No more input: give up quietly

        try {
            difficulty = std::stoi(line);
        } catch (...) {
            continue; // Not a number: ask again
        }
        if (difficulty >= 4 && difficulty <= 10) break;
    }

    std::string message = generateMessage(difficulty);
    clearScreen();
    std::cout << "SEND THIS MESSAGE:\n" << std::endl;
    std::cout << message << std::endl;

    std::this_thread::sleep_for(std::chrono::seconds(difficulty)); // The message stays on screen for a while
    clearScreen();

    std::cout << "Enter the message:" << std::endl;
    std::string userInput;
    if (!std::getline(std::cin, userInput)) return 0;
    for (char& c : userInput) c = std::toupper(static_cast<unsigned char>(c));
    userInput.erase(userInput.find_last_not_of(" \t\r") + 1);
    userInput.erase(0, userInput.find_first_not_of(" \t"));

    if (userInput == message) {
        std::cout << "MESSAGE CORRECT\nTHE WAR IS OVER" << std::endl;
    } else {
        std::cout << "YOU GOT IT WRONG\nYOU SHOULD HAVE SENT:\n" << message << std::endl;
    }

    return 0;
}
```

</details>

## Explanation

- The game revolves around matching a randomly generated string (message) with user input.
- The string length depends on the chosen difficulty (4-10).
- The random letters are generated using ASCII values (A-Z).
- If the user matches the string correctly, they win.
- A pause simulates the time delay from the original ZX-81 BASIC implementation.
- This game enhances memory and attention skills by challenging players to quickly memorize and recall sequences under pressure.

## Challenges

1. **Increase Difficulty**:
   - Extend the range of difficulty levels (e.g., up to 20).
   - Reduce the time available to memorize the message.
2. **Add Features**:
   - Allow players to retry after failure.
   - Add levels with increasing complexity (e.g., symbols, numbers).
3. **Customize**:
   - Allow users to set their preferred difficulty dynamically.
   - Add a scoring system to track performance.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Battlegames](./).
