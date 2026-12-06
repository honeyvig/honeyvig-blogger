# Java Collection Tutorial

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2015-06-01T18:22:00.001-07:00
- **Last updated:** 2023-07-08T18:25:02.245-07:00
- **Labels:** java collection, java collection framework, java collection tutorial, java collections, java collections example, java collections framework, java example, java tutorial, list, map, set, util
- **Original article:** [https://honeyvig.blogspot.com/2015/06/java-collection-tutorial.html](https://honeyvig.blogspot.com/2015/06/java-collection-tutorial.html)
- **Blogger post ID:** `4082610045164965333`

---

##
Java Collection Framework

         The java collections are one
 of the core framework of java. The collections are most widely used by
the programmers. This collections used to write more efficient and
reusable codes , And also most of experienced interview questions are
from the java collections only.

- [What is Java Collections ?](http://ramakavanan.blogspot.in/#java-collections-overview)

- [Benefits of Java Collections](http://ramakavanan.blogspot.in/#java-collections-benefits)

- [Java Collections Interfaces](http://ramakavanan.blogspot.in/#java-collections-interfaces)

- [Collection Interface](http://ramakavanan.blogspot.in/#collection-interface)

- [Iterator Interface](http://ramakavanan.blogspot.in/#iterator-interface)

- [Set Interface](http://ramakavanan.blogspot.in/#set-interface)

- [List Interface](http://ramakavanan.blogspot.in/#list-interface)

- [Queue Interface](http://ramakavanan.blogspot.in/#queue-interface)

- [Dequeue Interface](http://ramakavanan.blogspot.in/#dequeue-interface)

- [Map Interface](http://ramakavanan.blogspot.in/#map-interface)

- [ListIterator Interface](http://ramakavanan.blogspot.in/#listiterator-interface)

- [SortedSet Interface](http://ramakavanan.blogspot.in/#sortedset-interface)

- [SortedMap Interface](http://ramakavanan.blogspot.in/#sortedmap-interface)

- [Traversing Collections](http://ramakavanan.blogspot.in/#Traversing-Collection)

- [Java Collection Classes](http://ramakavanan.blogspot.in/#java-collections-classes)

- [HashSet Class](http://ramakavanan.blogspot.in/#hashset-class)

- [TreeSet Class](http://ramakavanan.blogspot.in/#treeset-class)

- [ArrayList Class](http://ramakavanan.blogspot.in/#arraylist-class)

- [LinkedList Class](http://ramakavanan.blogspot.in/#linkedlist-class)

- [HashMap Class](http://ramakavanan.blogspot.in/#hashmap-class)

- [TreeMap Class](http://ramakavanan.blogspot.in/#treemap-class)

- [PriorityQueue Class](http://ramakavanan.blogspot.in/#priority-queue)

- [Collections class](http://ramakavanan.blogspot.in/#collections-class)

- [Synchronized Wrappers](http://ramakavanan.blogspot.in/#synchronized-wrappers)

- [Unmodifiable wrappers](http://ramakavanan.blogspot.in/#unmodifiable-wrappers)

- [Thread Safe Collection](http://ramakavanan.blogspot.in/#thread-safe-collections)

- [Collections API Algorithms](http://ramakavanan.blogspot.in/#collections-api-algorithms)

- [Sorting](http://ramakavanan.blogspot.in/#collections-sorting)

- [Shuffling](http://ramakavanan.blogspot.in/#collections-shuffling)

- [Searching](http://ramakavanan.blogspot.in/#collections-searching)

- [Composition](http://ramakavanan.blogspot.in/#collections-composition)

- [Min and Max values](http://ramakavanan.blogspot.in/#collections-min-max)

- [Java 8 Collections API Features](http://ramakavanan.blogspot.in/#java-8-collections)

- [Collection classes in a Nutshell](http://ramakavanan.blogspot.in/#collections-classes-summary)

[https://www.blogger.com/null](https://www.blogger.com/null)

###
What is Java Collections Framework?

Collections are like containers that groups multiple items in a single unit. For example; a collection of cards, list of names etc. Collections are used to store, retrieve, manipulate, and communicate aggregate data.Collections are used almost in every programming language and when Java arrived, it also came with few Collection classes; Vector, Stack, Hashtable, Array. Java 1.2 provided Collections Framework that
 is architecture to represent and manipulate Collections in a standard
way. Java Collections Framework consists of following parts:

- Interfaces: Java Collections Framework interfaces provides the abstract data type to represent collection. `java.util.Collection` is
 the root interface of Collections Framework. It is on the top of
Collections framework hierarchy. It contains some important methods such
 as `size()`, `iterator()`,`add()`, `remove()`, `clear()` that every Collection class must implement. Some other important interfaces are  `java.util.List`, `java.util.Set`, `java.util.Queue`  and  `java.util.Map`.  

- Implementation Classes:
 Java provides core implementation classes for collections. We can use
them to create different types of collections in our program. Some
important collection classes are `ArrayList`,  `LinkedList`,  `HashMap`,  `HashSet`, `TreeSet`.These
 classes solve most of our programming needs but if we need some special
 collection class, we can extend them to create our custom collection
class.                                                               Java
 1.5 came up with thread-safe collection classes that allowed to modify
Collections while iterating over it, some of them are  `CopyOnWriteArrayList`,  `ConcurrentHashMap`,  `CopyOnWriteArraySet `. These classes are in java.util.concurrent package. All the collection classes are present in `java.util` and`java.util.concurrent` package.

- Algorithms: Algorithms are useful methods to provide some common functionalities, for example searching, sorting and shuffling.

**Note**** :**  Map
 is the only interface that does not  inherits from Collection interface
 but it is part of Collections framework. All the collections framework
interfaces are present in `java.util`  packages.

Benefits of Java Collections Framework

Java Collections framework have following benefits:

- Reduced Development Effort –
 It comes with almost all common types of collections and useful methods
 to iterate and manipulate the data. So we can concentrate more on
business logic rather than designing our collection APIs.

- Increased Quality –
 Using core collection classes that are well tested increases our
program quality rather than using any home developed data structure.

- Reusability and Interoperability

- Reduce effort – to learn any new API if we use core collection API classes.

[https://www.blogger.com/null](https://www.blogger.com/null)

###
Java Collections Interfaces

         Core collection interfaces are
the foundation of the Java Collections Framework. Note that all the core
 collection interfaces are generic; for example `public interface Collection<E>`. The <E> syntax is for Generics and
 when we declare Collection, we should use it to specify the type of
Object it can contain. It helps in reducing run-time errors by
type-checking the Objects at compile-time.

         If an unsupported operation is invoked, a collection implementation throws  an `UnsupportedOperationException`.

[https://www.blogger.com/null](https://www.blogger.com/null)

###
Collection Interface

This is the root of the collection hierarchy. A collection represents a
group of objects known as its elements. The Java platform doesn’t
provide any direct implementations of this interface.

The interface has methods to tell you how many elements are in the collection (`size`, `isEmpty`), to check whether a given object is in the collection (`contains`), to add and remove an element from the collection (`add`, `remove`), and to provide an iterator over the collection (`iterator`).

Collection interface also provides bulk operations methods that work on entire collection – `containsAll`,`addAll`, `removeAll`, `retainAll`, `clear`.

The `toArray` methods are provided as a bridge between collections and older APIs that expect arrays on input.

**Note** : In JDK 8 and later the Collection interface also exposes
methods stream() and parallelStream() for obtaining sequential or
parallel streams from the underlying collection.

Iterator Interface

Iterator interface provides methods to iterate over any Collection. We can get iterator instance from a Collection using `iterator` method. Iterator takes the place of `Enumeration` in
 the Java Collections Framework. Iterators allow the caller to remove
elements from the underlying collection during the iteration. 

Iterator comes inside the java.util package. It contains the three methods to implement over the collections. They are hasNext(), next(), remove().

Set Interface

Set is a collection that cannot contain duplicate elements. This
interface models the mathematical set abstraction and is used to
represent sets, such as the deck of cards.

The Java platform contains three general-purpose Set implementations: `HashSet`, `TreeSet`, EnumSet, and `LinkedHashSet`.
 Set interface doesn’t allow random-access to an element in the
Collection. You can use iterator or foreach loop to traverse the
elements of a Set.

Example: for creating a set instance

```text
Set setA = new EnumSet();
Set setB = new HashSet();
Set setC = new LinkedHashSet();
Set setD = new TreeSet()
```

[https://www.blogger.com/null](https://www.blogger.com/null)

###
List Interface

List is an ordered
collection and can contain duplicate elements. You can access any
element from it’s index. List is more like array with dynamic length.
List is one of the most used Collection type. `ArrayList, ``LinkedList, `Vector and Stack are implementation classes of List interface.

List interface provides useful methods to add an element at specific
index, remove/replace element based on index and to get a sub-list using
 index.

Example: for creating a List instance

```text
List listA = new ArrayList();
List listB = new LinkedList();
List listC = new Vector();
List listD = new Stack();
```

**Note :** Collections class provide some useful algorithm for List – `sort`,  `shuffle`,  `reverse`,  `binarySearch`  etc.

[https://www.blogger.com/null](https://www.blogger.com/null)

###
Queue Interface

Queue is a collection used to hold multiple elements prior to
processing. Besides basic Collection operations, a Queue provides
additional insertion, extraction, and inspection operations.

Queues typically, but do not necessarily, order elements in a FIFO
(first-in, first-out) manner. Among the exceptions are priority queues,
which order elements according to a supplied comparator or the elements’
 natural ordering. Whatever the ordering used, the head of the queue is
the element that would be removed by a call to remove or poll. In a FIFO
 queue, all new elements are inserted at the tail of the queue.

LinkedList and PriorityQueue  are implementation classes of Queue interface.

Example : for creating a queue instances,

```text
Queue queueA = new LinkedList();
Queue queueB = new PriorityQueue();
```

[https://www.blogger.com/null](https://www.blogger.com/null)

###
Dequeue Interface

A linear collection that supports element insertion and removal at both
ends. The name deque is short for “double ended queue” and is usually
pronounced “deck”. Most Deque implementations place no fixed limits on
the number of elements they may contain, but this interface supports
capacity-restricted deques as well as those with no fixed size limit.

This interface defines methods to access the elements at both ends of
the deque. Methods are provided to insert, remove, and examine the
element.

LinkedList and ArrayDeque  are implementation classes of Dequeue interface.

Example: for creating a dequeue instances,

```text
Deque dequeA = new LinkedList();
Deque dequeB = new ArrayDeque();
```

[https://www.blogger.com/null](https://www.blogger.com/null)

###
Map Interface

A Map is an object that maps keys to values. A map cannot contain duplicate keys: Each key can map to at most one value.

The Java platform contains three general-purpose Map implementations:  `HashMap`, `TreeMap`, EnumMap, IdentityHashMap, Properties, HashTable, WeakHashMap and `LinkedHashMap`.

The basic operations of Map are `put`, `get`, `containsKey`, `containsValue`, `size`, and `isEmpty`.

Example:

```text
Map mapA = new HashMap();

mapA.put("key1", "element 1");
mapA.put("key2", "element 2");
mapA.put("key3", "element 3");
```

[https://www.blogger.com/null](https://www.blogger.com/null)

###
ListIterator Interface

An iterator for lists that allows the programmer to traverse the list in
 either direction, modify the list during iteration, and obtain the
iterator’s current position in the list.

A ListIterator has no current element; its cursor position always lies
between the element that would be returned by a call to previous() and
the element that would be returned by a call to next().

[https://www.blogger.com/null](https://www.blogger.com/null)

###
SortedSet Interface

SortedSet is a Set that maintains its elements in ascending order.
Several additional operations are provided to take advantage of the
ordering. Sorted sets are used for naturally ordered sets, such as word
lists and membership rolls.

Example :

```text
SortedSet setA = new TreeSet();

Comparator comparator = new MyComparator();
SortedSet setB = new TreeSet(comparator);
```

[https://www.blogger.com/null](https://www.blogger.com/null)

###
SortedMap Interface

Map that maintains its mappings in ascending key order. This is the Map
analog of SortedSet. Sorted maps are used for naturally ordered
collections of key/value pairs, such as dictionaries and telephone
directories.

Example :

```text
SortedMap mapA = new TreeMap();

Comparator comparator = new MyComparator();
SortedMap mapB = new TreeMap(comparator);
```

[https://www.blogger.com/null](https://www.blogger.com/null)

###
Traversing Collections

Collection traverse can be done using three ways. 

1. Using aggregate operations

2. Using **For-each** block

3. Using **Iterator** s

###
Java Collection Classes

Java Collections framework comes with many implementation classes for
the interfaces. Most common implementations are ArrayList, HashMap and
HashSet. Java 1.5 included Concurrent implementations; for example
ConcurrentHashMap and CopyOnWriteArrayList. Usually Collection classes
are not thread-safe and their iterator is fail-fast. In this section, we
 will learn about commonly used collection classes.

[https://www.blogger.com/null](https://www.blogger.com/null)

###
HashSet Class

This is the basic implementation the Set interface that is backed by a
HashMap. It makes no guarantees for iteration order of the set and
permits the null element.

This class offers constant time performance for basic operations (`add`, `remove`, `contains` and `size`),
 assuming the hash function disperses the elements properly among the
buckets. We can set the initial capacity and load factor for this
collection. The load factor is a measure of how full the hash map is
allowed to get before its capacity is automatically increased.

**Example:**

` ``HashSet<String> hs = ``new` `HashSet<String>();`

` ``//add elements to HashSet`

` ``hs.add(``"first"``);`

` ``hs.add(``"second"``);`

` ``hs.add(``"third"``);`

` ``System.out.println(hs);`

` ``System.out.println(``"Is HashSet empty? "``+hs.isEmpty());`

` ``hs.remove(``"third"``);`

` ``System.out.println(hs);`

` ``System.out.println(``"Size of the HashSet: "``+hs.size());`

` ``System.out.println(``"Does HashSet contains first element? "``+hs.contains(``"first"``));`

TreeSet Class

A `NavigableSet` implementation based on a `TreeMap`. The elements are ordered using their natural ordering, or by a `Comparator` provided at set creation time, depending on which constructor is used.

Refer: [Java Comparable Comparator](http://www.journaldev.com/780/java-comparable-and-comparator-example-to-sort-objects)

This implementation provides guaranteed log(n) time cost for the basic operations (add, remove and contains).

Note that the ordering maintained by a set (whether or not an explicit
comparator is provided) must be consistent with equals if it is to
correctly implement the Set interface. (See Comparable or Comparator for
 a precise definition of consistent with equals.) This is so because the
 Set interface is defined in terms of the equals operation, but a
TreeSet instance performs all element comparisons using its compareTo
(or compare) method, so two elements that are deemed equal by this
method are, from the standpoint of the set, equal.

**Example :**

`import` `java.util.TreeSet;`

 

`public` `class` `MyBasicTreeset {`

 

`    ``public` `static` `void` `main(String a[]){`

`        ` 

`        ``TreeSet<String> ts = ``new` `TreeSet<String>();`

`        ``ts.add(``"one"``);`

`        ``ts.add(``"two"``);`

`        ``ts.add(``"three"``);`

`        ``System.out.println(``"Elements: "``+ts);`

`        ``//check is set empty?`

`        ``System.out.println(``"Is set empty: "``+ts.isEmpty());`

`        ``//delete all elements from set`

`        ``ts.clear();`

`        ``System.out.println(``"Is set empty: "``+ts.isEmpty());`

`        ``ts.add(``"one"``);`

`        ``ts.add(``"two"``);`

`        ``ts.add(``"three"``);`

`        ``System.out.println(``"Size of the set: "``+ts.size());`

`        ``//remove one string`

`        ``ts.remove(``"two"``);`

`        ``System.out.println(``"Elements: "``+ts);`

`    ``}`

`}`

ArrayList Class

Resizable-array implementation of the List interface. Implements all
optional list operations, and permits all elements, including null. In
addition to implementing the List interface, this class provides methods
 to manipulate the size of the array that is used internally to store
the list. (This class is roughly equivalent to Vector, except that it is
 unsynchronized.)

The size, isEmpty, get, set, iterator, and listIterator operations run
in constant time. The add operation runs in amortized constant time,
that is, adding n elements requires O(n) time. All of the other
operations run in linear time (roughly speaking). The constant factor is
 low compared to that for the LinkedList implementation.

**Example:**

`import` `java.util.ArrayList;`

 

`public` `class` `MyBasicArrayList {`

 

`    ``public` `static` `void` `main(String[] a){`

`        ` 

`        ``ArrayList<String> al = ``new` `ArrayList<String>();`

`        ``//add elements to the ArrayList`

`        ``al.add(``"JAVA"``);`

`        ``al.add(``"C++"``);`

`        ``al.add(``"PERL"``);`

`        ``al.add(``"PHP"``);`

`        ``System.out.println(al);`

`        ``//get elements by index`

`        ``System.out.println(``"Element at index 1: "``+al.get(``1``));`

`        ``System.out.println(``"Does list contains JAVA? "``+al.contains(``"JAVA"``));`

`        ``//add elements at a specific index`

`        ``al.add(``2``,``"PLAY"``);`

`        ``System.out.println(al);`

`        ``System.out.println(``"Is arraylist empty? "``+al.isEmpty());`

`        ``System.out.println(``"Index of PERL is "``+al.indexOf(``"PERL"``));`

`        ``System.out.println(``"Size of the arraylist is: "``+al.size());`

`    ``}`

`}`

[https://www.blogger.com/null](https://www.blogger.com/null)

###
LinkedList Class

Doubly-linked list implementation of the List and Deque interfaces.
Implements all optional list operations, and permits all elements
(including null).

All of the operations perform as could be expected for a doubly-linked
list. Operations that index into the list will traverse the list from
the beginning or the end, whichever is closer to the specified index.

**Example:**

`import` `java.util.LinkedList;`

 

`public` `class` `MyBasicOperations {`

 

`    ``public` `static` `void` `main(String a[]){`

`        ` 

`        ``LinkedList<String> ll = ``new` `LinkedList<String>();`

`        ``ll.add(``"Orange"``);`

`        ``ll.add(``"Apple"``);`

`        ``ll.add(``"Grape"``);`

`        ``ll.add(``"Banana"``);`

`        ``System.out.println(ll);`

`        ``System.out.println(``"Size of the linked list: "``+ll.size());`

`        ``System.out.println(``"Is LinkedList empty? "``+ll.isEmpty());`

`        ``System.out.println(``"Does LinkedList contains 'Grape'? "``+ll.contains(``"Grape"``));`

`    ``}`

`}`

[https://www.blogger.com/null](https://www.blogger.com/null)

###
HashMap Class

Hash table based implementation of the Map interface. This
implementation provides all of the optional map operations, and permits
null values and the null key. HashMap class is roughly equivalent to
Hashtable, except that it is unsynchronized and permits null. This class
 makes no guarantees for the order of the map.

This implementation provides constant-time performance for the basic operations (`get` and `put`). It provides constructors to set initial capacity and load factor for the collection.

Further Read: [HashMap vs ConcurrentHashMap](http://www.journaldev.com/122/hashmap-vs-concurrenthashmap-%e2%80%93-example-and-exploring-iterator)

**Example:**

`public` `class` `MyBasicHashMap {`

 

`    ``public` `static` `void` `main(String a[]){`

`        ``HashMap<String, String> hm = ``new` `HashMap<String, String>();`

`        ``//add key-value pair to hashmap`

`        ``hm.put(``"first"``, ``"FIRST INSERTED"``);`

`        ``hm.put(``"second"``, ``"SECOND INSERTED"``);`

`        ``hm.put(``"third"``,``"THIRD INSERTED"``);`

`        ``System.out.println(hm);`

`        ``//getting value for the given key from hashmap`

`        ``System.out.println(``"Value of second: "``+hm.get(``"second"``));`

`        ``System.out.println(``"Is HashMap empty? "``+hm.isEmpty());`

`        ``hm.remove(``"third"``);`

`        ``System.out.println(hm);`

`        ``System.out.println(``"Size of the HashMap: "``+hm.size());`

`    ``}`

`}`

[https://www.blogger.com/null](https://www.blogger.com/null)

###
TreeMap Class

A Red-Black tree based NavigableMap implementation. The map is sorted
according to the natural ordering of its keys, or by a Comparator
provided at map creation time, depending on which constructor is used.

This implementation provides guaranteed log(n) time cost for the
containsKey, get, put and remove operations. Algorithms are adaptations
of those in Cormen, Leiserson, and Rivest’s Introduction to Algorithms.

Note that the ordering maintained by a tree map, like any sorted map,
and whether or not an explicit comparator is provided, must be
consistent with equals if this sorted map is to correctly implement the
Map interface. (See Comparable or Comparator for a precise definition of
 consistent with equals.) This is so because the Map interface is
defined in terms of the equals operation, but a sorted map performs all
key comparisons using its compareTo (or compare) method, so two keys
that are deemed equal by this method are, from the standpoint of the
sorted map, equal. The behavior of a sorted map is well-defined even if
its ordering is inconsistent with equals; it just fails to obey the
general contract of the Map interface.

**Example:**

`import` `java.util.TreeMap;`

 

`public` `class` `MyBasicOperations {`

`    ` 

`    ``public` `static` `void` `main(String a[]){`

`        ``TreeMap<String, String> hm = ``new` `TreeMap<String, String>();`

`        ``//add key-value pair to TreeMap`

`        ``hm.put(``"first"``, ``"FIRST INSERTED"``);`

`        ``hm.put(``"second"``, ``"SECOND INSERTED"``);`

`        ``hm.put(``"third"``,``"THIRD INSERTED"``);`

`        ``System.out.println(hm);`

`        ``//getting value for the given key from TreeMap`

`        ``System.out.println(``"Value of second: "``+hm.get(``"second"``));`

`        ``System.out.println(``"Is TreeMap empty? "``+hm.isEmpty());`

`        ``hm.remove(``"third"``);`

`        ``System.out.println(hm);`

`        ``System.out.println(``"Size of the TreeMap: "``+hm.size());`

`    ``}`

`}`

[https://www.blogger.com/null](https://www.blogger.com/null)

###
PriorityQueue Class

Queue processes it’s elements in FIFO order but sometimes we want
elements to be processed based on their priority. We can use
PriorityQueue in this case and we need to provide a Comparator
implementation while instantiation the PriorityQueue. PriorityQueue
doesn’t allow null values and it’s unbounded. For more details about
this, please head over to [Java Priority Queue](http://www.journaldev.com/1642/java-priority-queue-priorityqueue-example) where you can check it’s usage with a sample program.

[https://www.blogger.com/null](https://www.blogger.com/null)

###
Collections class

This class consists exclusively of static methods that operate on or
return collections. It contains polymorphic algorithms that operate on
collections, “wrappers”, which return a new collection backed by a
specified collection, and a few other odds and ends.

This class contains methods for collection framework algorithms, such as binary search, sorting, shuffling, reverse etc.

[https://www.blogger.com/null](https://www.blogger.com/null)

###
Synchronized Wrappers

The synchronization wrappers add automatic synchronization
(thread-safety) to an arbitrary collection. Each of the six core
collection interfaces — Collection, Set, List, Map, SortedSet, and
SortedMap — has one static factory method.

`public` `static`  `Collection synchronizedCollection(Collection c);`

`public` `static`  `Set synchronizedSet(Set s);`

`public` `static`  `List synchronizedList(List list);`

`public` `static` `<K,V> Map<K,V> synchronizedMap(Map<K,V> m);`

`public` `static`  `SortedSet synchronizedSortedSet(SortedSet s);`

`public` `static` `<K,V> SortedMap<K,V> synchronizedSortedMap(SortedMap<K,V> m);`

Each of these methods returns a synchronized (thread-safe) Collection backed up by the specified collection.

[https://www.blogger.com/null](https://www.blogger.com/null)

###
Unmodifiable wrappers

Unmodifiable wrappers take away the ability to modify the collection by
intercepting all the operations that would modify the collection and
throwing an `UnsupportedOperationException`. It’s main usage are;

- To
 make a collection immutable once it has been built. In this case, it’s
good practice not to maintain a reference to the backing collection.
This absolutely guarantees immutability.

- To
 allow certain clients read-only access to your data structures. You
keep a reference to the backing collection but hand out a reference to
the wrapper. In this way, clients can look but not modify, while you
maintain full access.

These methods are;

`public` `static`  `Collection unmodifiableCollection(Collection<? ``extends` `T> c);`

`public` `static`  `Set unmodifiableSet(Set<? ``extends` `T> s);`

`public` `static`  `List unmodifiableList(List<? ``extends` `T> list);`

`public` `static` `<K,V> Map<K, V> unmodifiableMap(Map<? ``extends` `K, ? ``extends` `V> m);`

`public` `static`  `SortedSet unmodifiableSortedSet(SortedSet<? ``extends` `T> s);`

`public` `static` `<K,V> SortedMap<K, V> unmodifiableSortedMap(SortedMap<K, ? ``extends` `V> m);`

[https://www.blogger.com/null](https://www.blogger.com/null)

###
Thread Safe Collections

Java 1.5 Concurrent package (`java.util.concurrent`)
 contains thread-safe collection classes that allow collections to be
modified while iterating. By design iterator is fail-fast and throws
ConcurrentModificationException. Some of these classes are `CopyOnWriteArrayList`, `ConcurrentHashMap`,`CopyOnWriteArraySet`.

Read these posts to learn about them in more detail.

- [Avoid ConcurrentModificationException](http://www.journaldev.com/378/how-to-avoid-concurrentmodificationexception-when-using-an-iterator)

- [CopyOnWriteArrayList Example](http://www.journaldev.com/1289/java-arraylist-vs-copyonwritearraylist-and-exploring-iterator)

- [HashMap vs ConcurrentHashMap](http://www.journaldev.com/122/hashmap-vs-concurrenthashmap-%e2%80%93-example-and-exploring-iterator)

[https://www.blogger.com/null](https://www.blogger.com/null)

###
Collections API Algorithms

Java Collections Framework provides algorithm implementations that are
commonly used such as sorting and searching. Collections class contain
these method implementations. Most of these algorithms work on List but
some of them are applicable for all kinds of collections.

[https://www.blogger.com/null](https://www.blogger.com/null)

###
Sorting

The sort algorithm reorders a List so that its elements are in ascending
 order according to an ordering relationship. Two forms of the operation
 are provided. The simple form takes a List and sorts it according to
its elements’ natural ordering. The second form of sort takes a
Comparator in addition to a List and sorts the elements with the
Comparator.

[https://www.blogger.com/null](https://www.blogger.com/null)

###
Shuffling

The shuffle algorithm destroys any trace of order that may have been
present in a List. That is, this algorithm reorders the List based on
input from a source of randomness such that all possible permutations
occur with equal likelihood, assuming a fair source of randomness. This
algorithm is useful in implementing games of chance.

[https://www.blogger.com/null](https://www.blogger.com/null)

###
Searching

The binarySearch algorithm searches for a specified element in a sorted
List. This algorithm has two forms. The first takes a List and an
element to search for (the “search key”). This form assumes that the
List is sorted in ascending order according to the natural ordering of
its elements. The second form takes a Comparator in addition to the List
 and the search key, and assumes that the List is sorted into ascending
order according to the specified Comparator. The sort algorithm can be
used to sort the List prior to calling binarySearch.

[https://www.blogger.com/null](https://www.blogger.com/null)

###
Composition

The frequency and disjoint algorithms test some aspect of the composition of one or more Collections.

- frequency: counts the number of times the specified element occurs in the specified collection

- disjoint: determines whether two Collections are disjoint; that is, whether they contain no elements in common

[https://www.blogger.com/null](https://www.blogger.com/null)

###
Min and Max values

The min and the max algorithms return, respectively, the minimum and
maximum element contained in a specified Collection. Both of these
operations come in two forms. The simple form takes only a Collection
and returns the minimum (or maximum) element according to the elements’
natural ordering.

The second form takes a Comparator in addition to the Collection and
returns the minimum (or maximum) element according to the specified
Comparator.

[https://www.blogger.com/null](https://www.blogger.com/null)

###
Java 8 Collections API Features

Java 8 biggest changes are related to Collection APIs. Some of the important changes and improvements are:

- Introduction of Stream API for sequential as well as parallel processing, you should read [Java Stream API Tutorial](http://www.journaldev.com/2774/java-8-stream-api-example-tutorial) for more details.

- Iterable interface has been extended with forEach() default method for iterating over a collection.

- [Lambda Expression](http://www.journaldev.com/2763/java-8-lambda-expressions-and-functional-interfaces-example-tutorial) and Functional interfaces are mostly beneficial with Collection API classes.

[https://www.blogger.com/null](https://www.blogger.com/null)

###
Collection classes in a Nutshell

Below table provides basic details of commonly used collection classes.

CollectionOrderingRandom AccessKey-ValueDuplicate ElementsNull ElementThread Safety

ArrayListYesYesNoYesYesNo

LinkedListYesNoNoYesYesNo

HashSetNoNoNoNoYesNo

TreeSetYesNoNoNoNoNo

HashMapNoYesYesNoYesNo

TreeMapYesYesYesNoNoNo

VectorYesYesNoYesYesYes

HashtableNoYesYesNoNoYes

PropertiesNoYesYesNoNoYes

StackYesNoNoYesYesYes

CopyOnWriteArrayListYesYesNoYesYesYes

ConcurrentHashMapNoYesYesNoNoYes

CopyOnWriteArraySetNoNoNoNoYesYes

I hope this tutorial explains most of the topics in java collections framework, please share your opinion with comments.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
