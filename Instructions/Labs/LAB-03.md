# Module 3: Build a basic Power Automate flow in Microsoft Copilot Studio

## Lab scenario

In this exercise, you'll build an agent in Microsoft Copilot Studio that tells users the current temperature for any region they ask about. You'll create an agent and a topic that asks the user for a region, build an agent flow that looks up the current weather with the MSN Weather connector, and then call that flow from the topic. Finally, you'll add a condition that suggests a cold drink when it's warm, and test the agent. This lab shows how agents in Copilot Studio can use flows to bring real-time data from external services into a conversation.

## Lab objectives

In this lab, you will complete the following tasks:

- Task 1: Create an agent and a topic
- Task 2: Create a flow
- Task 3: Call the flow from the topic and test it

### Task 1: Create an agent and a topic

In this task, you'll sign up for a free Copilot Studio trial, create an agent in the Copilot environment, add a topic, and ask the user which region they want the weather for. An **agent** is an assistant that answers users in a chat. A **topic** is one conversation that the agent can have, such as checking the weather.

1. Your lab account needs a Copilot Studio license to create the agent in this module. A free **trial** gives you one for a limited time. Open a new browser tab and navigate to the trial sign-up page by copying and pasting the following link:

   ```
   https://go.microsoft.com/fwlink/?LinkId=2107702
   ```

1. The page recognizes your lab account. Select **Sign In**.

   ![Screenshot of the Copilot Studio sign-up page with Sign In highlighted](../Media/L3T1S0.png)

   > **Note:** If the page asks for an email address, enter your lab email, and then select **Next**. If you're asked to sign in, use the following credentials. If a **Pick an account** page appears, select your lab account.
   >
   > - **Email/Username:** <inject key="AzureAdUserEmail" enableCopy="true"/>
   > - **Temporary Access Pass:** <inject key="AzureAdUserPassword" enableCopy="true"/>

1. On the **Create your account** page, enter the following details:

   - **Country or Region (1):** Keep the selected country, or select your own
   - **Job title (2):** Enter your job title
   - **Company name (3):** Enter the name of your company
   - **Business phone number (4):** Enter a work phone number that you're allowed to use

   > **Note:** Microsoft may contact you about the trial and send you tips and offers. You can leave the check box about sharing your information with partners cleared.

1. Read the terms and conditions, and then select **Get Started (5)**. Selecting it means that you agree to the terms.

   ![Screenshot of the Create your account page with the four fields and Get Started highlighted](../Media/L3T1S0-2.png)

1. The message **Thanks for signing up for Microsoft Copilot Studio** appears. Select **Get Started**.

   ![Screenshot of the confirmation page with Get Started highlighted](../Media/L3T1S0-3.png)

1. Copilot Studio opens in a new browser tab. If it doesn't open, copy and paste the following link into a new tab:

   ```
   https://copilotstudio.microsoft.com
   ```

   > **Note:** If a **What's new** message or the **Find your environments here** tip appears, close it or select **Got it**.

   > **Note:** The screenshots in this lab use the light theme. If Copilot Studio appears dark, select **...** next to your name in the lower-left corner and turn off **Dark mode**. Dialogs follow your browser's theme, so you can also set the browser appearance to **Light**.

1. In the lower-left corner, select the environment icon or name **(1)**.

1. Select **Copilot (2)**, the environment that you created in Module 1. If it isn't listed under **Current environment**, expand **All environments** to find it.

   ![Screenshot of the Switch environment menu with the environment button and the Copilot environment highlighted](../Media/L3T1S1.png)

1. On the Home page, select **Explore what else is possible with agents**.

   ![Screenshot of the Copilot Studio Home page with Explore what else is possible with agents highlighted](../Media/L3T1S2.png)

1. Under **Build with standard orchestration**, select **Agent (Standard)**.

   ![Screenshot of the Explore what else is possible with agents page with the Agent Standard option highlighted](../Media/L3T1S3.png)

   > **Note:** The **Agent** card on the Home page creates an agent that uses skills and tools instead of topics. This lab uses topics, so you create a standard agent.

   > **Note:** If **Agent (Standard)** is grayed out and the message **Can't check the license for this build option** appears, select **Try again**. If the message **This build option isn't included in your current license** appears, the trial isn't active yet. Make sure that you completed the trial sign-up at the start of this task, and then refresh the page. If the message still appears, contact lab support.

