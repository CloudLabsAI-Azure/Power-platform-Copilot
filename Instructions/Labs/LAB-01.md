# Module 1: Create a canvas app with Copilot in Power Apps

## Lab Scenario

In this exercise, you'll take on the role of a software developer tasked with creating a user-friendly canvas app using Copilot in Power Apps. Your objective is to build an app that helps a real estate team manage property showings. Start by describing your data to Copilot so that it generates a Dataverse table, then use natural language prompts to add columns, add a status choice column, and add sample rows. Finally, open the generated app, adjust what the gallery and form display, test the app by adding a new showing, and save it. This lab shows how Copilot in Power Apps can streamline app development and improve productivity.

## Lab objectives

In this lab, you will complete the following tasks:

- Task 1: Create a Power Platform environment
- Task 2: Create an app with Copilot
- Task 3: Edit and test the app

### Task 1: Create a Power Platform environment

In this task, you'll create a new Power Platform environment with a Dataverse data store to support app development. An **environment** is a separate space that holds your apps, flows, and data. **Dataverse** is the Microsoft database that stores the tables your apps use. You'll set the essential details and review the environment settings.

1. Open a new browser tab and navigate to the Power Platform admin center by copying and pasting the following link:

   ```
   https://aka.ms/ppac
   ```

1. On the **Sign in** page, enter the following email/username **(1)**, and then select **Next (2)**.

   - **Email/Username:** <inject key="AzureAdUserEmail" enableCopy="true"/>

     ![Screenshot of the Microsoft Sign in page with the username field and the Next button highlighted](../Media/L1T1S2.png)

1. On the **Enter Temporary Access Pass** page, enter the following Temporary Access Pass **(1)**, and then select **Sign in (2)**.

   - **Temporary Access Pass:** <inject key="AzureAdUserPassword" enableCopy="true"/>

     ![Screenshot of the Enter Temporary Access Pass page with the pass field and the Sign in button highlighted](../Media/L1T1S3.png)

   > **Note:** Your lab account signs in with a Temporary Access Pass instead of a password, so no multifactor authentication setup is needed. If you see a **Stay signed in?** prompt, select **No**.

1. If the **Explore Power Platform Inventory** tip appears, select the **X** to close it.

   ![Screenshot of the Explore Power Platform Inventory tip with the close button highlighted](../Media/L1T1S3-2.png)

   > **Note:** If the **New announcements since your last visit** message also appears, close it in the same way. These messages appear only the first time you open the admin center.

1. In the left navigation, select **Manage (1)**.

1. In the **Manage** menu, select **Environments (2)**.

1. On the toolbar, select **+ New (3)**.

   ![Screenshot of the Power Platform admin center with Manage, Environments, and New highlighted](../Media/L1T1S4.png)

1. In the **New environment** pane, enter the following details:

   - **Type:** Leave **Sandbox (1)** selected
   - **Macro Region Geography:** Select **North America (2)**
   - **Name:** Delete the suggested name, and then enter **Copilot (3)**

     ![Screenshot of the New environment pane with Type, Macro Region Geography, and Name highlighted](../Media/L1T1S5.png)

1. Scroll down in the pane, and then expand **Change default settings (1)**.

1. Set **Add a Dataverse data store?** to **Yes (2)**. Keep all other settings unchanged.

1. Select **Next (3)**.

   ![Screenshot of the Change default settings section with the Dataverse toggle set to Yes and Next highlighted](../Media/L1T1S6.png)

   > **Note:** The **Save** button changes to **Next** after you turn on the Dataverse data store.

1. In the **Add Dataverse** pane, keep **English (United States)** as the **Language** and **USD ($)** as the **Currency**.

1. Under **Security group**, select **+ Select**. A **security group** limits who can open the environment.

   ![Screenshot of the Add Dataverse pane with the Select option under Security group highlighted](../Media/L1T1S7.png)

1. In the **Edit security group** pane, under **Open access**, select **None (1)**. This lets everyone in your lab tenant use the environment.

