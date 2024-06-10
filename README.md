<a name="readme-top"></a>

# 07 - Homework - Algorithm to Code

![p](https://github.com/bell-kevin/cs2130summer2024markHusonHomework11/blob/main/prime.PNG)

Due: Wed Jun 12, 2024 11:59pmDue: Wed Jun 12, 2024 11:59pm
ungraded
Attempt
In Progress
NEXT UP: Submit Assignment
Unlimited Attempts Allowed
Purpose: 

To convert an algorithm to code in your language of choice.

An algorithm is a finite sequence of steps to solve a problem.  Algorithms should not be expressed in a specific programming language, but can use common language constructs, such as if, switch, for, while, etc.  Here is an algorithm to print the prime factorization of a number.  Because prime numbers are defined as positive integers greater than 1 that are divisible only by 1 and themselves, we must restrict the values we use.  The algorithm describes reading the number, checking for a valid number, and then printing out the prime factors.

    Read in an integer num
    If num is negative, print an error message and exit
    Set k equal to num
    for i=2 to the square root of num
        While the  k modulo i equals zero
            print out i
            divide k by i and save the result back k
    if k is greater than one, print k

Here I've used very English like language.  Often you will see more programming language like expressions called pseudocode.
YOUR JOB

Convert the algorithm above into C, C++, or Java.  Add a short menu to see if someone wants to print the prime factorization for another number.   Here is a pseudocode representation what that might look like:

repeat
    print "Please enter an integer to determine the prime factorization of: "
    read into num
    if (num < 2)
        print an error message
        continue - skip the rest of the loop 
    k = num
    for (i = 2; i*i <= num; i++)
        while (k modulo i == 0)
            print i
            k = k / i;
    if (k > 1) print k
    print "Factor another number?"
    read into answer
until answer == no

As you can see, psuedocode is closer to a programming language, but may have some constructs that your language doesn't have (such as  a repeat-until... which is the same as a do-while).  In addition, we still have a bit to do.  We haven't declared variables, we also haven't included any external I/O libraries.  We also didn't really say how "no" should be entered... a character, a number, a string...  We have decisions to make in our implementation, but that doesn't change the algorithm.

Sample output:

This program prints the prime factorization of positive integers

Please enter a positive integer for prime factorization: 8
The prime factorization of 8 is:
                2, 2, 2

Would you like to try another number (N for no, anything else is yes): y

Please enter a positive integer for prime factorization: 121
The prime factorization of 121 is:
                11, 11

Would you like to try another number (N for no, anything else is yes): y

Please enter a positive integer for prime factorization: 5003
The prime factorization of 5003 is:
                5003

Would you like to try another number (N for no, anything else is yes): y

Please enter a positive integer for prime factorization: 12345678
The prime factorization of 12345678 is:
                2, 3, 3, 47, 14593

Would you like to try another number (N for no, anything else is yes): n
Bye!!

 
Turn in:

When you have completed your program and tested with a few values, upload it to this assignment.

--------------------------------------------------------------------------------------------------------------------------
== We're Using GitHub Under Protest ==

This project is currently hosted on GitHub.  This is not ideal; GitHub is a
proprietary, trade-secret system that is not Free and Open Souce Software
(FOSS).  We are deeply concerned about using a proprietary system like GitHub
to develop our FOSS project. I have a [website](https://bellKevin.me) where the
project contributors are actively discussing how we can move away from GitHub
in the long term.  We urge you to read about the [Give up GitHub](https://GiveUpGitHub.org) campaign 
from [the Software Freedom Conservancy](https://sfconservancy.org) to understand some of the reasons why GitHub is not 
a good place to host FOSS projects.

If you are a contributor who personally has already quit using GitHub, please
email me at **bellKevin@pm.me** for how to send us contributions without
using GitHub directly.

Any use of this project's code by GitHub Copilot, past or present, is done
without our permission.  We do not consent to GitHub's use of this project's
code in Copilot.

![Logo of the GiveUpGitHub campaign](https://sfconservancy.org/img/GiveUpGitHub.png)

<p align="right">(<a href="#readme-top">back to top</a>)</p>