1. In the **Name your agent** dialog, enter **Check Weather (1)**.

1. Select **Create (2)**. It takes about a minute to set up the agent.

   ![Screenshot of the Name your agent dialog with the name and the Create button highlighted](../Media/L3T1S4.png)

   > **Note:** If the message **This feature isn't available until your agent has finished setting up** appears, wait until **Your agent has been provisioned** appears.

1. On the agent's page, select **Topics** at the top. If you don't see it, select **+7 (1)**, and then select **Topics (2)**. The number depends on the width of your window.

   ![Screenshot of the agent page with the more tabs menu and Topics highlighted](../Media/L3T1S5.png)

   > **Note:** If the **Test your agent** pane is open, you can close it to see more of the page.

1. Select **+ Add a topic (1)**, and then select **From blank (2)**.

   ![Screenshot of the Topics page with Add a topic and From blank highlighted](../Media/L3T1S6.png)

1. In the topic toolbar, select **Details**. If you don't see it, select **More**, and then select **Details**.

   ![Screenshot of the topic toolbar with Details highlighted](../Media/L3T1S7.png)

1. In the **Topic details** pane, enter **Check Weather** as the **Name (1)**, and then close the pane **(2)**.

   ![Screenshot of the Topic details pane with the Name and the Close button highlighted](../Media/L3T1S8.png)

1. The **Trigger** node shows **The agent chooses**, which means that the agent reads the topic's description to decide when to use the topic. In the **Describe what the topic does** box, enter the following text:

   ```
   This topic gives the current temperature for a region. It can answer questions such as: What is the weather, What is the temperature today, Will it rain today, Is it snowing, How hot is it
   ```

1. This description tells the agent what the topic is for and gives examples of the questions that a user might ask. When a user asks something similar, the agent starts this topic.

1. Confirm that your **Trigger** node matches the image.

   ![Screenshot of the Trigger node with the topic description highlighted](../Media/L3T1S9.png)

1. Below the **Trigger** node, select **Add node (+) (1)**.

1. Select **Ask a question (2)**. A **node** is one step in the conversation.

   ![Screenshot of the Add node menu with Ask a question highlighted](../Media/L3T1S11.png)

   > **Hint:** If the menu is cut off at the bottom of the window, scroll down while the menu is open.

1. In the **Question** node, enter the following text in the message box **(1)**:

   ```
   Of course, I can share the weather with you! Can you tell me the name of the region where you want to know the weather?
   ```

1. Under **Identify**, select **Multiple choice options**. If the list doesn't open the first time, select it again.