1. Select **Done (2)**.

   ![Screenshot of the Edit security group pane with None and Done highlighted](../Media/L1T1S8.png)

1. Back in the **Add Dataverse** pane, confirm that the security group shows **None**, and then select **Save**.

   ![Screenshot of the Add Dataverse pane with the security group set to None and Save highlighted](../Media/L1T1S9.png)

   > **Note:** If you see the message **A self-service signup plan is required to successfully complete this request**, the Power Apps license for your lab account is still being applied. Wait a few minutes, and then select **Save** again. If the message persists, contact CloudLabs support.

1. In the list of environments, your **Copilot** environment shows the state **Preparing**.

   ![Screenshot of the Environments list with the Copilot environment in the Preparing state](../Media/L1T1S10.png)

   > **Note:** The environment takes a few minutes to provision. Select **Refresh** on the toolbar to update the list.

1. When the state of the **Copilot** environment changes to **Ready**, select the **More actions (...) (1)** icon next to the environment name.

1. In the menu, select **Settings (2)**.

   ![Screenshot of the Copilot environment more actions menu with Settings highlighted](../Media/L1T1S11-1.png)

1. The **Settings** page for the **Copilot** environment opens.

   ![Screenshot of the Settings page for the Copilot environment](../Media/L1T1S11-2.png)

   > **Note:** Browse through the sections under **Settings** that interest you, but don't make any changes.

### Task 2: Create an app with Copilot

In this task, you'll use Copilot in Power Apps to describe your data, generate a Dataverse table, refine the table with natural language prompts, and then create a canvas app from it. A **prompt** is an instruction that you write in everyday language. A **canvas app** is an app whose screens you design by placing items on a page.

