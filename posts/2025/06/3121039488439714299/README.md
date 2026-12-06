# Building An Offline-Friendly Image Upload System

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-06-18T06:02:00.000-07:00
- **Last updated:** 2025-06-18T06:02:00.122-07:00
- **Labels:** javascript, Serverless, User experience
- **Original article:** [https://honeyvig.blogspot.com/2025/06/building-offline-friendly-image-upload.html](https://honeyvig.blogspot.com/2025/06/building-offline-friendly-image-upload.html)
- **Blogger post ID:** `3121039488439714299`

---

Poor internet connectivity doesn’t have to mean poor UX. With PWA technologies like `IndexedDB`,
 service workers, and the Background Sync API, you can build an
offline-friendly image upload system that queues uploads and retries
them automatically — so your users can upload stress-free, even when
offline.

So, you’re filling out an online form, and it
 asks you to upload a file. You click the input, select a file from your
 desktop, and are good to go. But something happens. The network drops,
the file disappears, and you’re stuck having to re-upload the file. **Poor network connectivity** can lead you to spend an unreasonable amount of time trying to upload files successfully.

What
 ruins the user experience stems from having to constantly check network
 stability and retry the upload several times. While we may not be able
to do much about network connectivity, as developers, we can always do
something to ease the pain that comes with this problem.

One of
the ways we can solve this problem is by tweaking image upload systems
in a way that enables users to upload images offline — **eliminating the need for a reliable network connection**, and then having the system retry the upload process when the network becomes stable, without the user intervening.

This article is going to focus on explaining how to build **an offline-friendly image upload system** using PWA (progressive web application) technologies such as `IndexedDB`,
 service workers, and the Background Sync API. We will also briefly
cover tips for improving the user experience for this system.

## Planning The Offline Image Upload System

Here’s a flow chart for an offline-friendly image upload system.

[![Flow chart of an offline-friendly image upload system](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/building-offline-friendly-image-upload-system/1-upload-system-flow-chart.png)](https://files.smashing.media/articles/building-offline-friendly-image-upload-system/1-upload-system-flow-chart.png)Flow chart of an offline-friendly image upload system ([Large preview](https://files.smashing.media/articles/building-offline-friendly-image-upload-system/1-upload-system-flow-chart.png))

As shown in the flow chart, the process unfolds as follows:

- **The user selects an image.**
The process begins by letting the user select their image.

- **The image is stored locally in `IndexedDB`.**
Next,
 the system checks for network connectivity. If network connectivity is
available, the system uploads the image directly, avoiding unnecessary
local storage usage. However, if the network is not available, the image
 will be stored in `IndexedDB`.

- **The service worker detects when the network is restored.**
With the image stored in `IndexedDB`, the system waits to detect when the network connection is restored to continue with the next step.

- **The background sync processes pending uploads.**
The moment the connection is restored, the system will try to upload the image again.

- **The file is successfully uploaded**.
The moment the image is uploaded, the system will remove the local copy stored in `IndexedDB`.
## Implementing The System

The
 first step in the system implementation is allowing the user to select
their images. There are different ways you can achieve this:

- You can use a simple `<input type="file">` element;

- A drag-and-drop interface.

I
 would advise that you use both. Some users prefer to use the
drag-and-drop interface, while others think the only way to upload
images is through the `<input type="file">` element.
Having both options will help improve the user experience. You can also
consider allowing users to paste images directly in the browser using
the Clipboard API.

### Registering The Service Worker

At the heart of this solution is the [service worker](https://www.smashingmagazine.com/2016/02/making-a-service-worker/). Our service worker is going to be responsible for retrieving the image from the `IndexedDB` store, uploading it when the internet connection is restored, and clearing the `IndexedDB` store when the image has been uploaded.

To use a service worker, you first have to register one:

```text
`if ('serviceWorker' in navigator) {
  navigator.serviceWorker.register('/service-worker.js')
    .then(reg => console.log('Service Worker registered', reg))
    .catch(err => console.error('Service Worker registration failed', err));
}
`
```

### Checking For Network Connectivity

Remember, the problem we are trying to solve is caused by **unreliable network connectivity**.
 If this problem does not exist, there is no point in trying to solve
anything. Therefore, once the image is selected, we need to check if the
 user has a reliable internet connection before registering a sync event
 and storing the image in `IndexedDB`.

```text
`function uploadImage() {
  if (navigator.onLine) {
    // Upload Image
  } else {
    // register Sync Event
    // Store Images in IndexedDB
  }
}
`
```

**Note**: I’m only using the `navigator.onLine` property here to demonstrate how the system would work. The `navigator.onLine` property is **unreliable**,
 and I would suggest you come up with a custom solution to check whether
 the user is connected to the internet or not. One way you can do this
is by sending a ping request to a server endpoint you’ve created.

### Registering The Sync Event

Once
 the network test fails, the next step is to register a sync event. The
sync event needs to be registered at the point where the system fails to
 upload the image due to a poor internet connection.

```text
`async function registerSyncEvent() {
  if ('SyncManager' in window) {
    const registration = await navigator.serviceWorker.ready;
    await registration.sync.register('uploadImages');
    console.log('Background Sync registered');
  }
}
`
```

After registering the sync event, you need to listen for it in the service worker.

```text
`self.addEventListener('sync', (event) => {
  if (event.tag === 'uploadImages') {
    event.waitUntil(sendImages());
  }
});
`
```

The `sendImages` function is going to be an asynchronous process that will retrieve the image from `IndexedDB` and upload it to the server. This is what it’s going to look like:

```text
`async function sendImages() {
  try {
    // await image retrieval and upload
  } catch (error) {
    // throw error
  }
}
`
```

### Opening The Database

The first thing we need to do in order to store our image locally is to open an `IndexedDB` store. As you can see from the code below, we are creating **a global variable to store the database instance**. The reason for doing this is that, subsequently, when we want to retrieve our image from `IndexedDB`, we wouldn’t need to write the code to open the database again.

```text
`let database; // Global variable to store the database instance

function openDatabase() {
  return new Promise((resolve, reject) => {
    if (database) return resolve(database); // Return existing database instance

    const request = indexedDB.open("myDatabase", 1);

    request.onerror = (event) => {
      console.error("Database error:", event.target.error);
      reject(event.target.error); // Reject the promise on error
    };

    request.onupgradeneeded = (event) => {
        const db = event.target.result;
        // Create the "images" object store if it doesn't exist.
        if (!db.objectStoreNames.contains("images")) {
          db.createObjectStore("images", { keyPath: "id" });
        }
        console.log("Database setup complete.");
    };

    request.onsuccess = (event) => {
      database = event.target.result; // Store the database instance globally
      resolve(database); // Resolve the promise with the database instance
    };
  });
}
`
```

### Storing The Image In IndexedDB

With the `IndexedDB` store open, we can now store our images.

Now, you may be wondering why an easier solution like `localStorage` wasn’t used for this purpose.

The reason for that is that `IndexedDB` operates asynchronously and doesn’t block the main JavaScript thread, whereas `localStorage` runs synchronously and can block the JavaScript main thread if it is being used.

Here’s how you can store the image in `IndexedDB`:

```text
`async function storeImages(file) {
  // Open the IndexedDB database.
  const db = await openDatabase();
  // Create a transaction with read and write access.
  const transaction = db.transaction("images", "readwrite");
  // Access the "images" object store.
  const store = transaction.objectStore("images");
  // Define the image record to be stored.
  const imageRecord = {
    id: IMAGE_ID,   // a unique ID
    image: file     // Store the image file (Blob)
  };
  // Add the image record to the store.
  const addRequest = store.add(imageRecord);
  // Handle successful addition.
  addRequest.onsuccess = () => console.log("Image added successfully!");
  // Handle errors during insertion.
  addRequest.onerror = (e) => console.error("Error storing image:", e.target.error);
}
`
```

With
 the images stored and the background sync set, the system is ready to
upload the image whenever the network connection is restored.

### Retrieving And Uploading The Images

Once the network connection is restored, the sync event will fire, and the service worker will retrieve the image from `IndexedDB` and upload it.

```text
`async function retrieveAndUploadImage(IMAGE_ID) {
  try {
    const db = await openDatabase(); // Ensure the database is open
    const transaction = db.transaction("images", "readonly");
    const store = transaction.objectStore("images");
    const request = store.get(IMAGE_ID);
    request.onsuccess = function (event) {
      const image = event.target.result;
      if (image) {
        // upload Image to server here
      } else {
        console.log("No image found with ID:", IMAGE_ID);
      }
    };
    request.onerror = () => {
        console.error("Error retrieving image.");
    };
  } catch (error) {
    console.error("Failed to open database:", error);
  }
}
`
```

### Deleting The IndexedDB Database

Once the image has been uploaded, the `IndexedDB` store is no longer needed. Therefore, it should be deleted along with its content to free up storage.

```text
`function deleteDatabase() {
  // Check if there's an open connection to the database.
  if (database) {
    database.close(); // Close the database connection
    console.log("Database connection closed.");
  }

  // Request to delete the database named "myDatabase".
  const deleteRequest = indexedDB.deleteDatabase("myDatabase");

  // Handle successful deletion of the database.
  deleteRequest.onsuccess = function () {
    console.log("Database deleted successfully!");
  };

  // Handle errors that occur during the deletion process.
  deleteRequest.onerror = function (event) {
    console.error("Error deleting database:", event.target.error);
  };

  // Handle cases where the deletion is blocked (e.g., if there are still open connections).
  deleteRequest.onblocked = function () {
    console.warn("Database deletion blocked. Close open connections and try again.");
  };
}
`
```

With that, the entire process is complete!

## Considerations And Limitations

While
 we’ve done a lot to help improve the experience by supporting offline
uploads, the system is not without its limitations. I figured I would
specifically call those out because it’s worth knowing where this
solution might fall short of your needs.

- **No Reliable Internet Connectivity Detection**
JavaScript
 does not provide a foolproof way to detect online status. For this
reason, you need to come up with a custom solution for detecting online
status.

- **Chromium-Only Solution**
The Background Sync API is currently [limited to Chromium-based browsers](https://developer.mozilla.org/en-US/docs/Web/API/Background_Synchronization_API#browser_compatibility).
 As such, this solution is only supported by Chromium browsers. That
means you will need a more robust solution if you have the majority of
your users on non-Chromium browsers.

- **`IndexedDB` Storage Policies**
Browsers impose storage limitations and eviction policies for `IndexedDB`. For instance, in Safari, data stored in `IndexedDB`
 has a lifespan of seven days if the user doesn’t interact with the
website. This is something you should bear in mind if you do come up
with an alternative for the background sync API that supports Safari.

## Enhancing The User Experience

Since
 the entire process happens in the background, we need a way to inform
the users when images are stored, waiting to be uploaded, or have been
successfully uploaded. Implementing certain **UI elements**
 for this purpose will indeed enhance the experience for the users.
These UI elements may include toast notifications, upload status
indicators like spinners (to show active processes), progress bars (to
show state progress), network status indicators, or buttons to provide
retry and cancel options.

## Wrapping Up

Poor
 internet connectivity can disrupt the user experience of a web
application. However, by leveraging PWA technologies such as `IndexedDB`,
 service workers, and the Background Sync API, developers can help
improve the reliability of web applications for their users, especially
those in areas with unreliable internet connectivity.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