1. In the list, select **User's entire response (2)**. The agent then saves exactly what the user types.

   ![Screenshot of the Question node and the Choose information to identify list with User's entire response highlighted](../Media/L3T1S12.png)

1. Under **Save user response as**, select the variable name **Var1 (1)**. A **variable** stores a value so that you can use it later in the conversation.

1. In the **Variable properties** pane, change **Variable name** to **Region (2)**, and then close the pane.

   ![Screenshot of the Variable properties pane with the variable name Region highlighted](../Media/L3T1S13.png)

1. Select **Save (1)** in the upper-right corner. The message **Topic Saved! (2)** appears.

   ![Screenshot of the topic with the Save button and the Topic Saved message highlighted](../Media/L3T1S14.png)

### Task 2: Create a flow

In this task, you'll create an agent flow that takes a region from the agent, gets the current weather from MSN Weather, and returns the temperature. An **agent flow** is a set of automated steps that an agent can run.

1. Below the **Question** node, select **Add node (+)**, and then point to **Add a tool (1)**.

1. On the **Basic tools** tab, select **New Agent flow (2)**.

   ![Screenshot of the Add a tool pane with Add a tool and New Agent flow highlighted](../Media/L3T2S1.png)

   > **Hint:** If the menu is cut off at the bottom of the window, scroll down while the menu is open.

1. The designer shows a **When an agent calls the flow** trigger and a **Respond to the agent** action. Select **When an agent calls the flow**.

   ![Screenshot of the flow designer with the When an agent calls the flow trigger highlighted](../Media/L3T2S2.png)

1. Select **Add an input**, and then select **Text**. An **input** is a value that the agent sends to the flow.

   ![Screenshot of the Choose the type of user input options with Text highlighted](../Media/L3T2S3.png)

1. Replace the input name **Text** with **Region (1)**, and leave the second box as it is.

1. Select the **+** icon **(2)** between the two nodes. The **Add an action** list opens.

   ![Screenshot of the trigger with the Region input and the plus icon highlighted](../Media/L3T2S4.png)

1. Search for **weather (1)**.

1. Under **MSN Weather**, select **Get current weather (2)**.

   ![Screenshot of the Add an action list with the search box and Get current weather highlighted](../Media/L3T2S5.png)

1. In the **Get current weather** action, select **Create new** to create a connection for MSN Weather.

   ![Screenshot of the Get current weather action with Create new highlighted](../Media/L3T2S6.png)

1. Select the **Location** box, and then select the lightning icon **(1)**. It opens the list of values from earlier steps.

1. Under **When an agent calls the flow**, select **Region (2)**.

   ![Screenshot of the dynamic content list with the lightning icon and the Region input highlighted](../Media/L3T2S7.png)

   > **Hint:** You can also type **/** in the **Location** box to insert a value from an earlier step.

1. Leave **Units** set to **Imperial**, which returns the temperature in Fahrenheit. The action should resemble the following image.

   ![Screenshot of the Get current weather action with Location set to Region and Units set to Imperial](../Media/L3T2S8.png)

1. Select the **Respond to the agent** action.

1. Select **Add an output**, and then select **Number**. An **output** is a value that the flow sends back to the agent.

   ![Screenshot of the Choose the type of output options with Number highlighted](../Media/L3T2S9.png)

1. Enter **Temperature (1)** as the output name.

1. Select the **Enter a value to respond with** box, and then select the lightning icon **(2)**.

1. Search for **Temperature**. Under **Get current weather**, select **Temperature (3)**.

   ![Screenshot of the dynamic content list with the output name, the lightning icon and Temperature highlighted](../Media/L3T2S10.png)

1. The output should resemble the following image.

   ![Screenshot of the Respond to the agent action with the Temperature output highlighted](../Media/L3T2S10-2.png)

1. Select **Save draft (1)**. The message **We saved your draft flow (2)** appears.

1. The flow is named **Untitled**. To rename it, select the **Overview** tab **(3)**.

   ![Screenshot of the designer with Save draft, the saved message and the Overview tab highlighted](../Media/L3T2S11.png)

1. In the **Details** section, select **Edit**.

   ![Screenshot of the flow Overview tab with Edit highlighted](../Media/L3T2S11-2.png)

   > **Note:** A message might say that there are potential problems with this flow. These are warnings that the flow isn't published yet and that the environment has few Copilot Credits. You can continue, because test runs don't use credits.

1. In **Flow name**, enter **Get Temperature (1)**, and then select **Save (2)**.

   ![Screenshot of the Details pane with the flow name and Save highlighted](../Media/L3T2S11-3.png)

1. Select the **Designer** tab, and then select **Publish (1)**. Publishing makes the flow available to your agent.

1. When the message **Your agent flow published successfully!** appears, select **Go back to agent (2)**.

   ![Screenshot of the published message with Publish and Go back to agent highlighted](../Media/L3T2S12.png)

### Task 3: Call the flow from the topic and test it

In this task, you'll add the flow to the Check Weather topic, add a condition that changes the reply when it's warm, and test the agent.

1. The agent opens on the **Tools** tab. If the **Test your agent** pane is open, close it.

1. Select **Topics (1)**, and then select **Check Weather (2)**.

   ![Screenshot of the Topics page with the Topics tab and the Check Weather topic highlighted](../Media/L3T3S1-2.png)

   > **Note:** The flow isn't added to the topic automatically, so you add it in the next step.

1. Below the **Question** node, select **Add node (+)**, and then point to **Add a tool (1)**.

1. On the **Basic tools** tab, select **Get Temperature (2)**. If it isn't listed, refresh the page and try again.

   ![Screenshot of the Add a tool pane with Add a tool and the Get Temperature flow highlighted](../Media/L3T3S1.png)

1. In the **Action** node, under **Power Automate inputs**, select the **Select variable** (...) icon **(1)** next to **Enter or select a value**. Notice that the flow's output is already saved in a **Temperature (2)** variable.

   ![Screenshot of the Action node with the Select variable icon and the Temperature output highlighted](../Media/L3T3S2.png)

1. In the **Select a variable** pane, on the **Custom** tab, select **Region**.

   ![Screenshot of the Select a variable pane with the Region variable highlighted](../Media/L3T3S3.png)

1. Select **Save**. The **Action** node now passes **Region (1)** to the flow and saves the result in **Temperature (2)**.

   ![Screenshot of the Action node with the Region input and the Temperature output highlighted](../Media/L3T3S4.png)

1. Below the **Action** node, select **Add node (+)**, and then select **Add a condition**. A condition lets the agent reply differently depending on a value.

1. In the **Condition** branch, set the following values:

   - **Select a variable:** Select **Temperature**
   - **Condition:** Select **is greater than**
   - **Value:** Enter **75**

   ![Screenshot of the Condition branch with Temperature is greater than 75 highlighted](../Media/L3T3S5.png)

1. Below the **Condition** branch, select **Add node (+)**, and then select **Send a message**.

1. Enter the following message. To insert a variable, select the **Insert variable** ({x}) icon, and then select the variable name.

   - **For** {Region} **the temperature is** {Temperature} **and that is getting warm! Consider cooling off with one of our cold brew coffees.**

     ![Screenshot of the Message node with the warm weather message highlighted](../Media/L3T3S6.png)

   > **Note:** The braces show where to insert a variable. Type a space before and after each variable, otherwise the words run together in the reply.

1. Below **All other conditions**, select **Add node (+)**, select **Send a message**, and enter the following message in the same way:

   - **The temperature for** {Region} **is** {Temperature}**.**

     ![Screenshot of the All other conditions Message node with the message highlighted](../Media/L3T3S7.png)

1. The two branches should resemble the following image.

   ![Screenshot of the Condition branch and All other conditions branch with their messages highlighted](../Media/L3T3S8.png)

1. Below the branches, select **Add node (+)**, and then point to **Topic management (1)**.

1. Select **End conversation (2)**.

   ![Screenshot of the Topic management menu with End conversation highlighted](../Media/L3T3S9.png)

1. Select **Save**. The topic ends with an **End conversation** node.

   ![Screenshot of the topic with the End conversation node highlighted](../Media/L3T3S10.png)

1. Select **Test (1)** in the upper-right corner. In the **Test your agent** pane, enter the following question:

   ```
   What is the weather
   ```

1. This question matches the description of your topic, so the agent starts the **Check Weather** topic.

1. Select **Send**, and wait for the agent to ask for the region.

1. Enter **Seattle**, and then select **Send**.

   ![Screenshot of the Test your agent pane with the Test button and the temperature reply highlighted](../Media/L3T3S11.png)

   **Expected Outcome:** The agent replies with the current temperature **(2)**, for example **The temperature for Seattle is 45.** The number depends on the weather at that time. If it's above 75, the agent also suggests a cold brew coffee.

   > **Note:** If the agent replies **Let's get you connected first**, select **Open connection manager**, select **Connect** next to **MSN Weather**, select **Submit**, and then return to the test pane and select **Retry**.

1. To see the warm weather reply, select **New test session (1)**, and enter the following question:

   ```
   How hot is it
   ```

1. This question also matches the topic's description, so the agent asks for the region again.

1. Select **Send**, and wait for the agent to ask for the region.

1. Enter the name of a place where it's warm now, such as **Singapore**, and then select **Send**.

   ![Screenshot of the Test your agent pane with New test session and the warm weather reply highlighted](../Media/L3T3S12.png)

   **Expected Outcome:** If the temperature is above 75, the agent gives the temperature and suggests cooling off with a cold brew coffee **(2)**.

You have created an agent and a topic in Microsoft Copilot Studio that uses an agent flow to provide real-time data from an external service to the user.

## Summary

In this lab, you have accomplished the following:

- Signed up for a Copilot Studio trial.
- Created a standard agent in Microsoft Copilot Studio and a topic that asks the user for a region.
- Built an agent flow that gets the current temperature from MSN Weather.
- Called the flow from the topic, added a condition to tailor the reply, and tested the agent.

### Congratulations! You have successfully completed this lab. Click **Next** to continue to the next lab.
