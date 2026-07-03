import cv2

# SET A FIXED WIDTH AND HEIGHT
frameWidth, frameHeight = 640, 480
# LOCATE VIDEO FROM DISK
carVideo = cv2.VideoCapture('videos/jet2.mp4')

# READ THE VIDEO
success, frame = carVideo.read()

if success:
    new_resized_car = cv2.resize(frame, (frameWidth, frameHeight))

    # CREATE TWO SEPARATE DETECTIVE ENGINES
    object_tracker1 = cv2.TrackerMIL_create()
    object_tracker2 = cv2.TrackerMIL_create()

    # SELECT TARGET 1 (e.g., Lead Jet)
    # Hint: When the first window pops up, select target 1 and hit ENTER.
    # A second window will immediately open for target 2!
    trackingArea1 = cv2.selectROI("Select Target 1", new_resized_car, True, True)
    #trackingArea2 = cv2.selectROI("Select Target 2", new_resized_car, True, True)

    # PASS INDEPENDENT REGIONS TO THEIR RESPECTIVE TRACKERS
    object_tracker1.init(new_resized_car, trackingArea1)
    #object_tracker2.init(new_resized_car, trackingArea2)

    # Clear both selection utility windows cleanly
    cv2.destroyWindow("Select Target 1")
    #cv2.destroyWindow("Select Target 2")

while True:
    success, frame = carVideo.read()
    if not success:
        break

    new_resized_car = cv2.resize(frame, (frameWidth, frameHeight))

    # UPDATE EACH TRACKER INDEPENDENTLY IN MEMORY
    found1, box1 = object_tracker1.update(new_resized_car)
    #found2, box2 = object_tracker2.update(new_resized_car)

    # ---------------------------------------------------------
    # TRACKER 1 PIPELINE (Blue Box)
    # ---------------------------------------------------------
    if found1:
        x1, y1, w1, h1 = int(box1[0]), int(box1[1]), int(box1[2]), int(box1[3])
        cv2.rectangle(new_resized_car, (x1, y1), (x1 + w1, y1 + h1), (255, 0, 0), 2)
        cv2.putText(new_resized_car, "Jet 1: Locked", (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 0, 0), 2)
    else:
        cv2.putText(new_resized_car, "Jet 1: LOST!", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)

    # ---------------------------------------------------------
    # TRACKER 2 PIPELINE (Green Box)
    # ---------------------------------------------------------
    #if found2:
        # FIXED: Ensuring all components strictly use box2 indexes
        #x2, y2, w2, h2 = int(box2[0]), int(box2[1]), int(box2[2]), int(box2[3])
        #cv2.rectangle(new_resized_car, (x2, y2), (x2 + w2, y2 + h2), (0, 255, 0), 2)
        #cv2.putText(new_resized_car, "Jet 2: Locked", (x2, y2 - 10),
                    #cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 0), 2)
    #else:
        #cv2.putText(new_resized_car, "Jet 2: LOST!", (20, 70),
                    #cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    # DISPLAY FINAL MULTI-TRACK MATRICES
    cv2.imshow("Frame", new_resized_car)
    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

carVideo.release()
cv2.destroyAllWindows()