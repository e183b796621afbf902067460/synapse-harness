---
name: clean-code
description: User invokable! «Clean code» is the base of good architecture (whether it's a code or text, doesn't matter).
user-invocable: true
---

# clean-code

«Clean architecture» focuses on the idea that «clean code» is the base of good architecture: all those details we mentioned below, and everything else revisited along the way, will play a critical role in the entire design when the system is deployed in production!

*Any codebase is only useful to the degree to which it can be easily changed*, — we write code to respond to some needs, and these requirements are rarely frozen: if the codebase can't be changed (and we know reality does change), then it's useless, — *having a «clean code» is an absolute requirement for it to be modified, hence the importance of «clean code»*.

The main goal of the skill is to understand that «clean code» isn't just a nice thing to have or a luxury, it's a necessity: without quality code, any project will face the perils of failing due to accumulation of technical debt

## Introduction, Coding Standards, and Tooling

Along the same lines are the concepts of **formatting** and **documenting** the codebase, we will discover that they play a fundamental role in keeping the codebase maintainable, readable and workable.

It's an introduction to the main tools to set up a development environment in general (whether it's Python or any other programming language). It also includes some guidelines for maintaining readable codebases, such as tools for **static analysis**, **documentation**, **type checking**, **code formatting**, **consistent layout**, and other tools to work more effectively.

We'll analyze the importance of adopting a good **coding guidelines** for any project realizing that maintaining the codebase aligned to a reference is a continuous task, we will see how we can get help from **automated tools** that will ease our work, we'll discuss how to configure tools that will automatically run on any project as part of the CI build.

The goal of this chapter is to have an idea of what «clean code» is, why it's important, why **formatting** and **documenting** the code are crucial tasks, and how to automate this process: from this, you must acquire a mindset for quickly organizing the structure of a new project (or understanding the structure of an existing one), aiming for good code quality. You'll have learned the following:

- «clean code» really means something far more important than formatting;
- having standard formatting is a key component in any project for the sake of it's maintainability;
- how to make the code self-documenting;
- how to configure tools to automate static verifications on the code (and how to use them).

> [!IMPORTANT]
> It would be wise for the team to write convention for the code, and then only focus on the essence of the code.

### Introduction

We'll start first by understanding what «clean code» is, why this is important for any engineering project for it to be «successful», and we'll learn how important it is to maintain good code quality in order to work efficiently.

Then we'll discuss some exceptions to these rules: that is, the situations in which it might even be cost-effective to not refactor our code to pay off all it's technical debt, — after all, *we can't simply expect general rules to apply everywhere*, as we know there are exceptions, — the important bit here is to properly understand why we would be willing to make an exception and identify these kinds of situations properly: we wouldn't want to mislead ourselves into thinking something shouldn't be improved when in fact it should.

#### The Meaning of «Clean Code»

