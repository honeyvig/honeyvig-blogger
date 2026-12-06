# How To Create A Weekly Google Analytics Report That Posts To Slack

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2024-10-22T06:47:00.000-07:00
- **Last updated:** 2024-11-10T06:20:33.996-08:00
- **Labels:** analytics, User Research, Workflow
- **Original article:** [https://honeyvig.blogspot.com/2024/10/how-to-create-weekly-google-analytics.html](https://honeyvig.blogspot.com/2024/10/how-to-create-weekly-google-analytics.html)
- **Blogger post ID:** `3153153260646352404`

---

Google
 Analytics is often on a “need to know” basis, but why not flip the
script? Paul Scanlon shares how he wrote a GitHub Action that queries
Google Analytics to automatically generate and post a top ten page views
 report to Slack, making it incredibly easy to track page performance
and share insights with your team.

Google Analytics is
 great, but not everyone in your organization will be granted access. In
 many places I’ve worked, it was on a kind of “need to know” basis.

In this article, I’m gonna flip that on its head and show you how I wrote a [GitHub Action](https://docs.github.com/en/actions/learn-github-actions/understanding-github-actions) that queries Google Analytics, generates a top ten list of the most frequently viewed pages on [my site](https://www.paulie.dev/)
 from the last seven days and compares them to the previous seven days
to tell me which pages have increased in views, which pages have
decreased in views, which pages have stayed the same and which pages are
 new to the list.

The report is then nicely formatted with icon indicators and posted to a public Slack channel every Friday at 10 AM.

Not only would this surfaced data be useful for folks who might need it, but it also provides **an easy way to copy and paste** or **screenshot the report** and add it to a slide for the weekly company/department meeting.

Here’s what the finished report looks like in Slack, and below, you’ll find a link to the GitHub Repository.

## GitHub [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#github)

To use this repository, follow the steps outlined in the README.

- [https://github.com/PaulieScanlon/smashing-weekly-analytics](https://github.com/PaulieScanlon/smashing-weekly-analytics)

Meet **[Touch Design for Mobile Interfaces](https://www.smashingmagazine.com/printed-books/touch-design-for-mobile-interfaces/)**, Steven Hoober’s brand-new guide on **designing for mobile** with proven, universal, human-centric guidelines. **400 pages**, jam-packed with in-depth user research and **best practices**.

[Jump to table of contents ↬](https://www.smashingmagazine.com/printed-books/touch-design-for-mobile-interfaces/)

[https://www.smashingmagazine.com/printed-books/touch-design-for-mobile-interfaces/](https://www.smashingmagazine.com/printed-books/touch-design-for-mobile-interfaces/)
## Prerequisites [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#prerequisites)

To build this workflow, you’ll need **admin access** to your [Google Analytics](https://analytics.google.com/) and [Slack](https://slack.com/) Accounts and **administrator privileges** for GitHub Actions and Secrets for a GitHub repository.

## Customizing the Report and Action [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#customizing-the-report-and-action)

Naturally,
 all of the code can be changed to suit your requirements, and in the
following sections, I’ll explain the areas you’ll likely want to take a
look at.

### Customizing the GitHub Action [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#customizing-the-github-action)

The file name of the Action [weekly-analytics.report.yml](https://github.com/PaulieScanlon/smashing-weekly-analytics/blob/main/.github/workflows/weekly-analytics.report.yml) isn’t seen anywhere other than in the code/repo but naturally, change it to whatever you like, you won’t break anything.

The `name` and `jobs:` names detailed below are seen in the GitHub UI and Workflow logs.

The `cron` syntax determines when the Action will run. [Schedules](https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows#schedule) use [POSIX cron syntax](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/crontab.html#tag_20_25_07) and by changing the numbers you can determine when the Action runs.

You could also change the secrets variable names; just make sure you update them in your repository **Settings**.

```text
`# .github/workflows/weekly-analytics-report.yml

name: Weekly Analytics Report

on:
  schedule:
    - cron: '0 10 * * 5' # Runs every Friday at 10 AM UTC
  workflow_dispatch: # Allows manual triggering

jobs:
  analytics-report:
    runs-on: ubuntu-latest

    env:
      SLACK_WEBHOOK_URL: ${{ secrets.SLACK_WEBHOOK_URL }}
      GA4_PROPERTY_ID: ${{ secrets.GA4_PROPERTY_ID }}
      GOOGLE_APPLICATION_CREDENTIALS_BASE64: ${{ secrets.GOOGLE_APPLICATION_CREDENTIALS_BASE64 }}

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20.x'

      - name: Install dependencies
        run: npm install

      - name: Run the JavaScript script
        run: node src/services/weekly-analytics.js
`
```

### Customizing the Google Analytics Report [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#customizing-the-google-analytics-report)

The [Google Analytics API request](https://github.com/PaulieScanlon/smashing-weekly-analytics/blob/main/src/services/weekly-analytics.js#L75) I’m using is set to pull the `fullPageUrl` and `pageTitle` for the `totalUsers` in the last seven days, and a [second request](https://github.com/PaulieScanlon/smashing-weekly-analytics/blob/main/src/services/weekly-analytics.js#L100) for the previous seven days, and then aggregates the totals and limits the responses to 10.

You can use Google’s [GA4 Query Explorer](https://ga-dev-tools.google/ga4/query-explorer/) to construct your own query, then replace the `requests`.

```text
`// src/services/weekly-analytics.js#L75

const [thisWeek] = await analyticsDataClient.runReport({
  property: `properties/${process.env.GA4_PROPERTY_ID}`,
  dateRanges: [
    {
      startDate: '7daysAgo',
      endDate: 'today',
    },
  ],
  dimensions: [
    {
      name: 'fullPageUrl',
    },
    {
      name: 'pageTitle',
    },
  ],
  metrics: [
    {
      name: 'totalUsers',
    },
  ],
  limit: reportLimit,
  metricAggregations: ['MAXIMUM'],
});
`
```

## Creating the Comparisons [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#creating-the-comparisons)

There are two functions to determine which page views have increased, decreased, stayed the same, or are new.

The first is a simple reduce function that returns the URL and a count for each.

```text
`const lastWeekMap = lastWeekResults.reduce((items, item) => {
  const { url, count } = item;
  items[url] = count;
  return items;
}, {});
`
```

The second maps over the results from this week and compares them to last week.

```text
`// Generate the report for this week
const report = thisWeekResults.map((item, index) => {
  const { url, title, count } = item;
  const lastWeekCount = lastWeekMap[url];
  const status = determineStatus(count, lastWeekCount);

  return {
    position: (index + 1).toString().padStart(2, '0'), // Format the position with leading zero if it's less than 10
    url,
    title,
    count: { thisWeek: count, lastWeek: lastWeekCount || '0' }, // Ensure lastWeekCount is displayed as '0' if not found
    status,
  };
});
`
```

The final function is used to determine the status of each.

```text
`// Function to determine the status
const determineStatus = (count, lastWeekCount) => {
  const thisCount = Number(count);
  const previousCount = Number(lastWeekCount);

  if (lastWeekCount === undefined || lastWeekCount === '0') {
    return NEW;
  }

  if (thisCount > previousCount) {
    return HIGHER;
  }

  if (thisCount < previousCount) {
    return LOWER;
  }

  return SAME;
};
`
```

I’ve purposely left the code fairly verbose, so it’ll be easier for you to add `console.log` to each of the functions to see what they return.

-
          [![Wix](https://files.smashing.media/partners/wix/WixStudiologoBlack.svg)

SEO isn’t just for marketers.
 Go beyond design with an
 expert-led course.

            Take the course](https://bit.ly/Fullpromo_Oct_WixStudioSEO)

## Customizing the Slack Message [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#customizing-the-slack-message)

The [Slack message config](https://app.slack.com/block-kit-builder/T070FFUDNH3#%7B%22blocks%22:%5B%7B%22type%22:%22header%22,%22text%22:%7B%22type%22:%22plain_text%22,%22text%22:%22%F0%9F%93%8A%20Friday,%20August%2016,%202024%22,%22emoji%22:true%7D%7D,%7B%22type%22:%22divider%22%7D,%7B%22type%22:%22section%22,%22text%22:%7B%22type%22:%22mrkdwn%22,%22text%22:%22Top%2010%20Page%20Views%20for%20%3Chttps://www.paulie.dev%20%7C%20paulie.dev%3E%22%7D%7D,%7B%22type%22:%22context%22,%22elements%22:%5B%7B%22type%22:%22image%22,%22image_url%22:%22https://www.paulie.dev/images/down-triangle.png%22,%22alt_text%22:%22notifications%20warning%20icon%22%7D,%7B%22type%22:%22mrkdwn%22,%22text%22:%2201.%20%3Chttps://https://www.paulie.dev/%7CHome%3E%20-%20*%60x49%60*%20/%20x81%22%7D%5D%7D,%7B%22type%22:%22context%22,%22elements%22:%5B%7B%22type%22:%22image%22,%22image_url%22:%22https://www.paulie.dev/images/up-triangle.png%22,%22alt_text%22:%22notifications%20warning%20icon%22%7D,%7B%22type%22:%22mrkdwn%22,%22text%22:%2202.%20%3Chttps://www.paulie.dev/posts/2023/11/a-set-of-sign-in-with-google-buttons-made-with-tailwind/%7CSign%20In%20With%20Google%20Buttons%3E%20-%20*%60x48%60*%20/%20x43%22%7D%5D%7D,%7B%22type%22:%22context%22,%22elements%22:%5B%7B%22type%22:%22image%22,%22image_url%22:%22https://www.paulie.dev/images/new-plus-2.png%22,%22alt_text%22:%22notifications%20warning%20icon%22%7D,%7B%22type%22:%22mrkdwn%22,%22text%22:%2203.%20%3Chttps://www.paulie.dev/posts/2020/08/react-hooks-and-matter-js/%7CReact%20hooks%20and%20matter.js%3E%20-%20*%60x18%60*%20/%20x0%22%7D%5D%7D,%7B%22type%22:%22context%22,%22elements%22:%5B%7B%22type%22:%22image%22,%22image_url%22:%22https://www.paulie.dev/images/same-slash-1.png%22,%22alt_text%22:%22notifications%20warning%20icon%22%7D,%7B%22type%22:%22mrkdwn%22,%22text%22:%2204.%20%3Chttps://www.paulie.dev/articles/%7CArticles%3E%20-%20*%60x15%60*%20/%20x15%22%7D%5D%7D%5D%7D) I’m using creates a heading with an emoji, a divider, and a paragraph explaining what the message is.

Below that I’m using the context object to construct a [report by iterating over comparisons](https://github.com/PaulieScanlon/smashing-weekly-analytics/blob/main/src/services/weekly-analytics.js#L151)
 and returning an object containing Slack specific message syntax which
includes an icon, a count, the name of the page and a link to each item.

You can use Slack’s [Block Kit Builder](https://app.slack.com/block-kit-builder/T070FFUDNH3#%7B%22blocks%22:%5B%7B%22type%22:%22header%22,%22text%22:%7B%22type%22:%22plain_text%22,%22text%22:%22%F0%9F%93%8A%207%20Days%20Google%20Analytics%20Report%22,%22emoji%22:true%7D%7D,%7B%22type%22:%22divider%22%7D,%7B%22type%22:%22section%22,%22text%22:%7B%22type%22:%22plain_text%22,%22text%22:%22Top%20ten%20page%20views.%22%7D%7D,%7B%22type%22:%22context%22,%22elements%22:%5B%7B%22type%22:%22mrkdwn%22,%22text%22:%221.%20%3Chttps://www.example.com%7CItem%201%3E%5Cn2.%20%3Chttps://www.example.com%7CItem%202%3E%5Cn%203.%20%3Chttps://www.example.com%7CItem%203%3E%22%7D%5D%7D%5D%7D) to construct your own message format.

```text
`// src/services/weekly-analytics.js#151

    const slackList = report.map((item, index) => {
      const {
        position,
        url,
        title,
        count: { thisWeek, lastWeek },
        status,
      } = item;

      return {
        type: 'context',
        elements: [
          {
            type: 'image',
            image_url: `${reportConfig.url}/images/${status}`,
            alt_text: 'icon',
          },
          {
            type: 'mrkdwn',
            text: `${position}.  <${url}|${title}> | *\`${`x${thisWeek}`}\`* / x${lastWeek}`,
          },
        ],
      };
    });
`
```

Before you can run the GitHub Action, you will need to complete a number of **Google**, **Slack**, and **GitHub** steps.

Ready to get going?

## Creating a Google Cloud Project [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#creating-a-google-cloud-project)

Head over to your [Google Cloud console](https://console.cloud.google.com/), and from the dropdown menu at the top of the screen, click **Select a project**, and when the modal opens up, click **NEW PROJECT**.

[![Google Cloud console with the highlighted dropdown menu Select a project and a New Project button](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-select-project.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-select-project.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-select-project.jpg))
### Project name [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#project-name)

On the next screen, give your project a name and click **CREATE**. In my example, I’ve named the project **smashing-weekly-analytics**.

[![Google Cloud console with the highlighted project name](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-project-name.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-project-name.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-project-name.jpg))
### Enable APIs & Services [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#enable-apis-services)

In this step, you’ll enable the Google Analytics Data API for your new project. From the left-hand sidebar, navigate to **APIs & Services** > **Enable APIs & services**. At the top of the screen, click **+ ENABLE APIS & SERVICES**.

[![Google Cloud console with the highlighted APIs & Services](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-enable-apis-and-services.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-enable-apis-and-services.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-enable-apis-and-services.jpg))
### Enable Google Analytics Data API [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#enable-google-analytics-data-api)

Search for “**Google analytics data API**,” select it from the list, then click **ENABLE**.

[![Google Cloud console with the highlighted Google analytics data API](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-enable-api.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-enable-api.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-enable-api.jpg))
### Create Credentials for Google Analytics Data API [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#create-credentials-for-google-analytics-data-api)

With the API enabled in your project, you can now create the required credentials. Click the **CREATE CREDENTIALS** button at the top right of the screen to set up a new Service account.

A
 Service account allows an “application” to interact with Google APIs,
providing the credentials include the required services. In this
example, the credentials grant access to the Google Analytics Data API.

[![Google Cloud console with the highlighted CREATE CREDENTIALS button](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-create-credentials.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-create-credentials.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-create-credentials.jpg))
### Service Account Credentials Type [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#service-account-credentials-type)

On the next screen, select **Google Analytics Data API** from the dropdown menu and **Application data**, then click **NEXT**.

[![Google Cloud console with the highlighted Service Account Credentials Type](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-credentials-type-1.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-credentials-type-1.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-credentials-type-1.jpg))
### Service Account Details [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#service-account-details)

On the next screen, give your Service account a **name**, **ID**, and **description** (optional). Then click **CREATE AND CONTINUE**.

In my example, I’ve given my service account a name and ID of **smashing-weekly-analytics** and added a short description that explains what the service account does.

[![Google Cloud console with the highlighted Service Account Details](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-credentials-details-2.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-credentials-details-2.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-credentials-details-2.jpg))
### Service Account Role [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#service-account-role)

On the next screen, select **Owner** for the **Role**, then click **CONTINUE**.

[![Google Cloud console with the highlighted Service Accounts](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-credentials-role-3.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-credentials-role-3.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-credentials-role-3.jpg))
### Service Account Done [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#service-account-done)

You can leave the fields blank in this last step and click **DONE** when you’re ready.

[![Google Cloud console with the highlighted button Done in Service Accounts](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-credentials-done-4.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-credentials-done-4.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-credentials-done-4.jpg))
### Service Account Keys [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#service-account-keys)

From the left-hand navigation, select **Service Accounts**, then click the “**more dots**” to open the menu and select **Manage keys**.

[![Google Cloud console with the highlighted Service Accounts in the navigation](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-service-account-manage-keys.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-service-account-manage-keys.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-service-account-manage-keys.jpg))
### Service Accounts Add Key [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#service-accounts-add-key)

On the next screen, locate the **KEYS** tab at the top of the screen, then click **ADD KEY** and select **Create new key**.

[![Google Cloud console with the highlighted KEYS tab](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-service-account-add-key.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-service-account-add-key.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-service-account-add-key.jpg))
### Service Accounts Download Keys [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#service-accounts-download-keys)

On the next screen, select **JSON** as the key type, then click **CREATE** to download your Google Application credentials `.json` file.

[![Google Cloud console with the highlighted JSON as the key type](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-service-account-add-json.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-service-account-add-json.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-service-account-add-json.jpg))
### Google Application Credentials [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#google-application-credentials)

If you open the `.json` file in your code editor, you should be looking at something similar to the one below.

[![A screenshot of .json file in a code editor](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-service-account-vs-code.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-service-account-vs-code.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-cloud-service-account-vs-code.jpg))

In case you’re wondering, no, you can’t use an object as a variable defined in an `.env` file. To use these credentials, it’s necessary to convert the whole file into a base64 string.

**Note**: *I wrote a more detailed post about how to use Google Application credentials as environment variables here: “[How to Use Google Application .json Credentials in Environment Variables](https://www.paulie.dev/posts/2024/06/how-to-use-google-application-json-credentials-in-environment-variables/).”*

From your terminal, run the following: replace **name-of-creds-file.json** with the name of your `.json` file.

```text
`cat name-of-creds-file.json | base64
`
```

If you’ve already cloned the repo and followed the [Getting started steps in the README](https://github.com/PaulieScanlon/smashing-weekly-analytics?tab=readme-ov-file#google-analytics-to-slack-notification-using-github-actions), add the base64 string returned after running the above and add it to the `GOOGLE_APPLICATION_CREDENTIALS_BASE64` variable in your `.env` file, but make sure you wrap the string with double quotation makes.

```text
`GOOGLE_APPLICATION_CREDENTIALS_BASE64="abc123"
`
```

That
 completes the Google project side of things. The next step is to add
your service account email to your Google Analytics property and find
your Google Analytics **Property ID**.

-
          [![Article image](https://files.smashing.media/partners/progress/kendoui-react.svg)

Leverage robust data-fetching and optimized bundle size with the KendoReact Server Data Grid

            Try now](https://bit.ly/SB_March_KendoUI)

## Google Analytics Properties [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#google-analytics-properties)

Whilst
 your service account now has access to the Google Analytics Data API,
it doesn’t yet have access to your Google Analytics account.

### Get Google Analytics Property ID [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#get-google-analytics-property-id)

To make queries to the Google Analytics API, you’ll need to know your **Property ID**. You can find it by heading over to your [Google Analytics account](https://analytics.google.com/). Make sure you’re on the correct property (in the screenshot below, I’ve selected paulie.dev — GA4).

Click the admin **cog** in the bottom left-hand side of the screen, then click **Property details**.

[![A screenshot of the Google Analytics account with the highlighted Property details](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-analytics-admin-1.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-analytics-admin-1.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-analytics-admin-1.jpg))

On the next screen, you’ll see the **PROPERTY ID** in the top right corner. If you’ve already cloned the repo and followed the [Getting started steps in the README](https://github.com/PaulieScanlon/smashing-weekly-analytics?tab=readme-ov-file#google-analytics-to-slack-notification-using-github-actions), add the property ID value to the `GA4_PROPERTY_ID` variable in your `.env` file.

[![A screenshot of the Google Analytics account with the highlighted PROPERTY ID](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-analytics-admin-2.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-analytics-admin-2.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-analytics-admin-2.jpg))
### Add Client Email to Google Analytics [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#add-client-email-to-google-analytics)

From the Google application credential `.json` file you downloaded earlier, locate the `client_email` and copy the email address.

In my example, it looks like this: [**smashing-weekly-analytics@smashing-weekly-analytics.iam.gserviceaccount.com**](mailto:tns-weekly-analytics@tns-weekly-analytics.iam.gserviceaccount.com).

Now navigate to **Property access management** from the left hide side navigation and click the **+** in the top right-hand corner, then click **Add users**.

[![A screenshot of the Google Analytics account with the highlighted Property access management](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-analytics-admin-3.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-analytics-admin-3.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-analytics-admin-3.jpg))

On the next screen, add the **client_email** to the **Email addresses** input, uncheck **Notify new users by email**, and select **Viewer** under **Direct roles and data restrictions**, then click **Add**.

[![A screenshot of the Google Analytics account on how to add users](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-analytics-admin-4.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-analytics-admin-4.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-google-analytics-admin-4.jpg))

That
 completes the Google Analytics properties section. Your “application”
will use the Google application credentials containing the **client_email** and will now have access to your Google Analytics account via the Google Analytics Data API.

## Slack Channels and Webhook [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#slack-channels-and-webhook)

In
 the following steps, you’ll create a new Slack channel that will be
used to post messages sent from your “application” using a [Slack Webhook](https://api.slack.com/messaging/webhooks).

### Creating The Slack Channel [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#creating-the-slack-channel)

Create a new channel in your Slack workspace. I’ve named mine #**weekly-analytics-report**. You’ll need to set this up before proceeding to the next step.

### Creating a Slack App [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#creating-a-slack-app)

Head over to the [slack api](https://api.slack.com/apps) dashboard, and click **Create an App**.

[![A screenshot of the slack api dashboard](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-1.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-1.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-1.jpg))

On the next screen, select **From an app manifest**.

[![A screenshot of the slack api dashboard](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-2.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-2.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-2.jpg))

On the next screen, select your Slack workspace, then click **Next**.

[![A screenshot of the slack api dashboard with the selected Slack workspace](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-3.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-3.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-3.jpg))

On this screen, you can give your app a name. In my example, I’ve named my **Weekly Analytics Report**. Click **Next** when you’re ready.

[![A screenshot of the slack api dashboard with the highlighted name of the app](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-4.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-4.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-4.jpg))

On step 3, you can just click **Done**.

With the App created, you can now set up a Webhook.

### Creating a Slack Webhook [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#creating-a-slack-webhook)

Navigate to **Incoming Webhooks** from the left-hand navigation, then switch the Toggle to **On** to activate incoming webhooks. Then, at the bottom of the screen, click **Add New Webook to Workspace**.

[![A screenshot with the highlighted Incoming Webhooks](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-5.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-5.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-5.jpg))

On the next screen, select your Slack workspace and a channel that you’d like to use to post messages, too, and click **Allow**.

[![A screenshot with the selected Slack workspace and a channel](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-6.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-6.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-6.jpg))

You should now see your new Slack Webhook with a copy button. Copy the **Webhook URL**, and if you’ve already cloned the repo and followed the [Getting started steps in the README](https://github.com/PaulieScanlon/smashing-weekly-analytics?tab=readme-ov-file#google-analytics-to-slack-notification-using-github-actions), add the **Webhook URL** to the `SLACK_WEBHOOK_URL` variable in your `.env` file.

[![Article image](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-7.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-7.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-7.jpg))
### Slack App Configuration [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#slack-app-configuration)

From the left-hand navigation, select **Basic Information**. On this screen, you can customize your app and add an icon and description. Be sure to click **Save Changes** when you’re done.

[![Slack app configuration with the basic information tab](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-8.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-8.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-8.jpg))

If you now head over to your Slack, you should see that your app has been added to your workspace.

[![A screenshot from Slack with the highlighted Weekly Analytics report](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-9.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-9.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-9.jpg))

That
 completes the Slack section of this article. It’s now time to add your
environment variables to GitHub Secrets and run the workflow.

## Add GitHub Secrets [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#add-github-secrets)

Head over to the **Settings** tab of your GitHub repository, then from the left-hand navigation, select **Secrets and variables**, then click **Actions**.

Add the three variables from your `.env` file under **Repository secrets**.

**A note on the base64 string**: *You won’t need to include the double quotes!*

[![A screenshot of a GitHub repository](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-github-1.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-github-1.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-github-1.jpg))
## Run Workflow [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#run-workflow)

To test if your Action is working correctly, head over to the **Actions** tab of your GitHub repository, select the Job name (**Weekly Analytics Report**), then click **Run workflow**.

[![A screenshot of a GitHub repository with a Weekly Analytics Report](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-github-2.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-github-2.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-github-2.jpg))

If
 everything worked correctly, you should now be looking at a nicely
formatted list of the top ten page views on your site in Slack.

[![A weekly analytics report with top ten page views](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-message-screenshot-end.jpg)](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-message-screenshot-end.jpg)([Large preview](https://files.smashing.media/articles/how-create-weekly-google-analytics-report-posts-slack/smashing-google-analytics-report-slack-message-screenshot-end.jpg))
## Finished [#](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/#finished)

And
 that’s it! A fully automated Google Analytics report that posts
directly to your Slack. I’ve worked in a few places where Google
Analytics data was on lockdown, and I think this approach to sharing
Analytics data with Slack (something everyone has access to) could be
super valuable for various people in your organization.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
