# Reinforcement Learning Fundamentals Practical Task

## I. Task Overview and Objectives

Implement a runnable Q-Learning agent using basic reinforcement learning algorithms, enabling it to learn autonomously and master feasible strategies in simple games.

You may build your agent based on one of the following simple games: Snake, space shooter, side-scrolling Mario-style games, etc.

You are allowed to find open-source projects on platforms such as GitHub and modify them directly.



## II. Prerequisite Knowledge

Before starting the task, you should have a basic understanding of the following concepts:

1. Basic reinforcement learning framework: Agent, Environment, State, Action, Reward, Policy.
2. Core formulas of the Q-Learning algorithm: Markov Process, Bellman Equation, and Q-table update rules. You do not need in-depth mastery, but you should study public materials to gain a basic understanding of these concepts.

------

### III. Guidance

1. When searching for relevant Q-Learning implementation projects on open-source platforms such as GitHub, use the following selection criteria:
   - Clear code structure with relatively complete comments
   - Few imported dependency libraries, easy to run locally
   - Focus on tabular Q-Learning implementations; avoid overly complex deep reinforcement learning projects.

## IV. Questions to Think About While Completing the Project

##### 1. Understand and briefly describe the following concepts in plain language.

Agent, Environment, State, Action, Reward, Policy.

##### 2. The core of reinforcement learning lies in two state update mechanisms. Through them, the agent can summarize successful experience and iterate continuously toward higher rewards. What do these two formulas have in common with "dynamic programming"?

The two mechanisms refer to the **Markov Process** and the **Bellman Equation**.

##### 3. What is the action space of the game you selected?

For the Snake game, the snake head can only perform four operations: up, down, left, and right — these constitute the action space.

##### 4. What information can the agent observe in the game you selected?

In the Snake game, you can obtain the following information from the environment: snake head coordinates, food coordinates, obstacle positions, etc. The agent can perceive its surroundings through these discrete pieces of information and learn accordingly. For the game you chose, what information should the agent obtain? Is this information continuous or discrete?

##### 5. Under what circumstances should you reward the agent, and under what circumstances should you penalize it?

For Snake, the most basic reward design can be as follows (for reference only):

- Eat food: +30
- Death (hit wall / hit own body): −100, game ends
- Move one step forward: +1

##### 6. Does the agent truly become smarter as training and iteration progress? Can it develop exploitative strategies to "cheat" for high scores?

A common issue in Snake training is that the trained agent makes the snake spin in place to farm points. Does your trained agent exhibit this behavior? Please experiment with different reward functions and explain what different strategies the agent learns under each design.



#### You may treat this Markdown file as an answer sheet and fill in your responses directly within it.

### 



# 强化学习基础实践任务：

## 一、任务概述与目标

利用简易的强化学习算法，完成一个可运行的 Q-Learning 智能体，使其在简单游戏中自主学习并掌握可行策略。

你可以从以下简易小游戏上搭建智能体：

贪吃蛇，飞船射击，马里奥前进等。

允许从 github 等网站，找到开源项目，直接进行修改。

------

## 二、前置知识准备

在开始任务前，你应该了解以下基础概念：

1. 强化学习基本框架：智能体（Agent）、环境（Environment）、状态（State）、动作（Action）、奖励（Reward）、策略（Policy）。

2. Q-Learning 算法核心公式：马尔科夫过程、贝尔曼方程、Q 表更新规则。

   你不需要深入了解，但你应该学习一些公开资料，对这些概念有基础的认识。

------

### 三、提示

1. 在 GitHub 等开源平台搜索相关的 Q-Learning 实现项目，筛选标准应该为：

   - 代码结构清晰，注释较完整
   - 导入的依赖库较少，易于本地运行
   - 以表格型 Q-Learning 为主，避免过于复杂的深度强化学习项目。

   

## 四、在完成项目的过程中，请你思考以下问题

##### 1. 你应该了解，并用通俗易懂的话语来简介描述以下概念。

智能体（Agent）、环境（Environment）、状态（State）、动作（Action）、奖励（Reward）、策略（Policy）。

##### 2. 强化学习的灵魂，就是两个状态更新的算法。凭借此，智能体可以归纳成功经验，朝着能获得更高奖励的方向，不断迭代。请问，这两个算式，和“动态规划”有什么相同之处？

“马尔科夫过程”和“贝尔曼方程”。

##### 3. 你寻找到的游戏，动作空间是什么？

对于贪吃蛇小游戏，他只能支持让蛇头进行“上、下、左、右”这四种操作，这构成了动作空间。

##### 4. 对于你寻找到的游戏，智能体能看到什么？

对于贪吃蛇游戏，你可以从环境获得如下信息：蛇头坐标、食物坐标、障碍物的位置等。智能体可以通过这些离散的信息，了解自己所处的环境，从而进行学习。对于你找到的的游戏，智能体应该获取一些什么信息呢？这些信息，是连续的还是离散的？



##### 5. 你应该在哪些情况下奖励智能体，在哪些情况下惩罚智能体？

对于贪吃蛇，最基础的奖励可以是，仅供参考：

吃到食物：+30

死亡（撞墙 / 撞身体）：−100，游戏结束

往前移动了一步：+1



##### 6. 智能体真的随着训练和迭代，就变聪明了吗？他是否会变得投机取巧，用作弊的手段骗得高分？

贪吃蛇训练，经常出现一个情况，训练的智能体让贪吃蛇在原地转圈，骗取分数？你训练的智能体会出现这种情况吗？请你多调整不同的奖励函数，讲讲不同的方案，智能体会学习到什么不同的策略。



#### 你可以把这份 Markdown 文件当做试卷，在其中填写你的回答。

### 