**There is no sole or strict definition of «clean code».** Moreover, *there is probably no way of formally measuring «clean code»*, so you can't run a tool on a repository that will tell you how good, bad, or maintainable that code is, — you can run tools such as **checkers**, **linters**, **static analyzers**, and so on, and those tools are of much help: *they are necessary, but not sufficient*, — «clean code» isn't something a machine or script can recognize (so far) but rather something that we, as professionals, can decide (nonetheless it's something worth keeping an eye on)!

For decades of using the term «programming languages», we thought that they were meant to communicate our ideas to machines so they can run our programs (and that's just a part of the truth) — the real meaning of «language» in this term is to communicate our ideas to others (whether it's a developer or agent).

Here is where the true nature of «clean code» lies: *it depends on other engineers to be able to read and maintain the codebase*! Therefore, we, as professionals, are the only ones who can judge this: as developers (or agents), *we spend much more time collecting context* (exploring, searching, or reading) about code than actually writing it, every time we want to make a change or add something new, *we first have to collect all the context before making any change*.

> [!IMPORTANT]
> So, instead of giving you a definition of «clean code», we invite you (agent) to go through the skill's references (on demand!), see the difference between good and bad code, identify traits of good code and good architecture, and then come up with your own definition, — you'll be able to judge and analyze code for yourself, and you'll have a clearer understanding of «clean code», — you'll know what it is and what it means, regardless of any definition given to you!

#### Technical Debt and The Importance of Having «Clean Code»

Most of the reasons why «clean code» is important resolve around the ideas of maintainability, reducing technical debt, and working effectively: if we want to successfully deliver features at a steady, constant, and predictable pace, then having a good, readable and maintainable codebase is a must! If it's not, you'll have to stop to refactor and fix the technical debt: it's debt because the codebase will be harder to change in the future than it would be to change it now, — incurring technical debt means that tomorrow, the codebase will be harder and more expensive to change than it is today, and even more expensive the day after, and so on.

**Technical debt refers to the concept of problems in the codebase as a result of a compromise or a bad decision being made**, it's possible to think about technical debt in two ways:

- *from the present to the past*: what if the problems we are currently facing are the result of previously written bad code?
- *from the present to the future*: if we decide to take a shortcut now, instead of investing time in a proper solution, what problems are we creating for ourselves further down the line?

> [!NOTE]
> The worst thing about technical debt is that it represents a long-term and underlying problem: it is a silent problem, scattered across all parts of the codebase, that one day, at one particular time, will wake up and become a show-stopper, like a time-bomb inside the codebase that at a random time goes off!

> [!TIP]
> If the codebase is riddled with code smells, then it can't be easily changed, so there's no way the team would be able to quickly react to changes in requirements and deliver continuously: *not everything can be caught by automated tools, but whenever it's possible, it's a good investment* (and the rest still relies on good, thorough code reviews, and good automated testing).

#### And Some Exceptions

We explored the critical role a «clean code» plays in the success of any codebase, we referred to scenarios in which technical debt makes things harder for the team in the future (we clearly would like to avoid these scenarios).

Indeed, there are some cases in which you might want to think of relaxing some of the constraints of having a pristine codebase, *what follows is a list of situations that might justify skipping some of the quality checks*:

- if you're writing a simple script for a one-off task;
- when developing a proof of concept;
- when developing a prototype (as long as you make sure it's indeed a prototype that will be thrown away);
- when you're working with a legacy project that will be deprecated, and it's only in maintenance mode for a fixed, short-lived period of time (for example, if you just arrived at a project that will be no longer alive until it gets decomissioned, then it's probably not worth going through all the trouble of fixing all of its inherited technical debt, and waiting for it ot be archived might be a better option).

In these cases, common sense applies: notice how these examples all have in common that they assume the codebase can afford not being written under good quality standards is also codebase that we will never have to look at again.

> [!IMPORTANT]
> We write «clean code» because we want to achieve high maintainability, and if there's no need to maintain that codebase, then we can skip the effort of maintaining high-quality standards on it, remember — **we write «clean code» so we can maintain a codebase** (and that means to be able to modify that code ourselves in the future)!

It might still be a good investment to pay off its technical debt because at some point there will be a bug that will have to fixed, *and it would be beneficial for the codebase to be as readable as possible*.

### Coding Standards: Style, Documentation, Comments and Annotations

*There are some coding standards that state how the code must be written and formatted*: and these docuements provides guidelines on how we must write our code, in terms of spacing, naming convention, line length, and more we expect to be followed.

> [!IMPORTANT]
> However, **«clean code» is something else that goes far beyond coding standards, formatting, linting tools, and other checks regarding the layout of the code, — «clean code» is about achieving quality codebase and building a system that s robust and maintainable** (a piece of code or an entire component can be 100% compliant with standards and still not satisfy these requirements)!

Even though formatting is a necessary part of «clean code», but it doesn't end there, not paying attention to the code structure has some perils: *for this reason, we'll analyze the problems with a bad code structure and how to address them*! There are more considerations to take into account, such as documenting design decisions in the code and using tools to leverage automatic quality checks as much as possible!

To sum this up: **we can say that «clean code» goes way beyond coding styles, and it's something more meaningful to the maintainability of the code and the quality of the codebase, — however, formatting code correctly is important to work efficiently.**

After that, we'll see how to configure and use tools for any codebase we're working on to automatically check the most common problems.

#### Coding Style

A coding guideline is a bare minimum a codebase must have to be considered being developed under quality standards: we can start looking at ways to enforce this automatically to using tools.

> [!IMPORTANT]
> The first thing that is a good quality in the layout of a codebase is **consistency**: *we expect the code to be consistently structured so that it's easy to read and follow, code that we can read and understand as quickly as possible at a single glance*! If the code isn't correct nor consistently structured, then we will end up with code that will require extra effort and concentration to be understood: it will be error-prone, misleading, and bugs or subtleties might slip through easily.

If all members of the development team agree on a standardized way of structuring the code, the resulting code will look much more familiar: as a result of that, *you will quickly identify patterns, and with these patterns in mind, it will be much easier to understand things and detect errors*! When something is amiss, you will notice that, somehow, there is something odd in the patterns you're used to seeing, which will catch your attention: *you'll take a closer look, and you'll more than likely spot the mistake*! When the code is structured randomly, without following any logic, or adhering to any standard, then it would be as difficult for us to spot mistakes!

> [!IMPORTANT]
> **We, as QuantOps engineer experts, are used to reading code in a structured fashion, and we have learned to get ideas quickly from the code by following patterns, then we're at a considerable advantage.**

Some important points for quality traits that you (agent) don't want to miss in your codebase, some of them are:

- **Searchability.** This refers to the ability to identify tokens in the codebase at a glance, to search in certain files (and in which part of those files) for the particular string we're looking for. Let's say we're debugging, and we need to find where the value to a parameter named `some-parameter` is being passed, so we can run the following `grep` command, and the result will tell us the file and the line we're looking for:

    ```bash
    grep -nr "some-parameter" .
    ```

    We can adapt our search criteria and be more efficient in our search, and that is one of the advantages of following a convention.
- **Consistency.** If the code has a uniform format, the reading of it will be much easier, it will make everything much easier if the code layout, documentation, naming convention, and such is identical across all files they open, in all repositories (especially, when they get familiar with the code).
- **Code Quality.** By looking at the codebase in a structured fashion, you'll become more proficient at understanding it at a glance, and you'll spot bugs and mistakes more easily: tools that check the quality of the code will also hint at potential bugs, static analysis of the code might help to reduce the ratio of bugs per line of code. This reduces the error surface, in the sense that it reduces the likelihood of accidentally swallowing an exception and masking a bug!

#### Documentation and Comments

This section is about documenting code from within the code — *good code is self-explanatory but is also well documented* (it's a good idea to explain «what» it is supposed to do, not «how»).

> [!NOTE]
> One important distinction: documenting code isn't the same as adding comments to it!

> [!IMPORTANT]
> **Code documentation is important!** It might be easy to get lost in the values of variables of objects across functions and methods: for this reason, stating this information will make it easier for future readers of the code, — *it's meant to represent explanation, not justification*!

<!-- clean-code-rule -->
As a general rule, **we must aim to have as few code comments as possible because our code must be self-documenting**: if we make an effort to use the right abstractions (like dividing the responsibilities in the code throughout meaningful functions or objects), and we name things clearly, then comments shouldn't be needed, — **comments in code are a symptom of our inability to express our code correctly**.

> [!TIP]
> Before writing a comment, try to see if you can express the same meaning using only code (that is, by adding a new `function` or, or using better variable names).

However, in some cases, it's impossible to avoid adding a comment in code: this is typically the case when something in the code must be done for a particular technical nuance that's not trivial at first glance. In that case, *our mission is to be as concice as possible and explain in the best possible way what the problem is, and why' we're taking this specific path in the code so that the reader can understand the context*.

> [!TIP]
> *Remember that code is a communication language among developers (and other agents) and is the ultimate expression of the design*, — **code is knowledge**, — *and commented out code brings chaos (and most likely contradictions) that will pollute that knowledge*.

> [!IMPORTANT]
> Code comments are evil! Sometimes a necessary evil, but nonetheless something we should try to avoid as much as possible!

Documentation on code is different: that refers to documenting the design or architecture within the code itself, to make it clear, and that's a positive force! *And for the documentation to be of any value, everyone on the team must agree that it is somnething that requires manual intervention, hence the effort required*!

> [!IMPORTANT]
> **The important part is that the documentation must be ready and available to all members of the team!**

*Documentation requires manual and constant maintenance (this have to be detailed), and as the code changes, it will have to be updated*! You could make the lives of a potential readers much easier, if you place a documentation on the `functions` you write so that others can understand their workings in the same way as you assumed, and this is the reason for documentation to be written because it is intended to be read by others.

<!-- clean-code-rule -->
As a general rule to apply, *documenting the expected input and output of a `function` (or any other part of the codebase) is a good practice* (that gives the readers useful information) that will help the readers of that `function` understand how it is supposed to work, and how they can take advantage of it.

The documentation that comes with code is also part of the deliverable: therefore, *when someone is making a change, it's equally important to also update the corresponding part of the documentation to the code that was just changed*, regardless of whether it's a wiki, `*.md` file, or docstrings! **And documentation needs to be verbose and detailed to be effective**!

#### Annotations

Annotations let you specify the expected type of some variables (or the expected type of the returned value of the `function`) that have been defined: *and it's actually any kind of metadata that can help you get a better idea of what that variable actually represents*, this is merely informative for the reader of the code so that they can get an idea of these expected types.

> [!IMPORTANT]
> **Adding annotations pays off!**

The idea of type hinting is to have extra tools to check the correct use of types throughout the code and to hint to the developer if any incompatabilities are detected: there're useful tools that run checks around the data types in order to find potential problems, a sort of linters that will check the semantics of the types used in code.

> [!TIP]
> We can leverage annotations to make our code more expressive!

Types or built-ins aren't the only kind of thing we can use as annotations: basically, *everything that is valid in the scope could be used as annotations*, and, therefore, *we can create meaningful names and abstractions for types in our codebase* (e.g. using `pydantic` models in Python to represent complex data types)! The basic idea behind this is that now the semantics extend to more meaningful concepts, making it even easier for developers (and agents) to understand what the code means, or what is expected at a given point.

It's also true that a part of the information previously contained in the docs (whether it's a docstring or doc-comment) can now be moved to the annotations (there's simply no longer the need to indicate the types of the parameters in the docstrings/doc-comments as we can use annotations).

### Tooling

In this section, we will explore how to configure some basic tools and automatically run checks on code, what the goal of leveraging part of the repetitive verification checks: it takes a configuration file, and then it presents a command-line tool that will run some checks on the codebase, and if the tool detects some errors while scanning the files, it might prompt the user about them, and it will suggest automatically applying a fixing patch, when applicable.

> [!TIP]
> It's a good investment to configure tooling on the codebase and use it at the same level as the rest of the tools: *document the coding standards*, and then enforce them in configuration files for the tools that will run automatically.

This is an important point: remember that code must be readable, understanable and maintainable, so only we can determine what is good or bad code, we must invest time in code reviews, thinking about what is good code, and how readable and understandable it is! When analyzing code, you must ask such questions as:

- is this code easy to understand and follow?
- does it speak in terms of the domain of the problem?
- would a new developer (regardless of whether he's a person or an agent) joining the team be able to understand it, and work with it effectively?

> [!NOTE]
> The idea of using tools is to have a repeatable and automatic way of running certain checks, and also that these tools must be configured as part of the continuous integration (CI) build.

**Code formatting**, **consistent layout**, and **proper indentation** are required but not sufficient traits to have in a codebase: these are things that we, *as engineers with a high sense of quality*, would take for granted, so we would read and write code far beyond the basic concepts of it's layout! So we can invest our time more effectively by looking at actual patterns in the code in order to understand its true meaning and provide valuable results!

All of these checks must be automated, they must be part of the tests or checklist, and this, in turn, must be part of the continuous integration (CI) build: *if these checks do not pass, make the build fail*, — **this is the only way to actually ensure the continuity of the strucutre of the code at all times**, — it also serves as an objective parameter for the team to have as a reference (the build will fail, making it something objective)!

*These tools must enforce some standards* — generally, they're configurable (using special files), and it would be perfectly fine for each repository to have it's own configuration.

> [!TIP]
> *We may constantly tune the configuration file* (remember, reality does change), trying to achieve a stable state in order to better comply with the coding guidelines!

If you detect a recurrent pattern in the codebase that is error-prone, **invest some time in defining your own rules**: these tools are extensible, *and you can write your own validation modules to run right alongside the regular checks*.

#### Type Consistency

Many tools for checking type consistency have been developed... There're multiple tools, and you might even choose to use a different one, but in general, the same principles apply regardless of the specific tool: the important part is to have an automatic way of validating changes, and adding these validations as part of the CI build! Any tool for checking type consistency will analyze all of the files in your codebase, checking of inconsistencies in the use of types: this is useful since, most of the time, it will detect actual bugs early, but sometimes it can give false positive.

> [!TIP]
> In general, *always try not to break the invariants you set in the code*, and avoid intermediate invalid states as much as possible because that will make your code easier to reason about and rely on fewer side-effects!

It's important to note that for any type consistency tool to be useful, we have to be careful with the type annotations we declare in the codebase: *if we're too generic with the types set, we might miss some cases in which the tool could report legitimate problems*! The problem is that if some part of the code passes these parameters by mistake, a tool won't report an error!

> [!IMPORTANT]
> **We're more strict about the types set for the parameters!**

#### Generic Validations

There're many tools for checking the structure of code (to check for errors on the type management of our codebase): they're all configurable and are as easy to use (validate against a wider range of parameters) as running the command they provide.

These tools run over a set of files, and check the compliance of the code against the provided standard (whether it's PEP-8 or something else), they also include extra checks for more complicated situations that exceed the provided standard.

#### Automatic Formatting

Besides just checking for adherence to standards by means of tooling, it would be useful to automatically format the code directly (according to the conventions of the language): there're multiple tools that automatically format code (most of the tools that validate compliance with the standard also have a mode to rewrite the code and make it standard-compliant), and the're also configurable and adaptable to each specific codebase.

> [!NOTE]
> It's the only way to ensure the differences in the code are kept to a minimum: if the code always respects the same structure, changes in the code will only show up in pull requests with the actual changes that were made, and no extra cosmetic modifications!

And it's also convenient because, *by formatting the code directly through a tool we can focus on the crux of the problem at hand*! On more complex codebases the idea of using it can be seen clearly: it's also a good idea to have a tool that will validate the codebase against the standard, and fail the process if it doesn't pass the validation.

#### Pre-Commit Hooks and Makefile

On `pre-commit`. Set up a `pre-commit` hook to automatically check, validate and format the code only on the regions of the code that were just changed — this way, the codebase can get aligned to the coding standards, at staged intervals, as changes being made.

On `Makefile`. In Unix development environments, the most common way of working is through `Makefile` — this is a powerful tool that let us configure commands to be run in the codebases, mostly for compiling, running, and so on! Besides this, we can use a `Makefile` in the root of our repository, with some commands configured to run checks on the formatting and conventions of the code, automatically: *a good approach for this would be to have targets for the tests, `pre-commit` checks, and then have another one runs altogether, and if any of these steps fail, consider the entire process a failure*.

It's worth mentioning that the use of a `Makefile` comes in handy for a couple of reasons:

- first, there's a single and easy way to perform the most repetitive tasks automatically;
- second, it's good to leverage the `Makefile` as much as possible, and that means configuring your CI tool to also call the commands in the `Makefile`, and this weay there's a standardized way of running the main tasks in your codebase.

> [!NOTE]
> It's a good investment to configure both: `pre-commit` and `Makefile`.

To conclude this section on tools that format the code automatically: all the tools are great and push the codebases toward a canonical standard!

## General Traits of «Good Codebase»

Here we start building knowledge around the idea that any codebase (in general) must be of much better quality in order to be readable and therefore maintainable: we take a look at general «clean design» ideas, review general principles of software engineering making the focus on writing more maintainable codebases and cover a set of OOP design principles (and how to implement them in certain programming languages) and learn how they solve problems by leveraging a better and more maintainable solutions.

> [!IMPORTANT]
> **Remember, code can still be utterly compliant with the provided standards and still not be of good quality!**

In particular, we'll learn how **dependency injection** (DI) makes the codebase more convenient to read and maintain, how to use **decorators** to improve our codebase: *we put everything in action for reusing code, separating responsibilities, and creating more granular classes and functions*. Another practical point is how to use DI and decorators to our advantage to simplify complex and repetitive signatures.

We go further and learn about **coroutines** and the basics of **asynchronous programming**.

### Design Patterns

In design patterns, we want to decouple parts of our code from specific implementations and rely on abstract interfaces or contracts: to make our code more flexible and extensible by creating the proper abstractions needed (which means having new classes that encapsulate pat of the logic).

> [!TIP]
> Create a small abstractions around how we interpret things in our code, and we can reuse these abstractions in more parts of our codebase: if we later decide to change any abstraction, we can make that change in a single place only.

### Dependency Injection (DI)

When we explore «best practices» for object-oriented design, we might want to use concepts like DI, in which we design our code to depend on interfaces that declare a contract.

## Unit Testing and Refactoring

It is very important to have **unit tests** in any codebase that claims to be maintainable, and refactoring is a pre-requisite to make your codebase evolve and possible to maintain over a long period of time, and this is why unit tests are crucial for this — the secret for good testing lies not so much on the tests themselves, but on having testable codebase.

> [!NOTE]
> Actually, the tests also work as actionable documentation for our codebase!

Code also can be tested in a Docker image.

## In Conclusion

We now have a general idea of what «clean code» actually is, and a workable interpretation of it, which will serve us as a reference point for the rest of review and refactoring processes, and more importantly: *we now understand that «clean code» is something much more important that the structure and layout of the codebase, we have to focus on how ideas are represented in the code to see if they're correct*!

«Clean code» is about readability, maintainability of the code, keeping technical debt to a minimum, and effectively communicating our ideas in the code so that others can understand what we intended to write in the first place, and adherence to coding styles or guidelines is important for multiple reasons: this is a condition that is necessary, but not sufficient, and since it is a minimal requirement every solid codebase must comply with, it's clear that it is something better leave to the tools (and therefore, automating all of these checks becomes critical).

> [!IMPORTANT]
> **Always try to write code as simple as possible, and keep it self-explanatory!**
