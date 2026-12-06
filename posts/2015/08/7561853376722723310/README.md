# Reason for Wait, Notify and NotifyAll are in Object class Not in Thread Class

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2015-08-06T05:27:00.001-07:00
- **Last updated:** 2023-07-09T05:28:25.707-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2015/08/reason-for-wait-notify-and-notifyall.html](https://honeyvig.blogspot.com/2015/08/reason-for-wait-notify-and-notifyall.html)
- **Blogger post ID:** `7561853376722723310`

---

## The mostly asked interview question for experienced person who have experience Nearly 2-3 years in java.

Here are some thoughts on why they should not be in Thread class which make sense to me :

1) Wait and notify is not just normal methods or synchronization utility, more than that they are communication mechanism between two threads in Java. And Object class is correct place to make them available for every object if this mechanism is not available via any java keyword like synchronized. Remember
 synchronized and wait notify are two different area and don’t confuse
that they are same or related. Synchronized is to provide mutual
exclusion and ensuring thread safety of Java class like race condition while wait and notify are communication mechanism between two thread.

####

2 )Locks are made available on per Object basis, which is another reason wait and notify is declared in Object class rather then Thread class.

3) In Java in order to enter critical section of code, Threads needs lock and they wait for lock, they don't know which threads holds lock instead they just know the lock is hold by some thread and they should wait for lock instead of knowing which thread is inside the synchronized block and asking them to release lock. this analogy fits with wait and notify being on object class rather than thread in Java.

These are just my thoughts on why wait and notify method is declared in Object class rather than Thread in Java and you have different version than me. In reality its another design decision made by Java designer like not supporting Operator overloading in Java. Anyway please post if you have any other convincing reason why wait and notify method should be in Object class and not on Thread.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
