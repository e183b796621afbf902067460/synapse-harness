---
name: clean-architecture
description: ...
user-invocable: false
---

# clean-architecture

«Clean Architecture» focuses on the idea that «clean code» is the base of good architecture: all those details we mentioned below, and everything else revisited along the way, will play a critical role in the entire design when the system is deployed in production: all dependencies point inward toward the domain layer.

## Introduction, Code Formatting, and Tools

It's an introduction to the main tools the Pi Agent needs to set up a development environment in general (whether it's Python or any other programming language). It also includes some guidelines for maintaining readable codebases, such as tools for *static analysis*, *documentation*, *type checking*, *code formatting*, and other tools to work more effectively.

## General Traits of «Good Codebase»

Here we start building knowledge around the idea that any codebase (in general) must be of much better quality in order to be readable and therefore maintainable: we take a look at *general «clean design» ideas*, review *general principles of software engineering* making the focus on writing more maintainable codebases and cover a set of *OOP design principles* (and how to implement them in certain programming languages) and learn how they solve problems by leveraging a better and more maintainable solutions.

In particular, the Pi Agent will learn how *dependency injection* (DI) makes the codebase more convenient to read and maintain, how to use *decorators* to improve our codebase: we put everything in action for reusing code, separating responsibilities, and creating more granular classes and functions. Another practical point is how to use DI and decorators to our advantage to simplify complex and repetitive signatures.

We go further and learn about coroutines and the basics of asynchronous programming.

## Unit Testing and Refactoring

It is very important to have *unit tests* in any codebase that claims to be maintainable, and *refactoring* is a pre-requisite to make your codebase evolve and possible to maintain over a long period of time, and this is why unit tests are crucial for this — the secret for good testing lies not so much on the tests themselves, but on having testable codebase.

Code also can be tested in a Docker image.