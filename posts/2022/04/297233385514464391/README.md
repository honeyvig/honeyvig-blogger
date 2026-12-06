# C# Perceptron Tutorial

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-04-14T03:00:00.002-07:00
- **Last updated:** 2022-04-14T03:00:55.312-07:00
- **Labels:** algorithm, c-sharp, supervised learning
- **Original article:** [https://honeyvig.blogspot.com/2022/04/c-perceptron-tutorial.html](https://honeyvig.blogspot.com/2022/04/c-perceptron-tutorial.html)
- **Blogger post ID:** `297233385514464391`

---

The **Perceptron** is basically the simplest learning algorithm, that uses only one neuron.

An usual representation of a perceptron (neuron) that has **2 inputs**

Now for a better understanding:

**Input 1** and **Input 2** are the values we provide and **Output** is the result.

**Weight 1** and **Weight 2** are random
values - they’re used to adjust the input values so the error is
minimum. By modifying them, the perceptron is able to learn.

The **Bias** should be treated as another input value, that always has the value of **1** (bias = 1). It must have its own weight -> **weight 3**.

To learn, a perceptron uses **supervised learning**:
that means, we need to provide multiple inputs and correct outputs so
the weights can be adjusted correctly. Repeating this process will
constantly lower the error until the generated output is almost equal
with the desired output. When the weights are adjusted, the perceptron
will be able to ‘guess’ the output for new inputs.

## How the perceptron works

One thing that you must understand about the perceptron is that it can only handle **linear separable** outputs, as its ‘backend’ function can be written as a polynomial (weights multiplied by inputs).

Each dot from the graphic above represents an output value:

red dots

shall return **0**

green dots

shall return **1**

As you can see, the outputs can be separated by a line, so the
perceptron will know, using that line, if he has to return 0 or 1.

However that line must be positioned correctly so it separates the 2 outputs, here is where **weights** and **bias** are used:

- **input weights** will rotate that line

- **bias** will move the line to its position

## Formulas

**Output** = input[0] * weight[0] + input[1] * weight[1] + bias * weights[2]

*If the output is greater than (or equal to) **0** it returns **1**, else it returns **0**.*

**LocalError** = desiredOutput - calculatedOutput

*For 2 input values, we get one output, but that output is not always correct, so he have to calculate the error.*

**Weight[i]** = weight[i] + learningRate * localError * input[i]

*Adjusting weights for Inputs.*

**Weight[i]** = weight[i] + learningRate * localError * bias

*Adjusting weight for bias (which is 1)*

**totalError** = totalError + Math.Abs(localError)

## Coding part

Coding time! I wrote for this tutorial a simple perceptron that learns the **AND gate**, using the formulas above. Take a look:

```text
`

`
```

```text
`
```text
using System;

namespace test
{

    class Program
    {
        static void Main(string[] args)
        {
            int[,] input = new int[,] { {1,0}, {1,1}, {0,1}, {0,0} };
            int[] outputs = { 0, 1, 0, 0 };

            Random r = new Random();

            double[] weights = { r.NextDouble(), r.NextDouble(), r.NextDouble() };

            double learningRate = 1;
            double totalError = 1;

            while (totalError > 0.2)
            {
                totalError = 0;
                for (int i = 0; i < 4; i++)
                {
                    int output = calculateOutput(input[i, 0], input[i, 1], weights);

                    int error = outputs[i] - output;

                    weights[0] += learningRate * error * input[i, 0];
                    weights[1] += learningRate * error * input[i, 1];
                    weights[2] += learningRate * error * 1;

                    totalError += Math.Abs(error);
                }

            }

            Console.WriteLine("Results:");
            for (int i = 0; i < 4; i++)
                Console.WriteLine(calculateOutput(input[i, 0], input[i, 1], weights));

            Console.ReadLine();

        }

        private static int calculateOutput(double input1, double input2, double[] weights)
        {
            double sum = input1 * weights[0] + input2 * weights[1] + 1 * weights[2];
            return (sum >= 0) ? 1 : 0;
        }
    }

}

```
`
```

 

** **

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
