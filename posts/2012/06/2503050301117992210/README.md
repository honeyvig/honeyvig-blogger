# Replicating MySQL AES Encryption Methods With PHP

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2012-06-05T00:40:00.001-07:00
- **Last updated:** 2012-06-05T00:40:34.944-07:00
- **Labels:** Encryption, PHP, Security, Web Security
- **Original article:** [https://honeyvig.blogspot.com/2012/06/replicating-mysql-aes-encryption.html](https://honeyvig.blogspot.com/2012/06/replicating-mysql-aes-encryption.html)
- **Blogger post ID:** `2503050301117992210`

---

At our workplace, we process a lot of requests on the leading gift
cards and coupons websites in the world. The senior developers had a
meeting in past days to discuss working on a solution to replicate
the MySQL functions of `AES_ENCRYPT` and `AES_DECRYPT`
 in the language of PHP. This article centers on what was produced by
senior developers and how to use it in your own applications.

Security should be at the top of every developer’s mind when building
 an application that could hold sensitive data. We wanted to replicate
MySQL’s functions because a lot of our data is already AES-encrypted in
our database, and if you’re like us, you probably have that as well.

###
Why Does Encryption Matter?

We will begin by examining why security and encryption matter at all
levels of an application. Every application, no matter how large or
small, needs some form of security and encryption. Any user data you
have is extremely valuable to potential hackers and should be protected.
 Basic encryption should be used when your application stores a password
 or some other form of identifying information.

Different levels of sensitive data require different encryption
algorithms. Knowing which level to use can be determined by answering
the basic question, “Will I ever need access to the original data after
it has been encrypted?” When storing a user’s password, using a heavily
salted MD5 hash and storing that in the database is sufficient; then,
you would use the same MD5 hashing on the input and compare the result
from the database. When storing other sensitive data that will need to
be returned to its original input, you would not be able to use a
one-way hashing algorithm such as MD5; you would need a two-way
encryption scheme to ensure that the original data can be returned after
 it’s been encrypted.

Encryption is only as powerful as the key used to protect it. Imagine
 that an attacker breaches your firewall and has an exact clone of your
database; without the key, breaking the encryption that protects the
sensitive data would be nearly impossible. Keeping the key in a safe
place should always be priority number one. Many people use an `ini`
 file that’s read at runtime and that is not publicly accessible within
the scope of the Web server. If your application requires two-way
encryption, there are industry standards for protecting such data, one
being AES encryption.

###
What Is AES Encryption?

AES, which stands for Advanced Encryption Standard, was developed by
Joan Daemen and Vincent Rijmen. They named their cipher, Rijndael, after
 a play on their two names. AES was announced as the winner of a
five-year competition conducted by the National Institute of Standards
and Technology (NIST) on 26 November 2001.

AES is a two-way encryption and decryption mechanism that provides a
layer of security for sensitive data while still allowing the original
data to be retrieved. To do this, it uses an encryption key that is used
 as a seed in the AES algorithm. As long as the key remains the same,
the original data can be decrypted. This is necessary if your sensitive
data needs to be returned to its original state.

####
How Does It Work?

AES uses a complex mathematical algorithm, which we will explore
later, to combine two main concepts: confusion and diffusion. Confusion
is a process that hides the relationship between the original data and
the encrypted result. A classic example of this is the Caesar Cipher,
which applies a simple shift of letters so that A becomes C, B becomes
D, etc. Diffusion is a process that shifts, adjusts or otherwise alters
the data in complex ways. This can be done using bit-shifts,
replacements, additions, matrix manipulations and more. A combination of
 these two methods provides the layer of security that AES needs in
order to give us a secure algorithm for our data.

In order to be bi-directional, the confusion and diffusion process is
 managed by the secret key that we provide to AES. Running the algorithm
 in one direction with a key and data will output an obfuscated string,
thus encrypting the data. By passing that string back into the algorithm
 with the same key, running the algorithm in reverse will output the
original data. Instead of attempting to keep the algorithm secret, the
AES algorithm relies on complete key secrecy. According to its [cryptographic storage guidelines](https://www.owasp.org/index.php/Cryptographic_Storage_Cheat_Sheet#Rule_-_Rekey_data_at_least_every_one_to_three_years), OWASP recommends rotating the key every one to three years. The guidelines also go through methods of rotating AES keys.

####
PHP Mcrypt Specifics

PHP provides AES implementation through the Mcrypt extension, which
gives us a number of other ciphers as well. In addition to the algorithm
 itself, Mcrypt provides multiple modes that alter the security level of
 the AES algorithm to make it more secure. The two definitions that we
will need to use in our PHP functions are `MCRYPT_RIJNDAEL_256` and `MCRYPT_MODE_ECB`.
 Rijndael 256 is the encryption cipher that we will use for our AES
encryption. Additionally, the code uses an “Electronic Code Book” that
segments the data into blocks and encrypts them separately. Alternative
and more secure modes are available, but MySQL uses ECB by default, so
we will be crafting our PHP implementation around that.

###
Why Should You Avoid AES In MySQL?

Using MySQL’s AES encryption and decryption functions is very simple.
 Setting up requires less work, and it is generally far easier to
understand. Apart from the obvious benefit of simplicity, there are
three main reasons why PHP’s Mcrypt is superior to MySQL’s AES
functions:

- MySQL needs a database link between the application and database in
order for encryption and decryption to occur. This could lead to
unnecessary scalability issues and fatal errors if the database has
internal failures, thus rendering your application unusable.

- PHP can do the same MySQL decryption and encryption with some effort
 but without a database connection, which improves the application’s
speed and efficiency.

- MySQL often logs transactions, so if the database’s server has been
compromised, then the log file would produce both the encryption key and
 the original value.

###
MySQL AES Key Modification

Out of the box, PHP’s Mcrypt functions unfortunately do not provide
encrypted strings that match those of MySQL. There are a few reasons for
 this, but the root cause of the difference is the way that MySQL treats
 both the key and the input. To understand the causes, we have to delve
into MySQL’s default AES encryption algorithm. The code segments
presented below have been tested up to the latest version of MySQL, but
MySQL could possibly alter their encryption scheme. The first problem we
 encounter is that MySQL will break up our secret key into 16-byte
blocks and XOR the characters together from left to right. XOR is an
exclusive disjunction, and if the two bytes are the same, then the
output is `0`; if they are different, then the output is `1`.
 Additionally, it begins with a 16-byte block of null characters, so if
we pass in a key of fewer than 16 bytes, then the rest of the key will
contain null characters.

Say we have a 34-character key: `123456789abcdefghijklmnopqrstuvwxy`. MySQL will start with the first 16 characters.

`1``new_key = 123456789abcdefg`

The second step taken is to XOR (⊕) the next 16 characters in the value in `new_key` with the first 16.

`1``new_key = new_key ^ hijklmnopqrstuvw`

`2``new_key = 123456789abcdefg ^ hijklmnopqrstuvw`

`3``new_key = Y[Y_Y[YWI`

Finally, the two remaining characters will be XOR’d starting from the left.

`1``new_key = new_key ^ xy`

`2``new_key =  Y[Y_Y[YWI ^ xy`

`3``new_key = !"Y_Y[YWI`

This is, of course, drastically different from our original key, so
if this process does not take place, then the return value from the
decrypt/encrypt functions will be incorrect.

####
Key Padding

The second major difference between Mcrypt PHP and MySQL is that the
length of the Mcrypt value must have padding to ensure it is a multiple
of 16 bytes. There are numerous ways to do this, but the standard is to
pad the key with the byte value equal to the number of bytes left over.
So, if our value is 34 characters, then we would pad with a byte value
of 14.

To calculate this, we use the following formula:

`1``$pad_value` `= 16-(``strlen``(``$value``) % 16);`

Using our 34-character example, we would end up with this:

`1``$pad_value` `= 16-(``strlen``(``"123456789abcdefghijklmnopqrstuvwxy"``) % 16);`

`2``$pad_value` `= 16-(34 % 16);`

`3``$pad_value` `= 16-(2);`

`4``$pad_value` `= 14;`

###
MySQL Key Function

In the previous section, we dove into the issues surrounding the
MySQL key used to encrypt and decrypt. Below is the function that’s used
 in both our encryption and decryption functions.

`1``function` `mysql_aes_key(``$key``)`

`2``{`

`3``    ``$new_key` `= ``str_repeat``(``chr``(0), 16);`

`4``    ``for``(``$i``=0,``$len``=``strlen``(``$key``);``$i``<``$len``;``$i``++)`

`5``    ``{`

`6``        ``$new_key``[``$i``%16] = ``$new_key``[``$i``%16] ^ ``$key``[``$i``];`

`7``    ``}`

`8``    ``return` `$new_key``;`

`9``}`

First, we instantiate our key value with 16 null characters. Then we
iterate through each character in the key and XOR it with the current
position in `new_key`. Since we’re moving from left to right
and using modulus 16, we will always be XOR’ing the correct characters
together. This function changes our secret key to the MySQL standard and
 is the first step in achieving interoperability between PHP and MySQL.

###
Value Transformation

We run into the last caveat when we pull the data from MySQL. For the
 data encrypted with AES, the padded values that we added before
encryption will remain tacked onto the end after we decrypt. In general,
 this would go unnoticed if we were only fetching the data in order to
display it; but if we’re using any of basic string functions on the
decrypted data, such as `strlen`, then the results will be
incorrect. There are a couple ways to handle this, and we will be
removing all characters with a byte position of 0 through 16 from the
right of our value since they are the only characters used in our
padding algorithm.

The code below will handle the transformation.

`1``$decrypted_value` `= rtrim(``$decrypted_value``, ``"\0..\16"``);`

Throwing all the concepts together, we have a few main points:

- We have to transform our AES key to MySQL’s standards;

- We have to pad the value that we want to encrypt if it’s not a multiple of 16 bytes in size;

- We have to strip off the padded values after we decrypt the encrypted value from MySQL.

It’s advantageous to segment these concepts into components that can
be reused throughout the project and in other areas that use AES
encryption. The following two functions are the end result and perform
the encryption and decryption before sending the data to MySQL for
storage.

####
MySQL AES Encryption

`1``function` `aes_encrypt(``$val``)`

`2``{`

`3``    ``$key` `= mysql_aes_key(``'Ralf_S_Engelschall__trainofthoughts'``);`

`4``    ``$pad_value` `= 16-(``strlen``(``$val``) % 16);`

`5``    ``$val` `= ``str_pad``(``$val``, (16*(``floor``(``strlen``(``$val``) / 16)+1)), ``chr``(``$pad_value``));`

`6``    ``return` `mcrypt_encrypt(MCRYPT_RIJNDAEL_128, ``$key``, ``$val``, MCRYPT_MODE_ECB, mcrypt_create_iv( mcrypt_get_iv_size(MCRYPT_RIJNDAEL_128, MCRYPT_MODE_ECB), MCRYPT_DEV_URANDOM));`

`7``}`

The first line is where we get the MySQL encoded key using the previously defined `mysql_aes_key`
 function. We are not using our real key in this article, but are
instead paying homage to one of the creators of OpenSSL (among other
technologies that he’s been involved in). The next line determines the
character value with which to pad our data. The last two lines perform
the actual padding of our data and call the `mcrypt_encrypt`
function with the appropriate key and value. The return of this function
 will be the encrypted value that can be sent to MySQL for storage — or
used anywhere else that requires encrypted data.

####
MySQL AES Decryption

`1``function` `aes_decrypt(``$val``)`

`2``{`

`3``    ``$key` `= mysql_aes_key(``'Ralf_S_Engelschall__trainofthoughts'``);`

`4``    ``$val` `= mcrypt_decrypt(MCRYPT_RIJNDAEL_128, ``$key``, ``$val``, MCRYPT_MODE_ECB, mcrypt_create_iv( mcrypt_get_iv_size(MCRYPT_RIJNDAEL_128, MCRYPT_MODE_ECB), MCRYPT_DEV_URANDOM));`

`5``    ``return` `rtrim(``$val``, ``"\0..\16"``);`

`6``}`

The first line of the decrypt function again generates the MySQL version of our secret key using `mysql_aes_key`. We then pass that key, along with the encrypted data, to the `mcrypt_decrypt`
 function. The final line returns the original data after stripping away
 any padded characters that we might have used in the encryption
process.

###
See It In Action

To show that the encryption and decryption schemes here do in fact
work, we must exercise both encryption and decryption functions in PHP
and MySQL and compare the results. In this example, we have integrated
the `aes_encrypt`/`aes_decrypt` and key function
into a CakePHP model, and we are using Cake to run the database queries
for MySQL. You can replace the CakePHP functions with `mysql_query`
 to obtain the results outside of Cake. In the first group, we are
encoding the same data with the same key in both PHP and MySQL. We then `base64_encode`
 the result and print the data. The second group runs the MySQL
encrypted data through PHP decrypt, and vice versa for the PHP encrypted
 data. We’re also outputting the result. The final block guarantees that
 the inputs and outputs are identical.

`01``define(``'MY_KEY'``,``'Ralf_S_Engelschall__trainofthoughts'``);`

`02` 

`03``// Group 1`

`04``$a` `= ``$this``->User->aes_encrypt(``'test'``);`

`05``echo` `base64_encode``(``$a``).``''``;`

`06` 

`07``$result` `= ``$this``->User->query(``"SELECT AES_ENCRYPT('test', '"``.MY_KEY.``"') AS enc"``);`

`08``$b` `= ``$result``[0][0][``'enc'``];`

`09``echo` `base64_encode``(``$b``).``''``;`

`10` 

`11``// Group 2`

`12``$result` `= ``$this``->User->query(``"SELECT AES_DECRYPT('"``.``$a``.``"', '"``.MY_KEY.``"') AS decc"``);`

`13``$c` `= ``$result``[0][0][``'decc'``];`

`14``echo` `$c``.``"<br>"``;`

`15` 

`16``$d` `= ``$this``->User->aes_decrypt(``$b``);`

`17``echo` `$d``.``"<br>"``;`

`18` 

`19``// Comparison`

`20``var_dump(``$a``===``$b``);`

`21``var_dump(``$c``===``$d``);`

####
Output

The snippet below is the output when you run the PHP commands listed above.

`1``L8534Dj1sH6IRFrUXXBkkA==`

`2``L8534Dj1sH6IRFrUXXBkkA==`

`3``test`

`4``test`

`5``bool(true) bool(true)`

###
Final Thoughts

AES encryption can be a bit painful if you are not familiar with the
specifics of the algorithm or familiar with any differences between
implementations that you might have to work with in your various
libraries and software packages. As you can see, it is indeed possible
to use native PHP functions to handle encryption and decryption and to
actually make it work seamlessly with any legacy MySQL-only encrypted
data that your application might have. These methods should be used
regardless so that you can use MySQL to decrypt data if a scenario
arises in which that is the only option.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
