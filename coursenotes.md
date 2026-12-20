# The Math Behind Epidemic Simulations - Course Notes

Anyone can read these; students who need help with homework, volunteers who want to review content before the class starts, whatever. Enjoy.

## DAY 1 - OVERVIEW

### Modeling natural systems.

A **model** is a simplification of a complex system. (For example, a map is a model of the geography of a certain location. It doesn't show every blade of grass or pebble, but it shows most of the important things like where forests and mountains are.)

Modeling natural systems can help us understand how they work, and predict how they will behave in the future. They also help us recognize the **emergent properties** of these systems. Emergent properties are patterns that you can only recognize by looking at a system as a whole and how the pieces of it work together, but that you don't see reflected in these pieces. (For example, a flock of birds or school of fish can move in a complex way as a group, but the individual birds or fish don't decide to move in that way.)

To create working models, we have to engage in **systems thinking**. This means we can't always focus on the details of every little piece of a system - rather, we have to look at the relationships between these pieces and their similaries and differences. We're not trying to create an exact copy of a natural system, we're trying to create an abstract model based on what we want to know.

Another part of creating models is **model appraisal**. Look critically at a model you've created - does it answer the questions you want it to answer? Is the complexity of the model appropriate to your goals? (For example, you don't want to spend weeks working on a complex, resource-intensive model that can only forecast the next month or so.)

### Epidemic modeling.

Models that focus on the transmission of infectious diseases help public health authorities take preventative measures, and simulate the efficacy of these measures. With outbreaks of diseases we know little about or haven't seen outbreaks of in the past, creating good models can be challenging due to a lack of data.

Because it often takes time for new incidences or cases of a disease to be reported. **Nowcasting** is a system in which up-to-date data is estimated, within a margin of error. So, for example, instead of implementing policy decisions based on last week's number of disease cases, a nowcast would be used to predict this week's likely number of disease cases. This is useful, especially when the rate at which a disease spreads is faster than the rate at which data about it can be gathered. It can also build off of incomplete but up-to-date data.

We'll explore two examples of ways that epidemics are commonly modeled: **compartmental** and **agent-based** models. (We'll talk about these in more detail later.)

### Mathematics used for these models.

When we explore agent-based models, we'll talk about:
	- Graph theory (Nodes, edges, degree, degree distribution, clustering, connectedness)
	- Probability theory (Randomness, calculating probabilities, expected value, event independence)

When we explore compartmental models, we'll talk about:
	- Exponential and geometric growth
	- Very easy calculus concepts (rates of change, estimating derivatives by finding tangent lines to a curve)
	- Euler method

### Sources.
- https://www.cdc.gov/cfa-modeling-and-forecasting/modeling-handbook/mh-overview.html
- https://en.wikipedia.org/wiki/Emergence
- https://en.wikipedia.org/wiki/Systems_thinking
- https://www.cdc.gov/cfa-modeling-and-forecasting/modeling-handbook/mh-modelappraisal.html
- https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html

## DAY 2/3 - AGENT-BASED MODELS

### Agent-based models.

**Agents** are individuals within a group that have a certain status. In this case, they represent people that can be impacted in some way by the disease. Agents may have attributes like age, preexisting medical conditions, vaccination status, and other factors that affect their susceptibility to the disease, in addition to whether or not they're infected.

