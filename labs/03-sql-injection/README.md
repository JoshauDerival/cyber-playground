# Lab 03: SQL Injection

**Skills:** SQLi login bypass, UNION-based data extraction, then fixing it
**Difficulty:** ⭐⭐⭐ Intermediate
**Flags:** 2

## Setup
```
python app.py
```
Open http://127.0.0.1:8003. The app only listens on your own machine.
To learn the most, **don't read `app.py` until you've captured both flags.**
The page shows each SQL query it runs, to help you learn.

## Flag 1: Log in as admin
You don't know the admin's password. Make the login query return the admin row anyway.

<details><summary>Hint 1</summary>Type a single quote <code>'</code> in the username field. What happens to the query?</details>
<details><summary>Hint 2</summary>In SQLite, <code>--</code> starts a comment. Everything after it is ignored.</details>

## Flag 2: Steal the hidden data
The product search is also injectable. Some table on this database isn't shown anywhere on the site.

<details><summary>Hint 1</summary>Look up <code>UNION SELECT</code>. Both sides must return the same number of columns.</details>
<details><summary>Hint 2</summary>SQLite lists its tables in <code>sqlite_master</code>. Try selecting <code>name</code> and <code>sql</code> from it.</details>

Submit each: `python ../../check_flag.py 03 "FLAG{...}"`

## Blue team: fix it
Copy `app.py` to `app_fixed.py` and fix **both** queries with parameterised queries:
```python
DB.execute("SELECT ... WHERE username = ? AND password = ?", (user, pw))
```
Then re-run your attacks and confirm they fail. Also, what else is wrong with this app?
(Plain-text passwords? Showing SQL errors to users?)