1. Open a new browser tab and navigate to [https://make.powerapps.com](https://make.powerapps.com) to open Power Apps.

1. If the **Welcome to Power Apps** dialog appears, keep **United States (1)** as the country or region.

1. Select **Get started (2)**.

   ![Screenshot of the Welcome to Power Apps dialog with the country field and Get started highlighted](../Media/L1T2S2.png)

   > **Note:** This dialog appears only the first time you open Power Apps.

1. Power Apps opens in the default environment. In the upper-right corner, select **Environment (1)**.

1. In the **Select environment** pane, select **Copilot (2)**.

   ![Screenshot of the Select environment pane with the environment picker and the Copilot environment highlighted](../Media/L1T2S3.png)

1. From the left navigation menu, select **Apps (1)**.

1. On the toolbar, open the **+ New app (2)** drop-down.

1. Select **Start with data (3)**.

   ![Screenshot of the Apps page with Apps, New app, and Start with data highlighted](../Media/L1T2S4.png)

1. On the **Start with data** page, under **Describe the data for your app**, enter the following prompt **(1)**.

   ```
   build an app to manage real estate showings using one table named RealEstateShowing with these columns: Showing Name, Property Address, Showing Date, Agent Email, Price, and Is Confirmed (yes/no)
   ```

1. This prompt tells Copilot what the app is for and exactly which table and columns to create. Naming them keeps your table the same as the one that later steps and Module 2 use.

1. Select the **Send (2)** button, and then wait for Copilot to create the table. This can take about 30 seconds.

   ![Screenshot of the Describe the data for your app prompt box with the prompt and the Send button highlighted](../Media/L1T2S5.png)

   **Expected Outcome:** The **Create new tables** page opens. It shows one table named **RealEstateShowing**, and the **Copilot** pane says that the table was created with sample data.

1. Review the table. Confirm that its name is **RealEstateShowing** and that it has the columns **Showing Name**, **Property Address**, **Showing Date**, **Agent Email**, **Price**, and **Is Confirmed**.

   ![Screenshot of the RealEstateShowing table generated by Copilot](../Media/L1T2S8.png)

   > **Note:** Copilot can create different results each time, so the sample data and the wording of its replies might differ from the screenshots in this lab. If the table name or columns are different, select **Back**, select **Leave and discard table**, and then enter the prompt again.

   > **Note:** If Copilot creates several tables instead of one, select the **Table options** icon in the **Copilot** pane, select **One table**, and then select **Apply**. Then, check the table name and columns again.

1. In the text box at the bottom of the **Copilot** pane, enter the following prompt.

   ```
   add a column to the RealEstateShowing table to track client full name
   ```

1. This prompt adds one column to your table, so that each showing can store the client's full name.

1. Select the **Send** button, and then wait for Copilot to respond.

   ![Screenshot of the Copilot response and the new Client Full Name column highlighted](../Media/L1T2S9.png)

   **Expected Outcome:** Copilot confirms the change, and **Client Full Name** appears at the bottom of the column list on the table card.

   > **Note:** Always include the table name in your prompts. If you leave it out, Copilot might ask you to enter the prompt again with the table name.

1. In the text box at the bottom of the **Copilot** pane, enter the following prompt.

   ```
   add a column to the RealEstateShowing table to track client email
   ```

1. This prompt adds a column for the client's email address. The flow that you build in Module 2 uses it to email the client.

1. Select the **Send** button, and then wait for Copilot to respond.

   ![Screenshot of the Copilot response and the new Client Email column highlighted](../Media/L1T2S10.png)

   **Expected Outcome:** Copilot confirms the change, and **Client Email** appears in the column list.

1. In the text box at the bottom of the **Copilot** pane, enter the following prompt.

   ```
   add a Status choice column to the RealEstateShowing table with the options Scheduled, Completed, and Canceled
   ```

1. This prompt adds a **choice column**, which is a column where people pick a value from a fixed list instead of typing it. Here, the list shows the stage of each showing.

1. Select the **Send** button, and then wait for Copilot to respond.

   ![Screenshot of the Copilot response and the new Status column highlighted](../Media/L1T2S11.png)

   **Expected Outcome:** Copilot confirms the change, and **Status** appears in the column list.

   > **Note:** If Copilot adds a column named **Status 2**, your table already had a **Status** column. Select **Undo** in the Copilot reply, and then create the table again with the first prompt in this task.

1. In the text box at the bottom of the **Copilot** pane, enter the following prompt.

   ```
   add 5 more rows of data to the RealEstateShowing table
   ```

1. This prompt asks Copilot to make up five more example showings, so that your app has data to display.

1. Select the **Send** button, and then wait for Copilot to respond.

   ![Screenshot of the Copilot response confirming that five rows were added](../Media/L1T2S12.png)

   **Expected Outcome:** Copilot confirms that five rows were added. The table card doesn't change, because it lists columns and not rows.

1. In the text box at the bottom of the **Copilot** pane, enter the following prompt.

   ```
   add a column to the RealEstateShowing table to track client address
   ```

1. This prompt adds a column for the client's address, which you'll show in the app in Task 3.

1. Select the **Send** button, and then wait for Copilot to respond.

   ![Screenshot of the Copilot response and the new Client Address column highlighted](../Media/L1T2S13.png)

   **Expected Outcome:** Copilot confirms the change, and **Client Address** appears in the column list.

1. In the text box at the bottom of the **Copilot** pane, enter the following prompt.

   ```
   add a column to the RealEstateShowing table to track an ID for each showing
   ```

1. This prompt adds a column for a short code that identifies each showing.

1. Select the **Send** button, and then wait for Copilot to respond.

   ![Screenshot of the Copilot response and the new ID column highlighted](../Media/L1T2S14.png)

   **Expected Outcome:** Copilot confirms the change, and a new ID column appears at the end of the column list.

   > **Note:** Copilot chooses the name of the ID column, for example **Showing ID** or **Showing Reference ID**. Note the name, because you'll use this column in Task 3.

1. On the **RealEstateShowing** table card, select the **More options (...) (1)** icon.

1. In the menu, select **View data (2)**.

   ![Screenshot of the RealEstateShowing table menu with View data highlighted](../Media/L1T2S15.png)

1. Review the sample rows in the data grid at the bottom of the page. You can scroll to the right to see every column. From here, you can also rename, delete, update, and add columns.

   ![Screenshot of the RealEstateShowing data grid with sample rows](../Media/L1T2S16.png)

1. On the toolbar, select **Save and open app**.

   ![Screenshot of the toolbar with Save and open app highlighted](../Media/L1T2S17-1.png)

1. In the **Done working?** dialog, select **Save and open app**.

   ![Screenshot of the Done working dialog with Save and open app highlighted](../Media/L1T2S17-2.png)

   > **Note:** Power Apps creates the table in Dataverse and builds the app. This can take a minute.

1. The app opens in Power Apps Studio in **Editing** mode.

   ![Screenshot of the generated app open in Power Apps Studio in Editing mode](../Media/L1T2S18.png)

   > **Note:** If the **Welcome to Power Apps Studio** dialog appears, select **Skip**.

   > **Note:** If a **Copilot** pane covers the right side of the page, select the **X** in its upper-right corner to close it. You don't need it in Task 3.

### Task 3: Edit and test the app

In this task, you'll change what the gallery and form display, test the app by adding a new showing, and then save the app. The **gallery** is the list of showings on the left side of the app. The **form** on the right shows the details of the selected showing. A **formula** is a short instruction, similar to one in Excel, that tells an item what to show.

1. In the **Tree view** pane, expand **RealEstateShowings screen** > **ScreenContainer1** > **BodyContainer1** > **SidebarContainer1** > **RecordsGallery1 (1)**.

1. Select **Title1 (2)**. Make sure that **Text** is selected in the property list to the left of the formula bar.

1. In the formula bar, replace the formula with the following one **(3)**. It shows the client's address as the title of each record.

   ```
   ThisItem.'Client Address'
   ```

   ![Screenshot of Power Apps Studio with RecordsGallery1, Title1, and the Client Address formula highlighted](../Media/L1T3S1.png)

   > **Hint:** You can also select the title of the first record in the gallery on the canvas to select **Title1**.

1. In **RecordsGallery1**, select **Subtitle1 (1)**.

1. In the formula bar, replace the formula with the following one **(2)**. It shows the client's email address below the title.

   ```
   ThisItem.'Client Email'
   ```

   ![Screenshot of Power Apps Studio with Subtitle1 and the Client Email formula highlighted](../Media/L1T3S2.png)

1. In **RecordsGallery1**, select **Body1**.

1. In the formula bar, delete the existing formula, and then type **Text(ThisItem.Stat (1)**. A list of suggestions opens.

1. In the list, select the entry that looks like **'Status (crxxx_status)' (2)**. It's usually the first one.

   ![Screenshot of the formula bar with the start of the formula and the Status suggestion highlighted](../Media/L1T3S3-2.png)

1. Type **)** to close the formula. With **Body1 (1)** selected, the finished formula **(2)** should resemble the following image.

   ![Screenshot of Power Apps Studio with Body1 and the Text of Status formula highlighted](../Media/L1T3S3.png)

   > **Note:** Every Dataverse table already has a system column named **Status**, so the column you added appears in the list with its logical name, for example **'Status (cr746_status)'**. The prefix (**cr746** in this example) is different in your environment. Because Status is a choice column, the **Text** function converts the selected option into text that the label can show.

1. A record in the gallery now shows the client address, the client email, and the status.

   ![Screenshot of a gallery record showing the client address, client email, and status](../Media/L1T3S4.png)

1. In the **Tree view** pane, select **Form1 (1)**. You can find it under **RightContainer1** > **MainContainer1**, or type **Form1** in the **Search** box at the top of the tree.

1. If the **Properties** pane isn't open, select the **Properties** icon on the toolbar, next to **Editing**. The pane shows **Form1 (2)**.

   ![Screenshot of Power Apps Studio with Form1 selected on the canvas and in the Properties pane](../Media/L1T3S5.png)

1. In the **Properties** pane, select **Edit fields (1)**.

1. In the **Fields** pane, expand the ID column that Copilot created, for example **Showing ID** or **Showing Reference ID (2)**.

1. Open the **Control type (3)** drop-down.

1. Select **View text (4)**.

   ![Screenshot of the Fields pane with Edit fields, the ID field, Control type, and View text highlighted](../Media/L1T3S6.png)

   > **Note:** The ID field is now read-only in the form, which means that people can see it but not change it.

1. Select the **X** to close the **Fields** pane.

1. To test the app, select the **Play** icon in the upper-right part of the toolbar.

   ![Screenshot of the Power Apps Studio toolbar with the Play icon highlighted](../Media/L1T3S7.png)

1. In the app preview, above the list of showings, select the **+** icon next to **New**. Select the icon itself, because selecting the word **New** doesn't open the form.

   ![Screenshot of the app preview with the New button highlighted](../Media/L1T3S8.png)

1. Fill in the form with the following information. Though you could change the form to fill in some fields automatically, in this lab you'll enter them manually to observe how the app works.

   - **Agent Email:** agent11@example.com
   - **Client Address:** 210 Pine Road, Portland, OR 97204
   - **Client Email:** alex.morgan@example.com
   - **Client Full Name:** Alex Morgan
   - **Is Confirmed:** True
   - **Price:** 525000
   - **Property Address:** 1450 Lakeview Drive, Portland, OR 97205
   - **Showing Date:** Select the calendar icon, select any future date, and then select **Ok**. You can leave the time as it is
   - **Showing Name:** Show K
   - **Status:** Scheduled

     ![Screenshot of the new showing form with the sample values entered](../Media/L1T3S9.png)

   > **Note:** The ID field is read-only, so you don't enter a value for it. **Status** shows a number until you select an option from the list, which is expected.

   > **Note:** Don't press **Esc** while you fill in the form, because it closes the app preview. If that happens, select **Play** again. Your values are still there.

1. Select the **check mark** in the upper-right corner of the form to save the record.

   ![Screenshot of the new showing form with the check mark highlighted](../Media/L1T3S10.png)

1. The new showing appears in the list of showings and shows the client address, the client email, and the **Scheduled** status.

   ![Screenshot of the app preview with the new showing highlighted in the list](../Media/L1T3S11.png)

1. Select the **X** in the upper-right corner to close the app preview.

   ![Screenshot of the app preview with the close button highlighted](../Media/L1T3S12.png)

1. If the **Did you know?** dialog appears, select **Ok**.

   ![Screenshot of the Did you know dialog with Ok highlighted](../Media/L1T3S13.png)

1. On the toolbar, select the **Save** icon to save the app.

   ![Screenshot of the Power Apps Studio toolbar with the Save icon highlighted](../Media/L1T3S14.png)

1. In the **Save as** dialog, replace the suggested name with **Real Estate Showings (1)**.

1. Select **Save (2)**, and then wait until the message **All changes are saved** appears.

   ![Screenshot of the Save as dialog with the app name and Save highlighted](../Media/L1T3S15.png)

1. In the upper-left corner, select **Back (1)**.

1. In the **Leave the app?** dialog, select **Leave (2)**.

   ![Screenshot of Power Apps Studio with Back and the Leave button highlighted](../Media/L1T3S16.png)

1. If the **Start with data** page opens, select **Cancel**.

1. On the **Apps** page, confirm that **Real Estate Showings** appears under **My apps**.

   ![Screenshot of the Apps page with the Real Estate Showings app highlighted](../Media/L1T3S17.png)

   > **Note:** If the page shows **No apps yet**, refresh the page. The app can take a moment to appear.

## Summary

In this lab, you have accomplished the following:

- Created a Power Platform environment with a Dataverse data store to support app development.
- Used Copilot to generate a Dataverse table, refine its columns and data with natural language prompts, and build a canvas app.
- Changed what the app's gallery and form display, tested the app by adding a record, and saved the app.

### Congratulations! You have successfully completed this lab. Click **Next** to continue to the next lab.