These agents are related to each other through a network, called a **contact structure**, which shows which people are able to directly transmit the disease to other people due to close contact with them. (For example, you'll quickly catch a disease from your best friend due to your frequent contact with them , while if your best friend's cousin's girlfriend's teacher is sick it'll likely be transmitted to several others on its way to you.)

ABMs can be used to generate **transmission trees**. There are like flowcharts that show the possible "paths" that an outbreak can take in the contact structure, starting with one infected agent. 

Because contact structures are a type of graph, we can use **graph theory** to better understand how they work, and what patterns may arise in this type of model. We'll combine graph theory with **probability theory** to talk about weighted graphs, because there is often some sort of random element involved when modeling disease spread.

### Graph theory.

The important part of a graph is who is connected to who - not where the **nodes** are in space, or what the **edges** that connect them look like. We really only draw out the graph to make it easier for us to think about.

There's different types of edges we can use in a graph, including directed edges and weighted edges. (We'll go into these in more detail if necessary, but there's no need to right now.)

The **degree** of a node is how many edges connect to it. (Try drawing an example graphs where each node is a student and each edge is a friendship. The node with the hightest degree represents the most popular student.)

The **degree distribution** is the count of how many nodes have a certain degree. (For example, how many students have one friend? Two? Three? etc.) Knowing this gives us a general idea of the shape of the graph as a whole.

**Clustering** is when a set of nodes in a graph is very interconnected. Going back to our students-and-friendships graph, a cluster would represent a friend group where most of the students are friends with each other. The clustering coefficient of a node tells us how clustered its "friend group" is. It's calculated by dividing the number of connections between its "friends" by the the number of connections they would have if every "friend" was connected to every other "friend". (This is best demonstrated by drawing a graph and working it out. )

A graph is **connected** if you can travel from any node to any other node by moving along the edges. If it's not connected, it can have separate components, which are like tiny connected graphs that don't connect to each other. (Back to our students-and-friendships graph. If one student finds a really funny Instagram reel and sends it to all their friends, and each of their friends sends it to all *their* friends, the class is connected if everyone eventually sees the reel.

Don't forget to tie it all back to epidemic modeling! Why would having a cluster in your graph matter? What does it mean if your graph is  connected? If you want to keep the disease from spreading within a specific graph, can you identify what you need to change about it?

### Probability theory.

The **probability** a specific event will occur when all outcomes are equally likely, written $P(event)$, is calculated by dividing the number of outcomes where the event occurs by the total number of possible outcomes. (For example, when rolling a 6-sided die, $P(3) = \frac{1}{6}$ and $P(even) = \frac{3}{6} = \frac{1}{2}$.)

Before we go any further, a misconception: just because something is random doesn't mean there's no pattern, or that everything happens with equal probability. (Demonstrate with an example: rolling two 6-sided dice and adding the numbers you get together. Make a table of all the possible sums you could get. There isn't an equal probability of getting each sum! Or better yet - have the students do this as an exercise and report what they find themselves.)

Two events A and B are **independent** if knowing whether or not A occurred doesn't have an impact on how likely B is to occur. This will be very important later. (For example, when rolling two seperate dice, the probabilities each will roll an even number is independent. However when drawing two cards from a deck without replacing them again, the suit of the first card you draw impacts the probability that the next card will have a certain suit.)

What about more complicated events, involving ands and ors? A general rule of thumb is to multiply the probability of two events if you want the probability both will happen, and add the probabilities if you want the probability either one will happen, and the events don't "overlap". *This only works if the events are independent.* 

The **expected value** is the average you get if you repeated a random experiment infinitely many times. It's calculated by adding up the "value" of each outcome multiplied by the probability of it occurring. (Have the students calculate the expected value of rolling a die, and then the expected value of rolling two dice and adding their values. The second one is trickier so direct them back to the table they made for this experiment.)

Bring it back to epidemic modeling. How would randomness apply to the state of agents? Does every agent necessarily infect every other agent it's connected to as soon as it becomes infected? Why or why not? 

### Weighted graphs and application to epidemic modeling.

Let's go back to graphs, but now we're adding a complication, which is that each edge is **weighted**. Ask the students if they can find any flaws in our earlier students-and-frienship model, what makes it a bit inaccurate? (There's no measure of degree. If two students are super best friends, that looks the same in the graph as two students who text each other maybe once a month.)

Giving each edge a weight shows relatively how strong each connection between nodes is. Have the students think about what this means for disease transmission. Why is having weighted edges in our graph useful?

The **weighted degree** of a node is the sum of the weights of each edge connected to it. This tells us much more about how closely related a node is to other nodes.

Using probabilities for weighted edges. If you have one infected node A connected to a bunch of other uninfected nodes B, C, and D with some edge weights, can you calculate the probability that the next node they affect is B? This sort of problem is called a **weighted random walk**.

The **most important equation** we'll use for agent-based models: the probability of transmission along an edge, in a certain time window is $P(transmission) = 1 - (1 - \tau)^\omega$. Here, $\tau$ represents the probability the disease is transmitted in one "contact period", let's say an hour of close contact. The weight of the edge, $\omega$, represents how many "contact periods" the two nodes share in the time window. (For example, if the time window is a day, $\omega = 4$ might mean that two friends spend 4 hours within transmission distance of each other every day.) This will take a while for students to understand and is the trickiest part of this segment. have them try to derive it before you tell them so they remember and understand what it means.

Now we can use **expected value** to calculate a central value of pretty much all epidemic models: the **basic reproduction number $R_0$**. To calculate the $R_0$ of a node, find the expected number of people the node infects in one time window, which is the sum of the probability of transmission for each edge connected to it.

If $R_0 < 1$, the chain of infection typically dies out. Each infected node infects less than one new node on average, which isn't enough to sustain the spread through the population. If $R_0 > 1$, each infected node infects more than one new node on average, which allows the outbreak to grow. 

### Building a working model in Python.

This is the most hands on part of the class. Let the students go to breakouts and work together to create a working ABM of disease spread. Beforehand, have breakout room leads talk through the program's run loop, which variables stay constant, and which change throughout the program. Consider giving them a structure to fill out if they get stuck, plus a pre-written helper function to generate a graph they can look at.

The constant variables: the nodes, the edges, the edge weights $\omega$ of each edge, and transmission probability $\tau$.

The variables that change: the number of infected and uninfected nodes.

Central run loop of the program.
1. Loop over the edges of each infectious node in each time window.
2. For each edge, calculate the probability of transmission to the new uninfected node. Use this to randomly either infect that node or leave it uninfected.
3. For simplicity, the newly infected nodes become immediately infectious at the beginning of the next time window.
4. Count the total number of infected nodes and report it.

The students will probably ask lots of questions like "why aren't some of the infected people dying" or "what about when they recover" or "what about immunity". This model is really simple on purpose; adding tons of features stacks up quickly and everyone would get stuck in debugging hell if they tried to add them all at once. Encourage them to add these features to their model and check out my examples in this repo for pointers.

### Sources.
- https://networksciencebook.com
- https://stats.libretexts.org/Bookshelves/Probability_Theory/Supplemental_Modules_(Probability)/Probability_and_Independence
- https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Combinatorics_and_Graph_Theory_%28Guichard%29/05%3A_Graph_Theory/5.01%3A_The_Basics_of_Graph_Theory
- https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Combinatorics_and_Graph_Theory_%28Guichard%29/05%3A_Graph_Theory/5.07%3A_Connectivity

## DAY 4/5 - COMPARTMENTAL MODELS

### Compartmental models.

### Exponential and geometric growth.

### Calculus concepts.

### Euler method.


## RECOMMENDED READING (for curious students and volunteers)

- https://math.libretexts.org/Bookshelves/Scientific_Computing_Simulations_and_Modeling/Introduction_to_the_Modeling_and_Analysis_of_Complex_Systems_(Sayama)/15%3A_Basics_of_Networks
- https://math.libretexts.org/Bookshelves/Scientific_Computing_Simulations_and_Modeling/Introduction_to_the_Modeling_and_Analysis_of_Complex_Systems_(Sayama)/16%3A_Dynamical_Networks_I__Modeling
- https://math.libretexts.org/Bookshelves/Scientific_Computing_Simulations_and_Modeling/Introduction_to_the_Modeling_and_Analysis_of_Complex_Systems_(Sayama)/19%3A_AgentBased_Models
