# Secret Message Maker

**Book**: _[Computer Spy Games](https://drive.google.com/file/d/0Bxv0SsvibDMTdGY0VEQzSGZnelU/view?resourcekey=0-twRy7ZBMfpwWVPpIrYm3rA)_  

**Author**: [Jenny Tyler and Chris Oxlade](https://github.com/marcusjobb/UsborneBooks)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)  

## Story

Use this program to send coded messages to your friends. They'll need a computer to decode them, but not necessarily the same type as yours. (They'll need a copy of the program too don't forget.) They can decode your messages and then send coded messages back to you.

## Pseudocode

```plaintext
LOOP
    ASK "Code a message (1) or Decode a message (2)?"
    IF coding:
        ASK for the message
        PICK a random shift amount (1-25)
        PREPEND a dummy letter
        SHIFT every letter along the alphabet by the shift amount
        REVERSE the whole string
        PREPEND a letter representing the shift amount
        IF the result has an even length THEN swap each pair of letters
        DISPLAY the coded message
    IF decoding:
        ASK for the coded message
        IF it has an even length THEN swap each pair of letters back
        REMOVE the first letter and read it as the shift amount
        REVERSE the string back
        SHIFT every letter backwards by that amount
        REMOVE the leading dummy letter
        DISPLAY the decoded message
END LOOP
```

## Flowchart

```mermaid
flowchart TD
    Start --> Menu[Ask: Code or Decode?]
    Menu -->|Code| AskMsg1[Ask for the message]
    AskMsg1 --> Shift1[Prepend dummy letter, shift by random amount]
    Shift1 --> Rev1[Reverse the string]
    Rev1 --> Key[Prepend shift-amount letter]
    Key --> Swap1{Even length?}
    Swap1 -->|Yes| DoSwap1[Swap letter pairs]
    Swap1 -->|No| ShowCoded
    DoSwap1 --> ShowCoded[Display coded message]
    ShowCoded --> Menu
    Menu -->|Decode| AskMsg2[Ask for the coded message]
    AskMsg2 --> Swap2{Even length?}
    Swap2 -->|Yes| DoSwap2[Swap letter pairs back]
    Swap2 -->|No| Key2
    DoSwap2 --> Key2[Remove first letter as shift key]
    Key2 --> Rev2[Reverse the string back]
    Rev2 --> Shift2[Shift letters backwards]
    Shift2 --> Strip[Remove leading dummy letter]
    Strip --> ShowDecoded[Display decoded message]
    ShowDecoded --> Menu
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- zx81 ok -->

```basic
10 CLS
20 PRINT "SECRET MESSAGE MAKER"
30 PRINT "===================="
40 PRINT
50 PRINT "DO YOU WANT TO:"
60 PRINT
70 PRINT "   1. CODE A MESSAGE"
80 PRINT "OR 2. DECODE A MESSAGE"
90 PRINT
100 PRINT "ENTER NUMBER"
110 INPUT A
120 CLS
130 IF A=1 THEN GOSUB 200
140 IF A=2 THEN GOSUB 300
150 PRINT
160 PRINT "PRESS ANY KEY"
170 PAUSE 40000
180 CLS
190 GOTO 10
200 LET C$="CODED"
210 GOSUB 500
220 LET X=INT (RND*25)+1
230 LET M$="F"+M$
240 GOSUB 600
250 GOSUB 700
260 LET M$=CHR$ (X+37)+M$
270 IF LEN M$/2=INT (LEN M$/2) THEN GOSUB 800
280 PRINT "THE CODED MESSAGE IS:"
290 PRINT M$
295 RETURN
300 LET C$="DECODED"
310 GOSUB 500
320 IF LEN M$/2=INT (LEN M$/2) THEN GOSUB 800
330 LET K$=M$(1)
340 LET M$=M$(2 TO )
350 LET X=-(CODE K$-37)
360 GOSUB 700
370 GOSUB 600
380 LET M$=M$(2 TO )
390 PRINT "THE DECODED MESSAGE IS:"
400 PRINT M$
410 RETURN
500 PRINT "WHAT IS THE MESSAGE TO BE ";C$;"?"
510 INPUT M$
520 RETURN
600 LET N$=""
610 FOR I=1 TO LEN M$
620 LET N=CODE M$(I)
630 IF N=0 THEN GOTO 670
640 LET N=N+X
650 IF N>63 THEN LET N=N-26
660 IF N<38 THEN LET N=N+26
670 LET N$=N$+CHR$ N
680 NEXT I
690 LET M$=N$
695 RETURN
700 LET N$=""
710 FOR I=LEN M$ TO 1 STEP -1
720 LET N$=N$+M$(I)
730 NEXT I
740 LET M$=N$
750 RETURN
800 LET N$=""
810 FOR I=1 TO LEN M$-1 STEP 2
820 LET N$=N$+M$(I+1)
830 LET N$=N$+M$(I)
840 NEXT I
850 LET M$=N$
860 RETURN
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Text;

class SecretMessageMaker
{
    static Random rnd = new Random();

    static void Main()
    {
        Console.WriteLine("SECRET MESSAGE MAKER");
        Console.WriteLine("==============");

        while (true)
        {
            Console.WriteLine("\nDO YOU WANT TO:\n");
            Console.WriteLine("   1. CODE A MESSAGE");
            Console.WriteLine("OR 2. DECODE A MESSAGE\n\n");
            Console.Write("ENTER NUMBER? ");
            string? choice = Console.ReadLine();
            if (choice is null) return; // No more input: give up quietly

            choice = choice.Trim();
            if (choice == "1" && !Code()) return;
            if (choice == "2" && !Decode()) return;
            // Any other answer: show the menu again, like the original
        }
    }

    // Returns false when there is no more input
    static bool Code()
    {
        string? m = AskForMessage("CODED");
        if (m is null) return false;

        int x = rnd.Next(1, 26);       // The secret shift, 1-25
        m = "F" + m;                   // A dummy letter, thrown away when decoding
        m = Shift(m, x);
        m = Reverse(m);
        m = (char)(x + 64) + m;        // The key letter: A=1, B=2 ...
        if (m.Length % 2 == 0) m = SwapPairs(m);

        Console.WriteLine("THE CODED MESSAGE IS:");
        Console.WriteLine(m);
        return true;
    }

    // Returns false when there is no more input
    static bool Decode()
    {
        string? m = AskForMessage("DECODED");
        if (m is null) return false;

        string result = "";
        if (m.Length >= 2) // Shorter than key + dummy letter: nothing to decode
        {
            if (m.Length % 2 == 0) m = SwapPairs(m);
            int x = m[0] - 64;
            m = m.Substring(1);
            m = Reverse(m);
            m = Shift(m, -x);
            result = m.Substring(1);
        }

        Console.WriteLine("THE DECODED MESSAGE IS:");
        Console.WriteLine(result);
        return true;
    }

    static string? AskForMessage(string what)
    {
        Console.Write($"WHAT IS THE MESSAGE TO BE {what}? ");
        string? line = Console.ReadLine();
        return line?.ToUpperInvariant(); // The cipher only works on capital letters
    }

    // Moves every character except spaces x steps along the alphabet, wrapping Z to A
    static string Shift(string m, int x)
    {
        var sb = new StringBuilder();
        foreach (char ch in m)
        {
            int n = ch;
            if (n != 32)
            {
                n += x;
                if (n > 90) n -= 26;
                if (n < 65) n += 26;
            }
            sb.Append((char)n);
        }
        return sb.ToString();
    }

    static string Reverse(string m)
    {
        char[] arr = m.ToCharArray();
        Array.Reverse(arr);
        return new string(arr);
    }

    static string SwapPairs(string m)
    {
        var sb = new StringBuilder();
        for (int i = 0; i < m.Length - 1; i += 2)
        {
            sb.Append(m[i + 1]);
            sb.Append(m[i]);
        }
        return sb.ToString();
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same machine, rebuilt with one class per file. `TextTwists` holds the three tricks (shift, reverse, swap pairs), `Cipher` puts them together in the right order, and `ShiftKey` is the secret shift that travels with the message as its first letter. `MessageMaker` is just the menu. Because `Cipher` never touches the keyboard or the random numbers, you can test it on its own. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to get the same secret shifts again.

#### Program.cs

```csharp
// Pick a seed to get the same secret shifts again: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var maker = new MessageMaker(new Cipher(), new KeyPicker(random), new ConsoleInput());
maker.Run();
```

#### MessageMaker.cs

```csharp
// The menu: code a message, decode a message, and round again.
public class MessageMaker(Cipher cipher, KeyPicker keys, IPlayerInput input)
{
    public void Run()
    {
        Console.WriteLine("SECRET MESSAGE MAKER");
        Console.WriteLine("==============");

        while (true)
        {
            Console.WriteLine("\nDO YOU WANT TO:\n");
            Console.WriteLine("   1. CODE A MESSAGE");
            Console.WriteLine("OR 2. DECODE A MESSAGE\n\n");

            string? choice = input.AskForLine("ENTER NUMBER?");
            if (choice is null) return; // No more input: give up quietly

            bool keepGoing = choice.Trim() switch
            {
                "1" => CodeOne(),
                "2" => DecodeOne(),
                _ => true, // Any other answer: show the menu again, like the original
            };
            if (!keepGoing) return;
        }
    }

    private bool CodeOne()
    {
        string? message = input.AskForLine("WHAT IS THE MESSAGE TO BE CODED?");
        if (message is null) return false;

        Console.WriteLine("THE CODED MESSAGE IS:");
        Console.WriteLine(cipher.Code(message, keys.Pick()));
        return true;
    }

    private bool DecodeOne()
    {
        string? message = input.AskForLine("WHAT IS THE MESSAGE TO BE DECODED?");
        if (message is null) return false;

        Console.WriteLine("THE DECODED MESSAGE IS:");
        Console.WriteLine(cipher.Decode(message));
        return true;
    }
}
```

#### Cipher.cs

```csharp
// The Usborne cipher: a dummy letter, a Caesar shift, a reversal, a key letter
// in front, and swapped letter pairs when the length is even.
public class Cipher
{
    private const char DummyLetter = 'F';

    public string Code(string message, ShiftKey key)
    {
        string text = DummyLetter + message.ToUpperInvariant(); // Only capital letters survive the shift
        text = TextTwists.Shift(text, key.Steps);
        text = TextTwists.Reverse(text);
        text = key.Letter + text;
        if (text.Length % 2 == 0) text = TextTwists.SwapPairs(text);
        return text;
    }

    public string Decode(string coded)
    {
        string text = coded.ToUpperInvariant();
        if (text.Length < 2) return ""; // Shorter than key + dummy letter: nothing to decode

        if (text.Length % 2 == 0) text = TextTwists.SwapPairs(text);
        ShiftKey key = ShiftKey.FromLetter(text[0]);
        text = TextTwists.Reverse(text.Substring(1));
        text = TextTwists.Shift(text, -key.Steps);
        return text.Substring(1); // Drop the dummy letter
    }
}
```

#### TextTwists.cs

```csharp
using System.Text;

// The three tricks the cipher is built from. Each one can be undone.
public static class TextTwists
{
    // Moves every character except spaces along the alphabet, wrapping Z to A
    public static string Shift(string text, int steps)
    {
        var sb = new StringBuilder();
        foreach (char ch in text)
        {
            int n = ch;
            if (n != ' ')
            {
                n += steps;
                if (n > 'Z') n -= 26;
                if (n < 'A') n += 26;
            }
            sb.Append((char)n);
        }
        return sb.ToString();
    }

    public static string Reverse(string text)
    {
        char[] chars = text.ToCharArray();
        Array.Reverse(chars);
        return new string(chars);
    }

    // AB CD EF becomes BA DC FE. Doing it twice gives back the original.
    public static string SwapPairs(string text)
    {
        var sb = new StringBuilder();
        for (int i = 0; i < text.Length - 1; i += 2)
        {
            sb.Append(text[i + 1]);
            sb.Append(text[i]);
        }
        return sb.ToString();
    }
}
```

#### ShiftKey.cs

```csharp
// How far each letter moves, 1 to 25. It travels with the message as a letter: A=1, B=2 ...
public record ShiftKey(int Steps)
{
    public char Letter => (char)('A' - 1 + Steps);

    public static ShiftKey FromLetter(char letter) => new(letter - ('A' - 1));
}
```

#### KeyPicker.cs

```csharp
// Picks a new secret shift for every message.
public class KeyPicker(Random random)
{
    public ShiftKey Pick() => new(random.Next(1, 26));
}
```

#### IPlayerInput.cs

```csharp
// The maker only needs "give me a line". Where it comes from
// (keyboard, test, a double agent) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    string? AskForLine(string question);
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public string? AskForLine(string question)
    {
        Console.Write($"{question} ");
        return Console.ReadLine();
    }
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import random


def shift(m, x):
    """Moves every character except spaces x steps along the alphabet, wrapping Z to A."""
    result = []
    for ch in m:
        n = ord(ch)
        if n != 32:
            n += x
            if n > 90:
                n -= 26
            if n < 65:
                n += 26
        result.append(chr(n))
    return "".join(result)


def reverse(m):
    return m[::-1]


def swap_pairs(m):
    result = []
    for i in range(0, len(m) - 1, 2):
        result.append(m[i + 1])
        result.append(m[i])
    return "".join(result)


def ask_for_message(what):
    # The cipher only works on capital letters
    return input(f"WHAT IS THE MESSAGE TO BE {what}? ").upper()


def code():
    m = ask_for_message("CODED")
    x = random.randint(1, 25)   # The secret shift
    m = "F" + m                 # A dummy letter, thrown away when decoding
    m = shift(m, x)
    m = reverse(m)
    m = chr(x + 64) + m         # The key letter: A=1, B=2 ...
    if len(m) % 2 == 0:
        m = swap_pairs(m)
    print("THE CODED MESSAGE IS:")
    print(m)


def decode():
    m = ask_for_message("DECODED")
    result = ""
    if len(m) >= 2:  # Shorter than key + dummy letter: nothing to decode
        if len(m) % 2 == 0:
            m = swap_pairs(m)
        x = ord(m[0]) - 64
        m = m[1:]
        m = reverse(m)
        m = shift(m, -x)
        result = m[1:]
    print("THE DECODED MESSAGE IS:")
    print(result)


def secret_message_maker():
    print("SECRET MESSAGE MAKER")
    print("==============")
    while True:
        print("\nDO YOU WANT TO:\n")
        print("   1. CODE A MESSAGE")
        print("OR 2. DECODE A MESSAGE\n\n")
        choice = input("ENTER NUMBER? ").strip()
        if choice == "1":
            code()
        elif choice == "2":
            decode()
        # Any other answer: show the menu again, like the original


if __name__ == "__main__":
    try:
        secret_message_maker()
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

public class SecretMessageMaker {
    static Random rnd = new Random();
    static Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) {
        System.out.println("SECRET MESSAGE MAKER");
        System.out.println("==============");

        while (true) {
            System.out.println("\nDO YOU WANT TO:\n");
            System.out.println("   1. CODE A MESSAGE");
            System.out.println("OR 2. DECODE A MESSAGE\n\n");
            System.out.print("ENTER NUMBER? ");
            if (!scanner.hasNextLine()) return; // No more input: give up quietly
            String choice = scanner.nextLine().trim();

            if (choice.equals("1") && !code()) return;
            if (choice.equals("2") && !decode()) return;
            // Any other answer: show the menu again, like the original
        }
    }

    // Returns false when there is no more input
    static boolean code() {
        String m = askForMessage("CODED");
        if (m == null) return false;

        int x = rnd.nextInt(25) + 1;   // The secret shift, 1-25
        m = "F" + m;                   // A dummy letter, thrown away when decoding
        m = shift(m, x);
        m = reverse(m);
        m = (char) (x + 64) + m;       // The key letter: A=1, B=2 ...
        if (m.length() % 2 == 0) m = swapPairs(m);

        System.out.println("THE CODED MESSAGE IS:");
        System.out.println(m);
        return true;
    }

    // Returns false when there is no more input
    static boolean decode() {
        String m = askForMessage("DECODED");
        if (m == null) return false;

        String result = "";
        if (m.length() >= 2) { // Shorter than key + dummy letter: nothing to decode
            if (m.length() % 2 == 0) m = swapPairs(m);
            int x = m.charAt(0) - 64;
            m = m.substring(1);
            m = reverse(m);
            m = shift(m, -x);
            result = m.substring(1);
        }

        System.out.println("THE DECODED MESSAGE IS:");
        System.out.println(result);
        return true;
    }

    static String askForMessage(String what) {
        System.out.print("WHAT IS THE MESSAGE TO BE " + what + "? ");
        if (!scanner.hasNextLine()) return null;
        return scanner.nextLine().toUpperCase(); // The cipher only works on capital letters
    }

    // Moves every character except spaces x steps along the alphabet, wrapping Z to A
    static String shift(String m, int x) {
        StringBuilder sb = new StringBuilder();
        for (char ch : m.toCharArray()) {
            int n = ch;
            if (n != 32) {
                n += x;
                if (n > 90) n -= 26;
                if (n < 65) n += 26;
            }
            sb.append((char) n);
        }
        return sb.toString();
    }

    static String reverse(String m) {
        return new StringBuilder(m).reverse().toString();
    }

    static String swapPairs(String m) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < m.length() - 1; i += 2) {
            sb.append(m.charAt(i + 1));
            sb.append(m.charAt(i));
        }
        return sb.toString();
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to get the same secret shifts again.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to get the same secret shifts again: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        MessageMaker maker = new MessageMaker(new Cipher(), new KeyPicker(random), new ConsoleInput());
        maker.run();
    }
}
```

#### MessageMaker.java

```java
import java.util.Optional;

// The menu: code a message, decode a message, and round again.
public class MessageMaker {
    private final Cipher cipher;
    private final KeyPicker keys;
    private final PlayerInput input;

    public MessageMaker(Cipher cipher, KeyPicker keys, PlayerInput input) {
        this.cipher = cipher;
        this.keys = keys;
        this.input = input;
    }

    public void run() {
        System.out.println("SECRET MESSAGE MAKER");
        System.out.println("==============");

        while (true) {
            System.out.println("\nDO YOU WANT TO:\n");
            System.out.println("   1. CODE A MESSAGE");
            System.out.println("OR 2. DECODE A MESSAGE\n\n");

            Optional<String> choice = input.askForLine("ENTER NUMBER?");
            if (choice.isEmpty()) return; // No more input: give up quietly

            boolean keepGoing = switch (choice.get().trim()) {
                case "1" -> codeOne();
                case "2" -> decodeOne();
                default -> true; // Any other answer: show the menu again, like the original
            };
            if (!keepGoing) return;
        }
    }

    private boolean codeOne() {
        Optional<String> message = input.askForLine("WHAT IS THE MESSAGE TO BE CODED?");
        if (message.isEmpty()) return false;

        System.out.println("THE CODED MESSAGE IS:");
        System.out.println(cipher.code(message.get(), keys.pick()));
        return true;
    }

    private boolean decodeOne() {
        Optional<String> message = input.askForLine("WHAT IS THE MESSAGE TO BE DECODED?");
        if (message.isEmpty()) return false;

        System.out.println("THE DECODED MESSAGE IS:");
        System.out.println(cipher.decode(message.get()));
        return true;
    }
}
```

#### Cipher.java

```java
// The Usborne cipher: a dummy letter, a Caesar shift, a reversal, a key letter
// in front, and swapped letter pairs when the length is even.
public class Cipher {
    private static final char DUMMY_LETTER = 'F';

    public String code(String message, ShiftKey key) {
        String text = DUMMY_LETTER + message.toUpperCase(); // Only capital letters survive the shift
        text = TextTwists.shift(text, key.steps());
        text = TextTwists.reverse(text);
        text = key.letter() + text;
        if (text.length() % 2 == 0) text = TextTwists.swapPairs(text);
        return text;
    }

    public String decode(String coded) {
        String text = coded.toUpperCase();
        if (text.length() < 2) return ""; // Shorter than key + dummy letter: nothing to decode

        if (text.length() % 2 == 0) text = TextTwists.swapPairs(text);
        ShiftKey key = ShiftKey.fromLetter(text.charAt(0));
        text = TextTwists.reverse(text.substring(1));
        text = TextTwists.shift(text, -key.steps());
        return text.substring(1); // Drop the dummy letter
    }
}
```

#### TextTwists.java

```java
// The three tricks the cipher is built from. Each one can be undone.
public final class TextTwists {
    private TextTwists() { }

    // Moves every character except spaces along the alphabet, wrapping Z to A
    public static String shift(String text, int steps) {
        StringBuilder sb = new StringBuilder();
        for (char ch : text.toCharArray()) {
            int n = ch;
            if (n != ' ') {
                n += steps;
                if (n > 'Z') n -= 26;
                if (n < 'A') n += 26;
            }
            sb.append((char) n);
        }
        return sb.toString();
    }

    public static String reverse(String text) {
        return new StringBuilder(text).reverse().toString();
    }

    // AB CD EF becomes BA DC FE. Doing it twice gives back the original.
    public static String swapPairs(String text) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < text.length() - 1; i += 2) {
            sb.append(text.charAt(i + 1));
            sb.append(text.charAt(i));
        }
        return sb.toString();
    }
}
```

#### ShiftKey.java

```java
// How far each letter moves, 1 to 25. It travels with the message as a letter: A=1, B=2 ...
public record ShiftKey(int steps) {
    public char letter() {
        return (char) ('A' - 1 + steps);
    }

    public static ShiftKey fromLetter(char letter) {
        return new ShiftKey(letter - ('A' - 1));
    }
}
```

#### KeyPicker.java

```java
import java.util.Random;

// Picks a new secret shift for every message.
public class KeyPicker {
    private final Random random;

    public KeyPicker(Random random) {
        this.random = random;
    }

    public ShiftKey pick() {
        return new ShiftKey(random.nextInt(1, 26));
    }
}
```

#### PlayerInput.java

```java
import java.util.Optional;

// The maker only needs "give me a line". Where it comes from
// (keyboard, test, a double agent) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    Optional<String> askForLine(String question);
}
```

#### ConsoleInput.java

```java
import java.util.Optional;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public Optional<String> askForLine(String question) {
        System.out.print(question + " ");
        if (!scanner.hasNextLine()) return Optional.empty();
        return Optional.of(scanner.nextLine());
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
#include <algorithm>

// Moves every character except spaces x steps along the alphabet, wrapping Z to A
std::string shiftMsg(const std::string& m, int x) {
    std::string result;
    for (char ch : m) {
        int n = static_cast<unsigned char>(ch);
        if (n != 32) {
            n += x;
            if (n > 90) n -= 26;
            if (n < 65) n += 26;
        }
        result += static_cast<char>(n);
    }
    return result;
}

std::string reverseMsg(std::string m) {
    std::reverse(m.begin(), m.end());
    return m;
}

std::string swapPairs(const std::string& m) {
    std::string result;
    for (size_t i = 0; i + 1 < m.length(); i += 2) {
        result += m[i + 1];
        result += m[i];
    }
    return result;
}

// Returns false when there is no more input
bool askForMessage(const std::string& what, std::string& m) {
    std::cout << "WHAT IS THE MESSAGE TO BE " << what << "? ";
    if (!std::getline(std::cin, m)) return false;
    // The cipher only works on capital letters
    for (char& c : m) c = static_cast<char>(std::toupper(static_cast<unsigned char>(c)));
    return true;
}

bool codeMessage() {
    std::string m;
    if (!askForMessage("CODED", m)) return false;

    int x = rand() % 25 + 1;             // The secret shift, 1-25
    m = "F" + m;                         // A dummy letter, thrown away when decoding
    m = shiftMsg(m, x);
    m = reverseMsg(m);
    m = std::string(1, static_cast<char>(x + 64)) + m; // The key letter: A=1, B=2 ...
    if (m.length() % 2 == 0) m = swapPairs(m);

    std::cout << "THE CODED MESSAGE IS:" << std::endl;
    std::cout << m << std::endl;
    return true;
}

bool decodeMessage() {
    std::string m;
    if (!askForMessage("DECODED", m)) return false;

    std::string result;
    if (m.length() >= 2) { // Shorter than key + dummy letter: nothing to decode
        if (m.length() % 2 == 0) m = swapPairs(m);
        int x = static_cast<unsigned char>(m[0]) - 64;
        m = m.substr(1);
        m = reverseMsg(m);
        m = shiftMsg(m, -x);
        result = m.substr(1);
    }

    std::cout << "THE DECODED MESSAGE IS:" << std::endl;
    std::cout << result << std::endl;
    return true;
}

int main() {
    srand(static_cast<unsigned>(time(0)));

    std::cout << "SECRET MESSAGE MAKER" << std::endl;
    std::cout << "==============" << std::endl;

    while (true) {
        std::cout << "\nDO YOU WANT TO:\n" << std::endl;
        std::cout << "   1. CODE A MESSAGE" << std::endl;
        std::cout << "OR 2. DECODE A MESSAGE\n\n" << std::endl;
        std::cout << "ENTER NUMBER? ";
        std::string choice;
        if (!std::getline(std::cin, choice)) return 0; // No more input: give up quietly

        choice.erase(0, choice.find_first_not_of(" \t\r"));
        choice.erase(choice.find_last_not_of(" \t\r") + 1);
        if (choice == "1" && !codeMessage()) return 0;
        if (choice == "2" && !decodeMessage()) return 0;
        // Any other answer: show the menu again, like the original
    }
}
```

</details>

## Explanation

Your message gets a dummy letter tacked on the front, every letter is shifted along the alphabet by a random amount, the whole thing is reversed, and a key letter recording the shift is prepended — with one more twist for even-length results: adjacent letter pairs get swapped. Send the coded text to a friend running the same program, and choosing "Decode" walks all of those steps back in reverse to recover your original words.

The cipher only works on capital letters and spaces, just like on the original computers. The modern versions turn your message into capitals before coding it. Digits and punctuation are shifted too, but they don't come back the same when decoded, so leave them out.

The ZX-81 BASIC listing is converted by hand from the book's standard BASIC for a real ZX-81 and was run on the real ZX-81 ROM in the ZEsarUX emulator. The changes: `RND(1)` became `INT (RND*25)+1`, `LEFT$`, `RIGHT$` and `MID$` became slices such as `M$(2 TO )` and `M$(I)`, `ASC` and `CHR$` use the ZX-81 character set (`A` is code 38, space is 0, so the key letter is `CHR$ (X+37)` and the wrap-around tests are 63 and 38), and every statement has its own line. The ZX-81 cannot scroll a full screen, so the program now clears the screen before the menu and waits for a key (`PAUSE 40000`) after each result.

You can check that your program works with the coded messages in the book's speech bubbles. `DYDQ GMCNT QFRATQ ENS NTJ NNEK` decodes to `LOOK OUT FOR BUGS ROUND HERE`.

## Challenges

1. **Verify before sending**: Good spies test that their messages decode properly before they send them, as the book itself suggests.
2. **Spy network**: Set up a code exchange among several friends' computers.
3. **Stronger cipher**: Add a second, independent shift amount for extra security.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spy Games](./).
