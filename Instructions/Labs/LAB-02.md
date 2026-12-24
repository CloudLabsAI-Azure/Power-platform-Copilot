# Module 2: Create an approval flow in Power Automate

## Lab Scenario

In this exercise, you'll automate the approval of real estate showing requests. When an agent adds a showing to the **RealEstateShowings** table that you built in Module 1, a flow sends an approval request, records the decision in the **Is Confirmed** column, and emails the client the result. You'll build the flow step by step in the Power Automate designer, add email notifications, and then test the flow end to end by adding a showing in the Real Estate Showings app and approving the request in Outlook.

## Lab objectives

In this lab, you will complete the following tasks:

- Task 1: Create an approval flow
- Task 2: Add email notifications and test the flow

### Task 1: Create an approval flow

In this task, you'll start with a blank flow, and then add a trigger, an approval, a condition, and the actions that update the row. A **flow** is a set of automated steps. A **trigger** is the event that starts the flow, and an **action** is a step that the flow performs.

1. Open a new browser tab and navigate to Power Automate by copying and pasting the following link:

   ```
   https://make.powerautomate.com
   ```

   > **Note:** If you're asked to sign in, use the following credentials. If a **Pick an account** page appears, select your lab account.
   >
   > - **Email/Username:** <inject key="AzureAdUserEmail" enableCopy="true"/>
   > - **Temporary Access Pass:** <inject key="AzureAdUserPassword" enableCopy="true"/>

1. Power Automate opens in the default environment. In the upper-right corner, select **Environments (1)**.

1. Under **Build flows**, select **Copilot (2)**, the environment that you created in Module 1.

   ![Screenshot of the Select environment pane with the Environments button and the Copilot environment highlighted](../Media/L2T1S1.png)

1. On the Home page, select **Create from blank**.

   ![Screenshot of the Power Automate Home page with the Create from blank card highlighted](../Media/L2T1S2.png)

   > **Note:** If tips such as **Expand or collapse all actions** or **Drafts and Versioning now available** appear, select **Got it** or **Maybe later** to close them.

1. The designer opens with an empty flow. Select **Add a trigger**.

   ![Screenshot of the empty flow designer with Add a trigger highlighted](../Media/L2T1S3.png)

1. In the **Add a trigger** pane, search for **When a row is added, modified or deleted (1)**.

1. Under **Microsoft Dataverse**, select **When a row is added, modified or deleted (2)**. This trigger starts the flow when a row in a Dataverse table changes.

   ![Screenshot of the Add a trigger pane with the search box and the Dataverse trigger highlighted](../Media/L2T1S3-2.png)

1. In the **Create connection** pane, enter **Microsoft Dataverse** as the **Connection name (1)**. A **connection** lets the flow use another service with your account.

1. Select **Sign in (2)**. If a **Pick an account** window opens, select your lab account.

   ![Screenshot of the Create connection pane for Microsoft Dataverse with the Connection name and Sign in highlighted](../Media/L2T1S4.png)

   > **Note:** If a message says that the browser blocked the popup window, allow pop-ups for this site, and then select **Sign in** again. Connecting can take up to a minute.

1. Set the following trigger parameters:

   - **Change type:** Select **Added**
   - **Table name:** Enter **RealEstate**, and then select **RealEstateShowings** from the list
   - **Scope:** Select **Organization**, so that the flow runs for rows added by anyone

     ![Screenshot of the trigger parameters with Change type, Table name and Scope highlighted](../Media/L2T1S7.png)

1. Select the **<<** icon in the upper-right corner of the pane to collapse it.

1. On the canvas, select the **+** icon below the trigger. The **Add an action** pane opens.

1. Search for **Start and wait for an approval (1)**.

1. Under **Standard approvals**, select **Start and wait for an approval (2)**. This action sends the request and pauses the flow until someone responds.

   ![Screenshot of the Add an action pane with the search box and Start and wait for an approval highlighted](../Media/L2T1S5.png)

1. In the **Create connection** pane, select **Create new**.

   ![Screenshot of the Create connection pane for Standard approvals with Create new highlighted](../Media/L2T1S5-2.png)

1. Open the **Approval type** list **(1)**.

