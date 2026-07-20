# Exemplar: Plain English → Pseudocode → Code

This shows the full progression we practice: start in **plain English**, tighten it into **Marcy pseudocode** (our standard keywords: `SET`, `FOR EACH`, `IF / END IF`, etc.), then translate to real code.

Each step is a translation of the one above it. If your plain English is clear, the pseudocode is clear. If your pseudocode is clear, the code writes itself.

**Problem:** Given a list of items, return the one that appears most often.

---

## Step 1: Plain English

Say it the way you'd explain it to someone who has never programmed. No code words.

> Go through the list one item at a time and keep a tally of how many times each item shows up. Once everything is counted, look through the tallies and return whichever item has the highest one. If the list is empty, there's nothing to return.

Notice what this step forces you to decide *before* touching syntax:

- How do I keep the tallies? (a running count per item)
- How do I find the winner? (the highest tally)
- What about an empty list? (nothing to return)

---

## Step 2: Marcy Pseudocode

Now tighten the plain English into pseudocode using our standard keywords. Still language-agnostic, but now the structure is visible.

```
FUNCTION mostFrequent(items)

    IF LENGTH OF items EQUALS 0:
        RETURN NONE
    END IF

    CREATE counts AS {}

    FOR EACH item IN items:
        IF item IN counts:
            SET counts[item] TO counts[item] + 1
        ELSE
            SET counts[item] TO 1
        END IF
    END FOR

    SET bestItem TO NONE
    SET bestCount TO 0

    FOR EACH item IN counts:
        IF counts[item] GREATER THAN bestCount:
            SET bestCount TO counts[item]
            SET bestItem TO item
        END IF
    END FOR

    RETURN bestItem

END FUNCTION
```

This is the plan. Every decision from Step 1 now has a home: the empty-list check, the tally, the search for the highest count.

---

## Step 3: Code

Translate the pseudocode line by line. Because the plan is solid, this is mechanical.

### Python

```python
def most_frequent(items):
    if len(items) == 0:
        return None

    counts = {}
    for item in items:
        if item in counts:
            counts[item] = counts[item] + 1
        else:
            counts[item] = 1

    best_item = None
    best_count = 0
    for item in counts:
        if counts[item] > best_count:
            best_count = counts[item]
            best_item = item

    return best_item
```

### JavaScript

```javascript
function mostFrequent(items) {
  if (items.length === 0) {
    return null;
  }

  const counts = {};
  for (const item of items) {
    if (item in counts) {
      counts[item] = counts[item] + 1;
    } else {
      counts[item] = 1;
    }
  }

  let bestItem = null;
  let bestCount = 0;
  for (const item in counts) {
    if (counts[item] > bestCount) {
      bestCount = counts[item];
      bestItem = item;
    }
  }

  return bestItem;
}
```

---

## The takeaway

The hard thinking happens in **Step 1**, in plain English, where there's no syntax to trip over. By the time you reach code, you're translating a plan you already trust, not inventing a solution live.

In an interview, Steps 1 and 2 are also what you say out loud. They show the interviewer you understand the problem before you write anything, and they give you something to fall back on if the code gets tricky.
