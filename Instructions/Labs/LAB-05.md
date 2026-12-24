# Module 5: Share a cloud flow

## Lab scenario

In this exercise, you'll create a cloud flow inside a solution and then share it in the two ways Power Automate offers. The flow flags every new email that arrives in your Inbox, so that showing requests stand out. You'll test the flow, add a co-owner who gets full control of the flow, and send a copy that other people can use to create their own instance of the flow. This lab shows how to manage and share cloud flows to support teamwork.

## Lab objectives

In this lab, you will complete the following tasks:

- Task 1: Create and test a cloud flow
- Task 2: Add an owner to a cloud flow
- Task 3: Send a copy of a cloud flow

### Task 1: Create and test a cloud flow

In this task, you'll create a solution, add an automated cloud flow to it that flags new emails, and test the flow. A **solution** is a container that keeps related apps and flows together, so that you can manage and move them as one unit.

1. Open a new browser tab and navigate to Power Automate by copying and pasting the following link:

   ```
   https://make.powerautomate.com
   ```

   > **Note:** If you're asked to sign in, use the following credentials. If a **Pick an account** page appears, select your lab account.
   >
   > - **Email/Username:** <inject key="AzureAdUserEmail" enableCopy="true"/>
   > - **Temporary Access Pass:** <inject key="AzureAdUserPassword" enableCopy="true"/>

1. Make sure the **Copilot (1)** environment is selected in the upper-right corner. If it isn't, select **Environments** and then select **Copilot**.

1. In the left navigation, select **Solutions (2)**.

   ![Screenshot of the Power Automate Home page with the Copilot environment and Solutions highlighted](../Media/L5T1S2.png)

   > **Hint:** If the left navigation shows only icons, select the **Navigation menu** (three lines) icon at the top to show the labels.

1. On the **Solutions** page, select **+ New solution**.

   ![Screenshot of the Solutions page with New solution highlighted](../Media/L5T1S3.png)

1. In the **New solution** pane, enter **Real Estate Flows** as the **Display name (1)**. The **Name** fills in automatically.

1. In **Publisher**, open the list, and then select **Default Publisher for org... (2)**.

1. Select **Create (3)**.

   ![Screenshot of the New solution pane with the display name, publisher and Create highlighted](../Media/L5T1S4.png)

1. The **Real Estate Flows** solution opens. Select **+ New**, point to **Automation**, point to **Cloud flow**, and then select **Automated**.

   ![Screenshot of the New menu with New and Automated highlighted](../Media/L5T1S5.png)

1. In the **Build an automated cloud flow** dialog, enter **Flag new emails** as the **Flow name (1)**.

1. In **Choose your flow's trigger**, search for **new email**, and then select **When a new email arrives (V3) (2)** from **Office 365 Outlook**.

1. Select **Create (3)**.

   ![Screenshot of the Build an automated cloud flow dialog with the flow name, the trigger and Create highlighted](../Media/L5T1S6.png)

1. The flow designer opens with the trigger. Select **+ New step**.

   ![Screenshot of the flow designer with New step highlighted](../Media/L5T1S7.png)

   > **Note:** Flows that you create from a solution open in the classic designer, which this lab uses. If the new designer opens instead, turn off the **New designer** toggle in the upper-right corner. If a **Send feedback** pane opens, close it.

1. In the **Choose an operation** box, search for **Flag email (1)**.

1. Select **Flag email (V2) (2)** from **Office 365 Outlook**.

   ![Screenshot of the Choose an operation box with the search box and Flag email (V2) highlighted](../Media/L5T1S8.png)

   > **Note:** If the action list doesn't load, change the search text and try again.

1. Select the **Message Id** box **(1)**. The **Dynamic content** list opens. It shows values from the email that started the flow.

1. Search for **Message Id (2)**, and then select **Message Id (3)**. This value tells the flow which email to flag.

   ![Screenshot of the Flag email action with the Message Id box, the search box and the Message Id value highlighted](../Media/L5T1S9.png)

1. Leave **Flag Status** set to **Flagged**. The **Flag email (V2)** action should resemble the following image **(1)**.

1. Select **Save (2)**. When the flow is saved, **Test** becomes available on the toolbar. The message **Your flow is ready to go. We recommend you test it.** might appear briefly.

   ![Screenshot of the completed Flag email action with the Save button highlighted](../Media/L5T1S10.png)