1. Select **Approve/Reject - First to respond (2)**. More parameters appear.

   ![Screenshot of the Approval type list with Approve/Reject - First to respond highlighted](../Media/L2T1S8.png)

1. In **Title (1)**, enter **New Request for Real Estate Showing**.

1. In **Assigned to (2)**, enter **odl_user**.

1. Select your lab account **(3)** from the list.

   ![Screenshot of the Title and Assigned to parameters with the lab account suggestion highlighted](../Media/L2T1S9.png)

1. In **Details**, enter the following text. Press **Shift+Enter** to start each new line.

   ```text
   A new request for a real estate showing has been created. Please review the details below and approve or reject the request:
   Property:
   Client:
   Client Email:
   ```

1. Place the cursor after **Property:**, and then select the lightning icon **(1)**. It opens the list of **dynamic content**, which is data from earlier steps in the flow.

1. In the search box, enter **Property (2)**.

1. Select **Property Address (3)**.

   ![Screenshot of the dynamic content list with the lightning icon, the search box and Property Address highlighted](../Media/L2T1S10.png)

1. In the same way, add **Client Full Name** after **Client:** and **Client Email** after **Client Email:**. The **Details** parameter should resemble the following image.

   ![Screenshot of the Details parameter with the Property Address, Client Full Name and Client Email tokens highlighted](../Media/L2T1S11.png)

   > **Hint:** You can also type **/** in a parameter to insert dynamic content.

1. Collapse the pane, and then select the **+** icon below **Start and wait for an approval**.

1. Search for **Condition (1)**.

1. Under **Control**, select **Condition (2)**. A condition checks a value and then runs either the **True** branch or the **False** branch.

   ![Screenshot of the Add an action pane with the search box and Condition highlighted](../Media/L2T1S12-2.png)

1. Select the first **Choose a value** box, and then select the lightning icon **(1)**.

1. In the search box, enter **Outcome (2)**.

1. Under **Start and wait for an approval**, select **Outcome (3)**.

   ![Screenshot of the dynamic content list with the lightning icon, the search box and Outcome highlighted](../Media/L2T1S12-3.png)

1. Keep **is equal to** as the operator. In the second **Choose a value** box, enter **Approve**. Confirm that the first row matches the image.

   ![Screenshot of the Condition parameters with the Outcome is equal to Approve row highlighted](../Media/L2T1S12.png)

   > **Note:** The designer adds an empty second row. You can leave it, because empty rows are ignored when you save.

1. Collapse the pane. On the canvas, under **True**, select the **+** icon **(1)**. You'll use the **+** icon under **False (2)** later in this task.

   ![Screenshot of the canvas with the plus icons in the True and False branches highlighted](../Media/L2T1S13.png)

1. Search for **Upsert a row (1)**.

1. Under **Microsoft Dataverse**, select **Upsert a row (2)**. **Upsert** means that the action updates the row if it exists and adds it if it doesn't.

   ![Screenshot of the Add an action pane with the search box and Upsert a row highlighted](../Media/L2T1S13-2.png)

1. In **Table name (1)**, enter **RealEstate**, and then select **RealEstateShowings** from the list.

1. Select the **Row ID (2)** box, and then select the lightning icon.

1. In the search box, enter **RealEstateShowing**, and then select **RealEstateShowing (3)**, the unique identifier of the row.

   ![Screenshot of the Upsert a row parameters with Table name, Row ID and the RealEstateShowing identifier highlighted](../Media/L2T1S14.png)

   > **Note:** Leave **Agent Email**, **Property Address**, and **Showing Date** empty. The flow changes only the columns that you fill in, so the existing values stay the same.

1. Open the **Advanced parameters (1)** list.

1. Select **Is Confirmed (2)**, and then press **Esc** to close the list.

   ![Screenshot of the Advanced parameters list with Is Confirmed selected](../Media/L2T1S15.png)

1. In **Is Confirmed**, select **Yes**.

   ![Screenshot of the Upsert a row parameters with Is Confirmed set to Yes](../Media/L2T1S16.png)

1. Collapse the pane. On the canvas, under **False**, select the **+** icon, and add another **Upsert a row** action. The designer names it **Upsert a row 1 (1)**.

1. Set **Table name** and **Row ID** in the same way as in the first **Upsert a row** action.

1. Add the **Is Confirmed** parameter, and then select **No (2)**.

   ![Screenshot of the Upsert a row 1 action with Is Confirmed set to No](../Media/L2T1S17.png)

1. Collapse the pane. Your flow should resemble the following image.

   ![Screenshot of the completed flow with the trigger, approval, condition and an Upsert a row action in each branch](../Media/L2T1S6.png)

### Task 2: Add email notifications and test the flow

In this task, you'll add an email to each branch of the condition, save and test the flow, and then submit and approve a showing request.

1. On the canvas, under the **True** branch, select the **+** icon below **Upsert a row**.

1. In the **Add an action** pane, search for **Send an email (V2) (1)**.

1. Under **Office 365 Outlook**, select **Send an email (V2) (2)**.

   ![Screenshot of the Add an action pane with the search box and Send an email (V2) highlighted](../Media/L2T2S1.png)

1. In the **Create connection** pane, enter **Office 365 Outlook** as the **Connection name (1)**.

1. Select **Sign in (2)**. If a **Pick an account** window opens, select your lab account.

   ![Screenshot of the Create connection pane with the Connection name and Sign in highlighted](../Media/L2T2S2.png)

1. The **To** box searches people in your organization. To use a column value instead, select the **Settings** (gear) icon **(1)** above **To**.

1. Select **Use dynamic content (2)**.

   ![Screenshot of the To settings menu with Use dynamic content highlighted](../Media/L2T2S3.png)

1. Select the **To** box, and then select the lightning icon **(1)**.

1. Search for **Client Email**, and then under **When a row is added, modified or deleted**, select **Client Email (2)**.

   ![Screenshot of the dynamic content list with Client Email under the trigger highlighted](../Media/L2T2S4.png)

   > **Note:** The list also shows the columns returned by **Upsert a row**. Use the ones under the trigger in this lab.

1. In **Subject**, enter the following text:

   ```
   Your request for a real estate showing has been approved
   ```

1. In **Body (1)**, enter the following text. Press **Enter** to start each new line.

   ```
   Good day - Your request for a real estate showing has been approved. Please see below for details.
   Property:
   Client:
   Client Email:
   ```

1. Use the lightning icon to add the matching dynamic content from the trigger at the end of each line:

   - After **Property:**, add **Property Address**
   - After **Client:**, add **Client Full Name**
   - After **Client Email:**, add **Client Email**

1. On a new line, add **Response summary (2)** from the **Start and wait for an approval** action. It lists who responded, when, and what they decided.

   ![Screenshot of the Body editor with the tokens and Response summary highlighted](../Media/L2T2S5.png)

1. The completed action should resemble the following image.

   ![Screenshot of the completed Send an email (V2) action for the approved branch](../Media/L2T2S6.png)

1. Under the **False** branch, select the **+** icon below **Upsert a row 1**, and add another **Send an email (V2)** action.

1. In the **Change connection** pane, select the **Office 365 Outlook** connection that you created.

   ![Screenshot of the Change connection pane with the existing Office 365 Outlook connection highlighted](../Media/L2T2S7.png)

1. Configure **Send an email (V2) 1** in the same way as the first email, but use the following **Subject** and first line of the **Body**:

   - **Subject:** Your request for a real estate showing has been rejected
   - **Body:** Good day - Your request for a real estate showing has been rejected. Please see below for details.

     ![Screenshot of the completed Send an email (V2) 1 action for the rejected branch](../Media/L2T2S8.png)

1. In the upper-left corner, select **Untitled flow**, and rename the flow to **Request Approval for Real Estate Showing (1)**.

1. Select **Save (2)**. When the flow is saved, the message **Your flow is ready to go. We recommend you test it. (3)** appears. The first save can take up to a minute.

   ![Screenshot of the designer with the flow name, Save and the confirmation message highlighted](../Media/L2T2S10.png)

1. On the toolbar, select **Test**.

1. In the **Test Flow** pane, select **Manually (1)**.

1. Select **Test (2)**.

   ![Screenshot of the Test Flow pane with Manually and Test highlighted](../Media/L2T2S11.png)

1. The flow waits for the trigger and shows **To see it work now, perform the starting action.** Leave this tab open.

   ![Screenshot of the flow waiting for its trigger with the message highlighted](../Media/L2T2S12.png)

1. Open a new browser tab and navigate to Power Apps by copying and pasting the following link:

   ```
   https://make.powerapps.com
   ```

1. Make sure that the **Copilot** environment is selected, and then select **Apps**.

1. Next to **Real Estate Showings**, select **More commands (...) (1)**.

1. Select **Play (2)**. The app opens in a new tab. If a **Pick an account** page appears, select your lab account.

   ![Screenshot of the Apps page with More commands and Play highlighted](../Media/L2T2S13.png)

1. In the app, select the **+** icon next to **New**. Select the icon itself, because selecting the word **New** doesn't open the form.

1. Enter the following values **(1)**:

   - **Agent Email:** agent12@example.com
   - **Client Address:** 210 Pine Road, Portland, OR 97204
   - **Client Email:** <inject key="AzureAdUserEmail" enableCopy="true"/>
   - **Client Full Name:** Jordan Lee
   - **Price:** 610000
   - **Property Address:** 789 Chestnut Street, Portland, OR 97209
   - **Showing Date:** Select the calendar icon, select any future date, and then select **Ok**
   - **Showing Name:** Show L
   - **Status:** Scheduled

   Leave **Is Confirmed** empty, because the flow sets it.

1. Select the check mark **(2)** to save the record.

   ![Screenshot of the new record form with the completed fields and the check mark highlighted](../Media/L2T2S14.png)

   > **Note:** You use your own lab email as the **Client Email** so that the result email arrives in your inbox.

1. Switch to the Power Automate tab. The flow is running and waits at **Start and wait for an approval**.

   ![Screenshot of the running flow with the approval action highlighted](../Media/L2T2S15.png)

1. Open a new browser tab and navigate to Outlook by copying and pasting the following link. If a **Pick an account** page appears, select your lab account.

   ```
   https://outlook.office.com
   ```

   > **Note:** If a **Your privacy matters** message appears, select **Continue**.

1. Open the **New Request for Real Estate Showing** email from **Microsoft Power Automate (1)**, and review the details.

1. Select **Approve (2)**.

   ![Screenshot of the approval email with the email and the Approve button highlighted](../Media/L2T2S16.png)

1. Enter a comment **(1)**, for example **Approved. The agent will confirm the time with the client.**

1. Select **Submit (2)**.

   ![Screenshot of the approval email with the Comments box and Submit highlighted](../Media/L2T2S17.png)

1. The email updates to **Approved (1)**, and within a minute the flow sends the **Your request for a real estate showing has been approved** email **(2)**.

   ![Screenshot of the approved request and the new notification email highlighted](../Media/L2T2S18.png)

1. Open the new email. It contains the property, client, and client email from the record, and the approval response summary.

   ![Screenshot of the approved notification email with its body highlighted](../Media/L2T2S19.png)

1. Switch to the Power Automate tab. The message **Your flow ran successfully. (1)** appears, and the **True** branch **(2)** actions show green check marks. The **False** branch is skipped, because you approved the request.

   ![Screenshot of the completed flow run with the success message and the True branch highlighted](../Media/L2T2S20.png)

1. Select **Back**. If the **Your flow is ready to go** dialog appears, select **Got it**.

1. In **28-day run history**, confirm that the run shows **Succeeded**.

   ![Screenshot of the flow details page with the Succeeded run highlighted](../Media/L2T2S21.png)

1. Switch to the Real Estate Showings app tab and refresh the page.

1. In the list, select the showing with your lab email address, which is **Show L**. Two showings have the same client address, so use the email address to tell them apart.

1. Confirm that **Is Confirmed** is now **True**, which the flow set after the approval.

   ![Screenshot of the Show L record with Is Confirmed set to True highlighted](../Media/L2T2S22.png)

## Summary

In this lab, you have accomplished the following:

- Built an approval flow in Power Automate with a Dataverse trigger, an approval, a condition, and actions that update the row.
- Added email notifications for approved and rejected requests and tested the flow from the Real Estate Showings app.
- Approved a request in Outlook and confirmed that the flow updated the record and notified the client.

### Congratulations! You have successfully completed this lab. Click **Next** to continue to the next lab.
