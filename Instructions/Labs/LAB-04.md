# Module 4: Explore a cloud flow built from a template (Read Only)

## Lab scenario

In this module, you'll follow a guided tour of a ready-made cloud flow in Microsoft Power Automate. The flow comes from a **template**, which is a flow that someone has already designed and that others can reuse. This one posts a message to Microsoft Teams when an email that contains a certain word arrives in Outlook. You'll see where to find templates, what each step of the flow does, and how you could change the flow later. This helps you recognize the same building blocks that you used in Module 2: a trigger, a condition, and an action.

> **Important:** This module is **Read Only**. Read the text and look at the screenshots. You don't need to sign in, select anything, or create a flow. The flow in this module posts to Microsoft Teams, and the lab account doesn't include a Teams license.

## Lab objectives

In this module, you will learn about the following:

- Task 1: How to find a template
- Task 2: What each step of the flow does
- Task 3: How a flow from a template is changed, saved, and tested

### Task 1: How to find a template (Read Only)

This task shows where templates are listed in Power Automate and what you see before you use one.

1. Power Automate lists its ready-made flows on the **Templates (1)** page. The search box **(2)** finds templates by name. In this example, the search text is **Post message to Microsoft Teams when an email arrives**.

1. Each result is shown as a card **(3)**. The icons show the services that the flow uses, here Office 365 Outlook and Microsoft Teams. The word **Automated** means that the flow starts by itself when something happens.

   ![Screenshot of the Templates page with Templates, the search box and the template card highlighted](../Media/L4T1S1.png)

1. Selecting a card opens the template's page. The description **(1)** explains what the flow does: it checks the text of each new email, and posts a message to Teams if the text matches a condition.

1. The **This flow will connect to** section **(2)** lists the connections that the flow needs. A **connection** lets the flow use a service with your account. A green check mark means that the connection is ready, and **Sign in** means that it still has to be created.

1. When all connections are ready, **Continue (3)** opens the flow in the designer.

   ![Screenshot of the template page with the description, the connections and Continue highlighted](../Media/L4T1S2.png)

### Task 2: What each step of the flow does (Read Only)

This task explains the flow in the designer, from top to bottom.

1. The flow has three parts:

   - **When a new email arrives (V3) (1):** The trigger, which is the event that starts the flow.
   - **Condition (2):** A check that decides which branch runs, **True** or **False**.
   - **Post message in a chat or channel (3):** The action that posts to Teams. It's in the **True** branch, so it runs only when the condition is met.

   The **False** branch shows **0 Actions**, so nothing happens when the condition isn't met.

   ![Screenshot of the flow in the designer with the trigger, the condition and the Teams action highlighted](../Media/L4T2S1.png)

1. The trigger settings decide which emails start the flow. In this template, **Folder** is **Inbox**, **Importance** is **Any**, and **Only with Attachments** is **No**, so every new email in the Inbox starts the flow.

   ![Screenshot of the trigger parameters with the attachment, importance and folder settings highlighted](../Media/L4T2S2.png)

1. The condition compares two values. Here, it checks whether the **Body** of the email **contains** the word **Test**. **Body** is **dynamic content**, which means that its value comes from the email that started the flow.

   ![Screenshot of the condition with the Body contains Test row highlighted](../Media/L4T2S3.png)

1. The Teams action has three groups of settings:

   - **Post as** and **Post in (1):** Who posts the message, and whether it goes to a channel or a chat. Here, the **Flow bot** posts in a **Channel**.
   - **Team** and **Channel (2):** Where the message is posted. The template contains the IDs of its author's team and channel, so anyone who uses it must select their own.
   - **Message (3):** The text of the message. **Body Preview** is dynamic content that adds the first part of the email.

   ![Screenshot of the Teams action parameters with the post settings, the team and channel, and the message highlighted](../Media/L4T2S4.png)

### Task 3: How a flow from a template is changed, saved, and tested (Read Only)

This task explains what you would do next if you used this template in your own organization.

1. To add a step, you select a **+** icon **(1)** where the step should go. The **Add an action** pane opens, and the search box **(2)** finds an action by name. For example, searching for **Send an email (V2)** would let the flow also send an email.

   ![Screenshot of the Add an action pane with the plus icon and the search box highlighted](../Media/L4T3S1.png)

1. To change when the message is posted, you would edit the condition. For example, replacing **Test** with **Showing request** would post only the emails that mention a showing request.

1. To keep the flow, you would select **Save** on the toolbar. The flow then appears on the **My flows** page, where you can open it and edit it later.

1. To check the flow, you would select **Test**, choose **Manually**, and send yourself an email that contains the word in the condition. A green check mark on each step shows that it worked. This is the same way that you tested your flow in Module 2.

## Summary

In this module, you have learned the following:

- How to find a template in Power Automate and check which connections it needs.
- What the trigger, the condition, and the Teams action in the flow do.
- How a flow from a template can be changed, saved, and tested.

### Congratulations! You have successfully completed this module. Click **Next** to continue to the next lab.