1. Select the **back arrow** in the upper-left corner to return to the solution. **Flag new emails** is listed in the **Real Estate Flows** solution.

   ![Screenshot of the Real Estate Flows solution with the Flag new emails flow highlighted](../Media/L5T1S11.png)

1. To test the flow, open a new browser tab and navigate to Outlook by copying and pasting the following link:

   ```
   https://outlook.office.com
   ```

1. Select **New mail**. In **To**, enter **odl_user**, and then select your lab account from the list.

1. Enter **Showing request for 210 Pine Road** as the **Subject**, and then select **Send**.

   ![Screenshot of a new email with Send, the To box and the subject highlighted](../Media/L5T1S12.png)

   > **Note:** If a **Your privacy matters** message appears, select **Continue**.

1. Wait a few minutes, and then return to the Power Automate tab.

1. Select **My flows**, and then select **Flag new emails**.

1. In **28-day run history**, confirm that the run shows **Succeeded**. In Outlook, the email now has a red flag.

   ![Screenshot of the flow details page with the succeeded run highlighted](../Media/L5T1S13.png)

   > **Note:** The trigger checks the mailbox every few minutes, so the run can take up to five minutes to appear. Select the refresh icon next to **All runs** to update the list.

   > **Note:** If a run shows **Failed** with a message that the change key doesn't match, Outlook was still updating the email when the flow tried to flag it. Select the run, select **Resubmit**, and then select **OK**. The run then shows **Your flow ran successfully.**

### Task 2: Add an owner to a cloud flow

In this task, you'll add a co-owner to the flow. A co-owner has full control of the flow: they can edit it, see its run history, and add or remove other owners.

1. In the left navigation, select **My flows (1)**. Point to **Flag new emails**, and then select the **Share (2)** icon.

   ![Screenshot of the My flows page with My flows and the Share icon highlighted](../Media/L5T2S1.png)

1. On the **Co-owners** page, in **Add a system user or team as an owner**, enter **odl_user**, and then select your lab account from the list.

   ![Screenshot of the Co-owners page with the owner search and the suggested user highlighted](../Media/L5T2S2.png)

   > **Note:** In a real project you add a colleague or a team here. Your lab tenant has no other lab users, so you add your own account as the owner record.

1. The **Before you share** dialog lists the connections that co-owners can use through this flow. Review it, and then select **OK**.

   ![Screenshot of the Before you share dialog with the OK button highlighted](../Media/L5T2S3.png)

1. The user is added to the list of owners and becomes an owner of the flow.

   ![Screenshot of the Co-owners list with the new owner highlighted](../Media/L5T2S4.png)

### Task 3: Send a copy of a cloud flow

In this task, you'll send a copy of the flow. Recipients get their own copy that they can change and run on their own, separate from your flow.

1. In the left navigation, select **My flows**, and then select **Flag new emails** to open its details page.

1. On the toolbar, select **Send a copy**.

   ![Screenshot of the flow details page with Send a copy highlighted](../Media/L5T3S1.png)

   > **Note:** If the panel shows **Flow has been modified since last successful run.** and the fields are disabled, run the flow first, as in the last steps of Task 1.

1. In the **Send a copy** panel, keep the **Title**, and enter **Flags each new email in the Inbox so it stands out.** as the **Description (1)**.

1. In **Send to (2)**, enter **odl_user**, and then select your lab account from the list.

1. Select **Send (3)**.

   ![Screenshot of the Send a copy panel with the description, the recipient and Send highlighted](../Media/L5T3S2.png)

1. The message **Flow successfully sent as a copy. Recipients will now be able to create their own instances of this flow. (1)** appears. Close the panel **(2)**.

   ![Screenshot of the Send a copy panel with the success message and the Close button highlighted](../Media/L5T3S3.png)

1. Switch to the Outlook tab. An email from **Microsoft Power Automate** says that a flow template has been shared with you. After a few minutes, your flow also flags this email, because it's a new email in your Inbox.

   ![Screenshot of the Inbox with the flagged emails highlighted](../Media/L5T3S4.png)

   > **Note:** The recipient can select **Create My Flow** in this email to create their own copy of the flow. If this email isn't flagged after five minutes, check the run history, and use **Resubmit** as described in Task 1.

## Summary

In this lab, you have accomplished the following:

- Created a solution and an automated cloud flow that flags new emails, and tested it.
- Added an owner to the cloud flow, which gives full control of the flow.
- Sent a copy of the cloud flow, so that recipients can create their own instance of it.

### Congratulations! You have successfully completed the lab.
