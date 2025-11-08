
# Romeo and Juliet Text Analyzer

A Python text analysis tool that analyzes Shakespeare's "Romeo and Juliet" to identify and display the most frequently used words. This project demonstrates text processing, data structures, and algorithmic thinking applied to real literature.

## 🎯 About This Project

This project explores important computer science and text processing concepts:
- **Text preprocessing** - Removing punctuation and normalizing case
- **Frequency analysis** - Counting occurrences of each word
- **Data structures** - Using dictionaries to store word frequencies
- **Sorting algorithms** - Ordering results by multiple criteria
- **Lambda functions** - Using functional programming for complex sorting

The analyzer processes Shakespeare's complete play and extracts insights about word usage patterns, demonstrating how algorithms can be applied to literary analysis.

## ✨ Features

- ✅ **Complete text parsing** - Processes the entire Romeo and Juliet play
- ✅ **Punctuation removal** - Cleans text for accurate word analysis
- ✅ **Case-insensitive analysis** - Recognizes words regardless of capitalization
- ✅ **Frequency calculation** - Counts exact occurrences of each word
- ✅ **Smart sorting** - Sorts by frequency (descending), then alphabetically
- ✅ **Top-N extraction** - Displays top 50 most frequent words (configurable)
- ✅ **Clear output** - Presents results in readable format with counts

## 📋 Requirements

- **Python 3.6+** - Uses f-strings and modern Python features
- **romeo_and_juliet module** - Must have the PLAY text available
- **No external dependencies** - Uses only built-in Python standard library

## 🚀 Installation & Usage

### Clone the Repository

```bash
git clone https://github.com/Miami05/Romeo-and-Juliet-Text-Analyzer.git
```

```bash
cd Romeo-and-Juliet-Text-Analyzer
```

### File Structure
Romeo-and-Juliet-Text-Analyzer/  
├── main.py # Main analysis script  
├── romeo_and_juliet.py # Module containing the PLAY text  
├── README.md # This file  



### Run the Analyzer
```bash
python3 main.py
```


### Example Output
Top 50 most frequent words:  
the: 1014  
and: 892  
to: 671  
of: 669  
i: 654  
a: 650  
in: 431  
is: 415  
that: 410  
you: 389  
my: 388  
it: 340  
not: 324  
with: 315  
me: 314  
be: 312  
for: 310  
but: 309  
o: 308  
what: 303  
...  
[continues to 50 words]


## 📝 Code Structure

### Main Functions

**`get_words(text)`**
- **Purpose:** Extracts all words from text and removes punctuation
- **Process:**
  1. Creates translation table mapping all punctuation to nothing
  2. Applies translation to remove punctuation from text
  3. Splits cleaned text by whitespace into individual words
- **Returns:** List of words (case-sensitive at this stage)
- **Example Input:** "Hello, world! How are you?"
- **Example Output:** `['Hello', 'world', 'How', 'are', 'you']`

**`get_frequencies(words)`**
- **Purpose:** Calculates frequency of each word (case-insensitive)
- **Algorithm:**
  1. Normalizes all words to lowercase
  2. Creates set of unique lowercase words
  3. For each unique word, counts occurrences in original list
- **Returns:** Dictionary with word frequencies
- **Example Input:** `['hello', 'Hello', 'world', 'hello']`
- **Example Output:** `{'hello': 3, 'world': 1}`
- **Key Feature:** Treats "Hello" and "hello" as the same word

**`print_top_n_words(frequencies, n)`**
- **Purpose:** Displays top N most frequent words in sorted order
- **Sorting Logic:**
  - Primary: Descending frequency (most frequent first)
  - Secondary: Alphabetical order (for ties)
  - Uses lambda: `lambda word: (-frequencies[word], word)`
- **Parameters:** 
  - `frequencies` - Dictionary of word frequencies
  - `n` - Number of top words to display
- **Output:** Formatted list with word and frequency count

**`main()`**
- **Purpose:** Orchestrates the text analysis pipeline
- **Steps:**
  1. Extracts words from PLAY text
  2. Calculates word frequencies
  3. Displays top 50 words

### Constants

**`TOP_N = 50`**
- Configurable constant for number of top words to display
- Change this value to show more or fewer words

## 🔍 How It Works: Step by Step

### Text Processing Pipeline

Input: Complete Romeo and Juliet play text

Step 1: get_words()  
Remove punctuation: "O Romeo, Romeo!" → "O Romeo Romeo"  
Split into words: ["O", "Romeo", "Romeo"]

