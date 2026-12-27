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

### Resources.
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

Before we go any further, a misconception: just because something is random doesn't mean there's no pattern, or that absolutely anything can happen. (Demonstrate with an example: rolling two 6-sided dice and adding the numbers you get together. Make a table of all the possible sums you could get. There isn't an equal probability of getting each sum! Or better yet - have the students do this as an exercise and report what they find themselves.)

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

Central run loop of the program:
1. Loop over the edges of each infectious node in each time window.
2. For each edge, calculate the probability of transmission to the new uninfected node. Use this to randomly either infect that node or leave it uninfected.
3. For simplicity, the newly infected nodes become immediately infectious at the beginning of the next time window.
4. Count the total number of infected nodes and report it.

The students will probably ask lots of questions like "why aren't some of the infected people dying" or "what about when they recover" or "what about immunity". This model is really simple on purpose; adding tons of features stacks up quickly and everyone would get stuck in debugging hell if they tried to add them all at once. Encourage them to add these features to their model and check out my examples in this repo for pointers.

### Resources.
- https://networksciencebook.com
- https://stats.libretexts.org/Bookshelves/Probability_Theory/Supplemental_Modules_(Probability)/Probability_and_Independence
- https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Combinatorics_and_Graph_Theory_%28Guichard%29/05%3A_Graph_Theory/5.01%3A_The_Basics_of_Graph_Theory
- https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Combinatorics_and_Graph_Theory_%28Guichard%29/05%3A_Graph_Theory/5.07%3A_Connectivity

## DAY 4/5 - COMPARTMENTAL MODELS

### Compartmental models.

Compartmental models group a population into **compartments** based on common traits. Think of taking all the agents from an agent based model and sorting them into buckets based on their status. One of the simplest compartmental models used to model disease spread is the **SIR (Susceptible-Infectious-Recovered) model**. 

As time progresses in the model, the number of people in each compartment changes based on the attributes of the disease: the rate at which people move from the "susceptible" bucket to the "infectious" bucket is called the **transmission rate**, and the rate at which people move from the "infectious" bucket to the "recovered" bucket is the **recovery rate**. 

You can complicate things further by adding more compartments, and more ways in which people can shift between those compartments. For example, you could add a "vaccinated" compartment, or an "immune" compartment, or a "dead" compartment. You could also have people shift back to the "susceptible" compartment after being infectious at some rate, or have a rate at which immunity wanes and shifts people back to the "susceptible" compartment from the "immune" compartment.

Because the transmission and recovery rates are often different within different age groups of the population, you can also create an **age-structured compartmental model** which splits the population into 2 or more age categories, and then creates a mini SIR model for each of those. 

Another extension of this is **metapopulation models**, which represent different populations interacting with each other. Each population has its own mini SIR model, but the populations interact with each other at the **between-population contact rate**. This would be a helpful model to implement in a context where populations are more dense in some areas, so those areas might have a different transmission rate. (For example, say you were modeling the spread of disease in southern California: you might want to make a metapopulation model, because the transmission rate is likely higer in Los Angeles than Bakersfield, but there's still contact between the two cities.)
### Exponential and geometric growth.

A **geometric sequence** is a sequence where you multiply a **term** by some number, called the **common ratio**, to get to the next term. We say that geometric sequences show **geometric growth** or are growing geometrically. For example,
$$1, 2, 4, 8, 16, 32, ...$$
is a geometric sequence starting with $1$ where the common ratio is $2$. 

If you're given the first term of a sequence and its common ratio, can you think of an algorithm that generates as many of the subsequent terms of the sequence as you want? Have the students try an example first: if the first term is $3$ and the common ratio is $5$, can they write out some more numbers in the sequence? Can they devise a general formula for some term of the sequence, given the first term and common ratio? (Answer: $A_n = A_0 \times r^n$, where $A_0$ is the first term and $r$ is the common ratio.)

Geometric growth is **discrete**. This means that if you have a geometric sequence $A$, you can find $A_3$, and $A_{20}$, and $A_{10000001}$, but you can't find $A_{2.5}$ or any value of $n$ that isn't a whole number. If you were to graph the values of the sequence on a plot that puts $n$ against $A_n$, there'd be gaps between each of the terms. 

**Exponential growth** sort of fills in these gaps between the terms. Instead of thinking about $n$, the place in the discrete sequence of the value we're talking about, we'll use the variable $t$ to describe its place along a sliding scale of time. Now, we'll calculate a value as
$$A(t) = A_0 \times e^{kt}$$
where $A_0$ is te inital value and $k$ is the percentage by which the value increases every time $t$ increases by $1$.  The constant $e$ is approximately equal to $2.718$, and is used when describing the continuous growth of a value. We'll talk about why $e$ is special and why we use it a bit later.
### Calculus concepts.

A **rate of change** tells you how much one quantity changes, when another changes by one unit. For example, saying a car is moving at 50 miles per hour is describing the rate of change of the position of the car: its position is changing by 50 miles, when the time changes by one hour. Similarly, saying the car is accelerating at 10 miles per hour per second is describing the rate of change of its speed: its speed is increasing by 10 miles per hour, when the time changes by one second.

On a graph, the rate of change is represented by a **slope**. If you have a line of slope $2$, the $y$ value is changing by $2$ every time the $x$ value changes by $1$. The average rate of change between two points $(x_1, y_1)$ and  $(x_2, y_2)$ on any graph is calculated
$$\frac{y_2 - y_1}{x_2 - x_1}$$
If you draw a line between the points $(x_1, y_1)$ and  $(x_2, y_2)$, it has slope $\frac{y_2 - y_1}{x_2 - x_1}$, and is called the **secant line** between those points. Have the students practice drawing secant lines between points on funky-looking graphs and finding their slopes.

Think about scooting two points along the line closer and closer together. What happens to the secant line between those points? What does the slope of this line mean once the two points are so close together that they're almost the same point? 

We call this line that touches the graph at one point the  **tangent line**, and the slope of it is the **instantaneous rate of change** at that point. So, say your graph showed the position of a car with respect to time. What would the instantaneous rate of change at a point represent? When you learn calculus, you'll learn how to calculate the instantaneous rate of change by calculating the derivative of a function. 

You can estimate the approximate instantaneous rate of change at a point $(x, f(x))$ for a function $f$ by finding
$$\frac{f(x + h) - f(x)}{h}$$
for very small values of $h$. This is an approximation of $f'$, the derivative of the function $f$. You can also write $\frac{dy}{dx}$ and it means pretty much the same thing.

If the instantaneous rate of change is positive, the value is increasing; if it's negative, the value is decreasing; and if it's $0$ then the value isn't changing at all.

Ask the students: graph a function that grows exponentially on the xy coordinate plane. What's happening to the tangent line as $x$ increasing?
### Euler's method.

**Euler's method** is a way to approximate what a curve looks like, using the tangent lines to the curve at some points. If you know a point on the curve, and approximately how steep the curve is between that point and the next point, you can draw a straight line between the two to approximate the curve. This helps you graph a function if you only know the instantaneous rate of change of the function at some points.

Say you have the following **differential equation**:
$$\frac{dy}{dx} = y$$
This means that the rate of change of $y$ at some point $(x, y)$ is equal to $y$. You also know that the point $(0, 0)$ is on the curve. Now, you can try to construct the curve using this information. (Have the students do it themselves - plot the point $(0, 0)$ and use the equation to find more points on the curve, joined by lines.)

### Application to compartmental models.

Each arrow in our SIR model represents a rate of change of the number of people in each compartment. It generally takes the format "number of people people per time period" - so, for example, transmission rate might be "5 people per day", and that would mean that on average 5 new susceptible people are infected each day. 

The mechanics of a compartmental SIR model can be described by the following system of equations: 
$$S + I + R = N$$
$$\frac{dS}{dt} = -\beta \frac{SI}{N}$$
$$\frac{dI}{dt} = \beta \frac{SI}{N} - \gamma I$$
$$\frac{dR}{dt} = \gamma I$$
where $\beta$ is the transmission rate and $\gamma$ is the recovery rate for the disease. Using this information and the number of people in each compartment at some time $t$, we can either use multivariable calculus or Euler's method to project the number of people in each compartment in the near future.

Give the students a simple example and have them draw out charts for $S$, $I$, and $R$ by hand. What do they notice about the shape of each one? 
### Building a working model in Python.

Let the students go to breakout rooms together and work on a simple SIR compartmental model of disease spread. This is too difficult to write from scratch, so they'll need quite a few helper functions that let them visualize the counts in each compartment as a line graph. Have breakout room leads talk through the program's run loop, which variables stay constant, and which change throughout the program.

Constant variables: transmission rate $\beta$, recovery rate $\gamma$, total population

Changing variables: numbers of susceptible ($S$), infected ($I$), and recovered ($R$) individuals, and the time counter $t$. 

They'll fill out a function that implements the actual run loop of the program:
- Increase the time counter $t$.
- Change $S$, $I$, and $R$ according to $\beta$ and $\gamma$. 
- Redraw the graph using a helper function.

Once they've done this, have them edit their model to account for more factors. What if you add a compartment for dead individuals and set a lethality rate for the disease? How might increased prevention measures such as social distancing affect the graph, and what variables would it change? What trends do you notice as you tweak the values of constant variables?

### Resources.
- https://www.biointeractive.org/classroom-resources/modeling-disease-spread
- https://math.libretexts.org/Courses/Northwest_Florida_State_College/MGF_1130%3A_Mathematical_Thinking_(Godwin)/02%3A_Problem_Solving/2.06%3A_Exponential_(Geometric)_Growth
- https://math.libretexts.org/Courses/Mount_Royal_University/Calculus_for_Scientists_I/3%3A_Derivatives/3.0%3A_Tangent_lines_and_Rates_of_change
- https://math.libretexts.org/Bookshelves/Calculus/Active_Calculus_(Boelkins_et_al.)/07%3A_Differential_Equations/7.03%3A_Euler's_Method
- https://math.libretexts.org/Bookshelves/Applied_Mathematics/Mathematical_Biology_(Chasnov)/04%3A_Infectious_Disease_Modeling/4.03%3A_The_SIR_Epidemic_Disease_Model
## RECOMMENDED READING (for curious students and volunteers)

- https://math.libretexts.org/Bookshelves/Scientific_Computing_Simulations_and_Modeling/Introduction_to_the_Modeling_and_Analysis_of_Complex_Systems_(Sayama)/15%3A_Basics_of_Networks
- https://math.libretexts.org/Bookshelves/Scientific_Computing_Simulations_and_Modeling/Introduction_to_the_Modeling_and_Analysis_of_Complex_Systems_(Sayama)/16%3A_Dynamical_Networks_I__Modeling
- https://math.libretexts.org/Bookshelves/Scientific_Computing_Simulations_and_Modeling/Introduction_to_the_Modeling_and_Analysis_of_Complex_Systems_(Sayama)/19%3A_AgentBased_Models
- https://math.libretexts.org/Bookshelves/Scientific_Computing_Simulations_and_Modeling/Introduction_to_the_Modeling_and_Analysis_of_Complex_Systems_(Sayama)/04%3A_DiscreteTime_Models_I__Modeling