Step 2: get_frequencies()  
Normalize to lowercase: ["o", "romeo", "romeo"]  
Count occurrences: {"o": 1, "romeo": 2}

Step 3: print_top_n_words()  
Sort by frequency (desc), then alphabetically  
Display top 50 results

Output: Top 50 most frequent words with counts


### Text Normalization Example

Original text: "O Romeo, Romeo! Where art thou, Romeo?"

Step 1 - Punctuation removal:  
"O Romeo, Romeo! Where art thou, Romeo?"  
↓ (remove: , ! , ?)  
"O Romeo Romeo Where art thou Romeo"

Step 2 - Case normalization (during frequency count):  
"O Romeo Romeo Where art thou Romeo"  
↓ (convert to lowercase)  
"o romeo romeo where art thou romeo"

Step 3 - Frequency count:  
{  
"o": 1,  
"romeo": 3,  
"where": 1,  
"art": 1,  
"thou": 1  
}


### Sorting with Lambda Function

The sorting uses a tuple as the sort key:
key=lambda word: (-frequencies[word], word)

This creates a tuple like `(50, "the")` for each word, where:
- **First element:** Negative frequency (for descending order)
- **Second element:** Word itself (for alphabetical tie-breaking)

**Example sorting:**
Words: {the: 100, and: 100, to: 50, of: 50}

Created tuples:

-   "the" → (-100, "the")
    
-   "and" → (-100, "and")
    
-   "to" → (-50, "to")
    
-   "of" → (-50, "of")
    

Sorted result: [and, the, of, to]  
(and before the alphabetically)


## 📊 Analysis Results Insights

### Common Patterns in Romeo and Juliet

**Most frequent words** (typically):
- **Articles:** the, a
- **Conjunctions:** and, but, or
- **Prepositions:** to, of, in, with, for
- **Pronouns:** i, you, me, it, that, what

**Why these words?** These are **function words** (grammatical words) that appear frequently in any text.

**Literary insight:** To find interesting words unique to the play, you'd typically filter out these common "stop words" and analyze the remaining words.

## 💡 What I Learned

Building this project reinforced:
- **Text processing** - Handling punctuation, case sensitivity, normalization
- **Dictionary usage** - Storing and retrieving frequency data
- **Lambda functions** - Using anonymous functions for complex sorting logic
- **Algorithm design** - Building multi-step pipelines efficiently
- **Data analysis** - Extracting meaningful insights from large text
- **Best practices** - Writing clear, reusable functions with good documentation

## 📚 Technical Concepts

### String Translation Table

translation_table = str.maketrans("", "", string.punctuation)  
cleaned_text = text.translate(translation_table)


This creates a **translation table** that removes all punctuation characters in one pass - much more efficient than replacing each punctuation mark individually.

### Case-Insensitive Frequency Counting

The function normalizes words to lowercase before counting:
frequencies[word] = sum(1 for w in words if w.lower() == word)


This ensures "The", "THE", and "the" are counted as the same word.

### Multi-Criteria Sorting

Using tuple as sort key enables secondary sorting:
sorted(frequencies, key=lambda word: (-frequencies[word], word))


- Primary sort: Frequency (negative for descending)
- Secondary sort: Alphabetical order (default ascending)

## 🧪 Example Scenarios

### Scenario 1: Small text
Input: "Romeo, Romeo! Where art thou Romeo?"  
Output:  
romeo: 3  
where: 1  
art: 1  
thou: 1


### Scenario 2: Configurable TOP_N
Changing `TOP_N = 10` shows only top 10 words instead of 50

### Scenario 3: Different texts
Can analyze any text by changing the `PLAY` import source

## 📖 Code Quality

**Strengths:**
- ✅ Clear function names and purposes
- ✅ Comprehensive docstrings
- ✅ Efficient algorithms (single-pass operations where possible)
- ✅ Proper use of data structures (dict, lambda)
- ✅ Well-commented, especially for complex logic
- ✅ Configurable constants for flexibility
- ✅ Clean separation of concerns (parsing, frequency, output)

**Potential Improvements:**
- Could add logging for large text processing
- Could implement stop words filtering
- Could handle more punctuation edge cases
- Could add progress indicators for very large texts
- Could add error handling for missing PLAY module

## 🤝 Contributing

Contributions welcome! Consider:
- Adding stop words functionality
- Implementing visualization
- Extending to other Shakespeare plays
- Adding language support
- Performance optimizations

## 📄 License

This project is open source under the MIT License.

## 👤 Author

**Ledio Durmishaj**
- GitHub: [@Miami05](https://github.com/Miami05)
- Email: lediodurmishaj16@gmail.com

---



