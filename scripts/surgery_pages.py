#!/usr/bin/env python3
"""Evergreen surgery-recovery guides for search, kept off the homepage.

These pages are published immediately. They are not part of the daily reads
series, so publish-reads.py will not unpublish them.
"""

from __future__ import annotations

import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import seo_head as seo  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RECOVERY = ROOT / "recovery"
TODAY = "2026-12-02"
CSS_MARKER = "/* surgery recovery guides */"

GUIDES = [
    {
        "slug": "mastectomy-recovery-dmv",
        "link": "Mastectomy recovery in the DMV",
        "hook": "Getting a mastectomy soon? A lift chair lets you stand without pushing through a healing chest.",
        "title": "Mastectomy recovery in DC, Maryland, and Virginia",
        "description": "Getting a mastectomy in the DMV? A lift chair helps you stand without pushing through a healing chest. Delivered in Washington, DC, Maryland, and Virginia.",
        "h1": "Mastectomy recovery at home in Washington, DC, Maryland, and Virginia",
        "related": ["shoulder-surgery-recovery-dmv", "heart-surgery-recovery-dmv", "abdominal-surgery-recovery-dmv"],
        "sections": [
            {
                "h2": "Getting a mastectomy soon?",
                "paragraphs": [
                    "Getting a mastectomy soon? Patients getting a mastectomy, a double mastectomy, or breast reconstruction should consider a lift chair or a patient lift. The first weeks at home are full of standing up: the bathroom, the kitchen, the phone, a visitor at the door. A low couch makes every one of those stands a push through a chest and arm that are still healing.",
                    "If you are looking for mastectomy recovery in the DMV, the practical question is where you will sit and how you will get up. This guide covers single and bilateral mastectomy, nipple-sparing mastectomy, lumpectomy with lymph node surgery, and reconstruction with an implant or a tissue flap such as DIEP. Your surgeon’s instructions come first. Equipment only makes those limits easier to live with.",
                ],
            },
            {
                "h2": "Why standing up is the hard part",
                "paragraphs": [
                    "After surgery the chest is tight, a drain may still be in place, and the arm on the surgical side is a poor tool for pushing or catching yourself. Reconstruction that uses abdominal tissue adds a second healing site across the belly. Climbing out of a soft sofa then asks the chest and the abdomen to do the same job.",
                    "Lying flat also pulls across the incision, so a lot of people rest reclined for the first stretch at home. An ordinary recliner creates a new problem once you are leaned back: you still have to climb out of it. A medical-grade lift recliner raises and tilts you toward standing so your arms can stay quiet.",
                ],
            },
            {
                "h2": "How a lift chair helps after mastectomy",
                "paragraphs": [
                    "You sit, you rest, and when you need to stand you use the control. The chair brings you up. You finish the last step onto your feet. You are not planting a hand beside a drain and shoving your weight off a cushion.",
                    "Put the chair where you will actually spend the day. Keep it close to the bathroom, with a table on the side you can use, and a lamp you can reach without stretching the surgical arm. We deliver and set it up before surgery day when you want that, so the chair is already in the room when you come home to Arlington, Bethesda, Alexandria, Capitol Hill, or elsewhere in the Washington region.",
                ],
            },
            {
                "h2": "When a patient lift or a hospital bed fits better",
                "paragraphs": [
                    "A lift chair is for the hours you are up. It does not transfer someone who cannot bear weight. If a caregiver is lifting you off the toilet, out of bed, or out of a wheelchair, an Arjo Sara electronic sit-to-stand lift does that heavy work while you hold the handles. The Sara Stedy is a standing aid for shorter transfers when you can take some weight through your legs and need help to steady the move. Tell us how you are transferring and we will help you choose.",
                    "A hospital bed helps at night. You raise the head without a stack of pillows that slip, and you come to sitting without a crunch through the chest or, after flap reconstruction, through the abdomen. The bed lowers so your feet reach the floor before you stand. Many families use a lift chair by day and a hospital bed at night. Renting two or more items together is 10 percent off.",
                ],
            },
            {
                "h2": "What to set up before surgery day",
                "paragraphs": [
                    "Same-day and next-day delivery cover homes in Washington, DC, Maryland, and Northern Virginia. There is no deposit. Rentals of four weeks or longer are discounted. Text 202-525-6184 and tell us the surgery date, whether reconstruction is planned, and if a caregiver will be helping with transfers.",
                    "A rental may qualify for HSA or FSA reimbursement when it is medically necessary. Your plan administrator decides. We can give you an itemized receipt.",
                ],
                "items": [
                    "A clear path from the door to the chair, wide enough for you and a helper",
                    "A table on the unrestricted side for water, the phone, and drain supplies",
                    "Shirts that open in front so you are not pulling clothing over your head",
                    "The chair or bed in place before you leave for the hospital",
                ],
            },
        ],
        "faqs": [
            {
                "q": "Should I get a lift chair before mastectomy?",
                "a": "If you can, yes. The ride home is a poor time to discover the couch is too low. We can deliver before the procedure so the recovery spot is already in place.",
            },
            {
                "q": "Do I need a patient lift as well as a recliner?",
                "a": "Many people only need the lift chair. Consider a sit-to-stand lift or a Sara Stedy if a caregiver will be transferring you from the bed, toilet, or wheelchair, especially when both the chest and the abdomen are healing.",
            },
            {
                "q": "Can I sleep in a lift chair after mastectomy?",
                "a": "Many people rest reclined because lying flat pulls on the chest. Follow your surgeon if they have named a position to use. The lift feature matters so you can leave that recline without pushing.",
            },
            {
                "q": "Do you deliver mastectomy recovery equipment in the DMV?",
                "a": "Yes. We deliver medical-grade lift chairs, the Arjo Sara sit-to-stand lift, the Sara Stedy, and electronic hospital beds to homes in Washington, DC, Maryland, and Virginia.",
            },
        ],
    },
    {
        "slug": "hip-replacement-recovery-dmv",
        "link": "Hip replacement recovery in the DMV",
        "hook": "After hip replacement, a low couch fights the way you have been told to bend. A lift chair keeps the sit higher.",
        "title": "Hip replacement recovery in DC, Maryland, and Virginia",
        "description": "After hip replacement in the DMV, a low couch fights your precautions. A lift chair helps you sit and stand. Delivery in DC, Maryland, and Virginia.",
        "h1": "Hip replacement recovery at home in Washington, DC, Maryland, and Virginia",
        "related": ["knee-replacement-recovery-dmv", "hip-fracture-recovery-dmv", "back-surgery-recovery-dmv"],
        "sections": [
            {
                "h2": "Getting a hip replacement soon?",
                "paragraphs": [
                    "Getting a hip replacement soon? Patients getting a total hip replacement, an anterior hip replacement, or hip resurfacing should consider a lift chair. Standing up from a low, soft seat drops the hip into a deep bend and then asks that new joint to push you upright. That is the motion most people are trying to avoid in the first weeks.",
                    "Hip replacement recovery in the DMV usually means coming home within a day or two, walker in hand, to a house that was not built for precautions. Posterior approaches often limit bending past a right angle, crossing the legs, and twisting. Anterior approaches often allow more. The written precautions from your surgeon win either way. A higher, firmer seat simply makes those rules easier to keep.",
                ],
            },
            {
                "h2": "Why the couch is the wrong seat",
                "paragraphs": [
                    "A sofa puts your hips below your knees. Standing from there means leaning forward, which is exactly the bend many hip precautions restrict, and it is unsteady if the operated leg will not take full weight yet. People catch themselves on the coffee table. That is how a good surgery meets a bad piece of furniture.",
                    "A medical-grade lift recliner holds you in a supported sit and brings you forward when it is time to stand. You still take the last step with the walker. You are not hauling yourself out of a cushion. Keep the walker within reach before you start the lift, and let the chair finish its motion before you step away.",
                ],
            },
            {
                "h2": "Chair, bed, or a lift for the caregiver",
                "paragraphs": [
                    "Use the lift chair for the seats you use most: meals, visits, and the hours you are awake. A firm, higher seat at the table helps too, but the chair with a lift is the one that saves you when you are tired in the afternoon.",
                    "An electronic hospital bed helps the transfer from sleeping to standing. Set the height so your feet are flat on the floor and the bed lines up with the chair or a wheelchair. If a caregiver is doing the lifting rather than guiding balance, an Arjo Sara sit-to-stand lift carries the weight. The Sara Stedy fits shorter standing transfers when you can participate and need a frame to steady you. Falls in the first weeks are the risk worth planning for.",
                ],
            },
            {
                "h2": "Have it in the house before discharge",
                "paragraphs": [
                    "Families coming home from hospitals across Northern Virginia, Maryland, and Washington, DC do better when the chair is already plugged in. We deliver same day and next day, including before the operation. Tell us about stairs, narrow hallways, and which floor you will live on. A lot of hip recoveries happen entirely on the main floor.",
                    "There is no deposit. Two or more items are 10 percent off, and rentals of four weeks or longer are discounted. Text 202-525-6184 with the surgery date and which hip. A rental may qualify for HSA or FSA reimbursement when medically necessary. Your plan administrator decides.",
                ],
                "items": [
                    "Walker or cane parked beside the chair, not across the room",
                    "Rugs pulled up on the path to the bathroom",
                    "A firm chair height that does not break your bend limit",
                    "Night light for bathroom trips, when the leg is stiffest",
                ],
            },
        ],
        "faqs": [
            {
                "q": "Is a lift chair safe after anterior and posterior hip replacement?",
                "a": "The chair supports the precautions your surgeon gave you. Those precautions differ by approach. A higher seat and a powered stand help in both cases because you are not dropping into a deep bend to get up.",
            },
            {
                "q": "Should I sleep in the lift chair after hip replacement?",
                "a": "Some people do for a few nights. Many go back to a bed if they can lie in the position their surgeon allowed. A hospital bed is the better night setup if getting in and out of a flat bed is the problem.",
            },
            {
                "q": "How long do people rent a chair after hip replacement?",
                "a": "Often a few weeks, through the period when standing from a low seat is still unsteady. Longer recoveries cost less per week after four weeks. Send it back when you are walking well from your own furniture.",
            },
            {
                "q": "Do you rent hip recovery equipment across the DMV?",
                "a": "Yes. Lift chairs, sit-to-stand lifts, the Sara Stedy, and hospital beds are delivered in Washington, DC, Maryland, and Virginia.",
            },
        ],
    },
    {
        "slug": "knee-replacement-recovery-dmv",
        "link": "Knee replacement recovery in the DMV",
        "hook": "A swollen new knee does not want a low seat. A lift chair stands you up with less of a bend.",
        "title": "Knee replacement recovery in DC, Maryland, and Virginia",
        "description": "Knee replacement recovery is harder from a low seat. Rent a lift chair in Washington, DC, Maryland, and Virginia and stand with less bending.",
        "h1": "Knee replacement recovery at home in Washington, DC, Maryland, and Virginia",
        "related": ["hip-replacement-recovery-dmv", "foot-and-ankle-surgery-recovery-dmv", "hip-fracture-recovery-dmv"],
        "sections": [
            {
                "h2": "Getting a knee replacement soon?",
                "paragraphs": [
                    "Getting a knee replacement soon? Patients getting a total knee replacement, a partial knee replacement, or a revision should consider a lift chair. Standing from a sofa means the knee bends deeply, then pushes your whole body weight up through swelling and a fresh incision. That first week at home is full of those stands.",
                    "Knee replacement recovery in the DMV is often outpatient or a one-night stay. You come back to the same low furniture you had before the knee hurt. The chair you heal in should not be that furniture. A lift recliner brings you to your feet so the new knee does less of the launch.",
                ],
            },
            {
                "h2": "Swelling, stiffness, and the seat height",
                "paragraphs": [
                    "A stiff knee is hardest to bend and hardest to straighten, sometimes in the same afternoon. A low seat demands the bend. A lift chair starts the stand for you and lets you keep the foot in a position your therapist can live with. Have the walker in front of you before the chair rises.",
                    "Elevation helps swelling, and a recliner can raise the leg while you rest. Ask your therapist how they want the knee supported. If you have been told to work on getting the knee straight, the leg should not stay parked in a bend for hours. The chair is a tool. The exercise plan still leads.",
                ],
            },
            {
                "h2": "Daytime chair, nighttime bed",
                "paragraphs": [
                    "Most of the day is sitting, icing, and short walks. The lift chair is the base for that. Put a table on your stronger side for water, ice packs, and the phone. Night bathroom trips are when people rush and miss the walker. A clear, lit path matters more than a fancy setup.",
                    "If getting out of your own bed is the part that fails, an electronic hospital bed raises and lowers so you sit on the edge with both feet down, then stand. Caregivers who are hauling rather than spotting should look at an Arjo Sara sit-to-stand lift. The Sara Stedy is the smaller standing aid for transfers you can take part in. Renting the chair and the bed together is 10 percent off.",
                ],
            },
            {
                "h2": "Delivery before the knee is done",
                "paragraphs": [
                    "We deliver across Washington, DC, Maryland, and Virginia, including Fairfax, Rockville, Silver Spring, Alexandria, and Baltimore. Same-day and next-day delivery include the days before surgery. There is no deposit. Text 202-525-6184 with the date and which knee.",
                    "A rental may qualify for HSA or FSA reimbursement when medically necessary. Your plan administrator decides, and an itemized receipt is available.",
                ],
                "items": [
                    "Walker within reach of the chair and the bed",
                    "Ice packs and a way to elevate that your therapist approved",
                    "Rugs and cords off the walking path",
                    "A planned spot on the floor where the bathroom already is",
                ],
            },
        ],
        "faqs": [
            {
                "q": "Will a lift chair bend my new knee too much?",
                "a": "You control the recline. The point of the lift is to stand without forcing a deep bend out of a low couch. Follow the range your therapist wants, and do not stay in a bent position if you have been told to straighten the knee.",
            },
            {
                "q": "Is a recliner useful after partial knee replacement too?",
                "a": "Yes, when standing from your current chairs is still painful or unsteady. Partial replacements often recover faster. Rent for the weeks you need, then send it back.",
            },
            {
                "q": "What if both knees are being replaced?",
                "a": "Standing is harder when neither leg is a reliable pusher. A lift chair and a clear path matter more, and a caregiver may need a sit-to-stand lift for the first transfers. Tell us it is both knees when you text.",
            },
            {
                "q": "Can you deliver before my knee surgery in the DMV?",
                "a": "Yes. We set the chair or bed up in Washington, DC, Maryland, and Virginia before discharge, including same day and next day.",
            },
        ],
    },
    {
        "slug": "back-surgery-recovery-dmv",
        "link": "Back surgery recovery in the DMV",
        "hook": "After back surgery, getting off a couch means bending, lifting, and twisting. A lift chair stands you up instead.",
        "title": "Back surgery recovery in DC, Maryland, and Virginia",
        "description": "After back surgery in the DMV, bending to get off a couch strains a healing spine. A lift chair and hospital bed keep those limits easier at home.",
        "h1": "Back surgery recovery at home in Washington, DC, Maryland, and Virginia",
        "related": ["neck-surgery-recovery-dmv", "hip-replacement-recovery-dmv", "abdominal-surgery-recovery-dmv"],
        "sections": [
            {
                "h2": "Getting back surgery soon?",
                "paragraphs": [
                    "Getting back surgery soon? Patients getting a lumbar fusion, laminectomy, discectomy, microdiscectomy, or surgery for spinal stenosis should consider a lift chair and, often, a hospital bed. The limits people hear most are simple: do not bend, do not lift, do not twist. A low couch asks you to do all three just to stand up.",
                    "Back surgery recovery in the DMV can mean a large fusion or a smaller decompression. The furniture problem is similar. Sitting time may be limited early, so the goal is not a chair you live in all day. The goal is a chair you can leave without rounding your back when you are allowed to sit.",
                ],
            },
            {
                "h2": "Log rolling, sitting, and standing",
                "paragraphs": [
                    "Getting out of a flat bed after lumbar surgery is usually taught as a log roll: roll to your side as one unit, then push up through the arms to sitting. A soft mattress and a low height make that sequence sloppy. An electronic hospital bed raises the head, gives you a rail to organize the roll, and lowers so your feet reach the floor.",
                    "Once you are sitting, a lift recliner finishes the job the precautions are trying to protect. It brings you to standing without a forward hinge at the waist. Use it for the sits your surgeon allowed, then get up and walk as you have been told. The chair is not permission to sit for hours.",
                ],
            },
            {
                "h2": "When the caregiver needs a lift",
                "paragraphs": [
                    "If you cannot help with the stand, a family member should not be the crane. An Arjo Sara sit-to-stand lift raises you while you hold the handles. The Sara Stedy is for shorter moves, such as bed to chair, when you can bear some weight and need a stable frame. Tell us which transfers are failing: bed, toilet, or chair.",
                    "Place the bed and the chair so the transfer is a short step, not a walk across the room while you are still unsteady. Renting both is 10 percent off. There is no deposit, and four weeks or longer is discounted.",
                ],
            },
            {
                "h2": "Set the room up before you come home",
                "paragraphs": [
                    "People return to homes in Bethesda, Arlington, Fairfax, Prince George’s County, and the rest of the region from spine programs all over Washington, DC, Maryland, and Virginia. We can deliver before the surgery so the first night is not a furniture project. Text 202-525-6184 with the date and whether stairs are involved.",
                    "A rental may qualify for HSA or FSA reimbursement when medically necessary. Your plan administrator decides. We provide an itemized receipt.",
                ],
                "items": [
                    "Bed height that lets you log roll to sitting with your feet down",
                    "Chair that stands you up without a bend at the waist",
                    "No low coffee table in the path of the walker",
                    "Phone and water at elbow height, not on the floor",
                ],
            },
        ],
        "faqs": [
            {
                "q": "Is a recliner bad after lumbar fusion?",
                "a": "A soft recliner you have to climb out of is a poor match. A lift recliner is different: you use it for approved sitting, and it brings you up without bending and twisting. Follow the sitting limits your surgeon gave you.",
            },
            {
                "q": "Do I need a hospital bed after a discectomy?",
                "a": "Not always. If you can log roll out of your own bed and stand with little help, you may only need a better chair. Consider the bed if you are stuck flat or someone is pulling you up.",
            },
            {
                "q": "Can a patient lift replace spinal precautions?",
                "a": "No. The lift moves you so you are not bending and twisting to do it yourself. The precautions stay in place.",
            },
            {
                "q": "Do you deliver back-surgery equipment in the DMV?",
                "a": "Yes. Lift chairs, hospital beds, the Arjo Sara, and the Sara Stedy are delivered in Washington, DC, Maryland, and Virginia.",
            },
        ],
    },
    {
        "slug": "neck-surgery-recovery-dmv",
        "link": "Neck surgery recovery in the DMV",
        "hook": "After neck surgery, climbing out of a chair means looking down and pushing. A lift chair and a raised bed spare the neck.",
        "title": "Neck surgery recovery in DC, Maryland, and Virginia",
        "description": "After neck surgery, looking down to climb out of a chair is the hard part. Lift chairs and hospital beds delivered in DC, Maryland, and Virginia.",
        "h1": "Neck surgery recovery at home in Washington, DC, Maryland, and Virginia",
        "related": ["back-surgery-recovery-dmv", "shoulder-surgery-recovery-dmv", "heart-surgery-recovery-dmv"],
        "sections": [
            {
                "h2": "Getting neck surgery soon?",
                "paragraphs": [
                    "Getting neck surgery soon? Patients getting an ACDF, a posterior cervical fusion, or a cervical disc replacement should consider a lift chair and a bed that raises the head. Standing up from a low seat means tucking the chin, looking down, and pushing with the arms. A collar and a fresh incision make that a miserable way to leave a couch.",
                    "Neck surgery recovery in the DMV often comes with a brace, limits on lifting, and instructions to keep the head in a neutral position. Sleeping flat can throb. Reading in your lap pulls the neck forward. The house needs a seat you can leave while looking straight ahead.",
                ],
            },
            {
                "h2": "Head up for rest, level for standing",
                "paragraphs": [
                    "An electronic hospital bed holds the head at the angle you set, which pillows will not do at 3 a.m. You sit up without crunching the neck forward. From the edge, with your feet on the floor, you stand while the collar stays in the position you were shown.",
                    "A lift recliner does the same job by day. It brings you upright so you are not leading with your chin. Keep the control and a drink on a table at chest height. Reaching to the floor is one of the motions people regret after cervical surgery.",
                ],
            },
            {
                "h2": "Arms, shoulders, and getting help",
                "paragraphs": [
                    "Some people come home with arm weakness or pain from the nerve that was compressed. Pushing off an armrest is then both painful and unreliable. Let the chair do the lift. If a caregiver is supporting your trunk, look at an Arjo Sara sit-to-stand lift rather than pulling under your arms, which yanks the shoulders and the neck.",
                    "The Sara Stedy is useful for short, supervised stands when your legs are steady and your balance is the issue. Tell us whether you are in a collar and whether your arms are weak. We deliver in Washington, DC, Maryland, and Virginia, with no deposit.",
                ],
            },
            {
                "h2": "Before you leave for the hospital",
                "paragraphs": [
                    "Have the bed or chair in place in Bethesda, Arlington, Silver Spring, Alexandria, or wherever home is. Same-day and next-day delivery are available, including before the operation. Text 202-525-6184. Two or more items are 10 percent off, and four weeks or longer is discounted.",
                    "A rental may qualify for HSA or FSA reimbursement when medically necessary. Your plan administrator decides.",
                ],
                "items": [
                    "Head of the bed raised for sleep, not a sliding pile of pillows",
                    "Seat you can leave without looking down",
                    "Glasses, phone, and remote at chest height",
                    "No pet or low stool in the first steps away from the chair",
                ],
            },
        ],
        "faqs": [
            {
                "q": "Can I sleep in a recliner after cervical fusion?",
                "a": "Many people sleep with the head elevated. A lift recliner can do that if you can get out of it without jerking the neck. A hospital bed is steadier for all-night head elevation. Follow the brace rules you were given.",
            },
            {
                "q": "Should I avoid a chair with a soft back?",
                "a": "A soft, deep seat lets the head fall forward and is hard to exit. A supportive lift chair holds you up and stands you up. That is the combination that matches neck precautions.",
            },
            {
                "q": "What if I am in a hard collar?",
                "a": "Plan every stand so the collar stays in the position your surgeon set. The chair should rise fully before you step. Do not nod down to find your feet.",
            },
            {
                "q": "Do you deliver neck-surgery equipment across DC, Maryland, and Virginia?",
                "a": "Yes. Lift chairs, hospital beds, and sit-to-stand lifts are delivered throughout the DMV.",
            },
        ],
    },
    {
        "slug": "shoulder-surgery-recovery-dmv",
        "link": "Shoulder surgery recovery in the DMV",
        "hook": "A sling means you cannot push yourself up. After shoulder surgery, the chair has to do the standing.",
        "title": "Shoulder surgery recovery in DC, Maryland, and Virginia",
        "description": "A sling means you cannot push yourself up. After shoulder surgery in the DMV, a lift recliner stands you up. We deliver across DC, Maryland, and Virginia.",
        "h1": "Shoulder surgery recovery at home in Washington, DC, Maryland, and Virginia",
        "related": ["mastectomy-recovery-dmv", "neck-surgery-recovery-dmv", "heart-surgery-recovery-dmv"],
        "sections": [
            {
                "h2": "Getting shoulder surgery soon?",
                "paragraphs": [
                    "Getting shoulder surgery soon? Patients getting a rotator cuff repair, a total shoulder replacement, a reverse shoulder replacement, or labral repair should consider a lift chair. The surgical arm goes in a sling. Every chair you own assumes you will push on that arm to stand. For several weeks, you will not.",
                    "Shoulder surgery recovery in the DMV often includes sleeping in a recliner because lying flat, or rolling onto the repair, hurts. An ordinary recliner still has to be climbed out of, one-armed, in the dark. A lift recliner is the version you can leave.",
                ],
            },
            {
                "h2": "One arm, and the chair does the rest",
                "paragraphs": [
                    "Sit in the chair during the day with the sling as you were shown, a pillow supporting the arm if your therapist wants that. When you stand, the chair rises. Your other hand can reach the walker or a counter. The surgical arm stays quiet.",
                    "Put the control on the side you can use. A table on that side holds water, the phone, and ice. Do not store what you need on the floor. Reaching down and bearing weight through the repair are the two motions people are told to avoid, and furniture causes both.",
                ],
            },
            {
                "h2": "Sleep, the bed, and help from someone else",
                "paragraphs": [
                    "If a recliner is the night plan, make sure it reclines without trapping you so far back that standing feels like a fall. Test it while someone is with you. If you would rather sleep in a bed, an electronic hospital bed raises the head and keeps that angle all night, which a wedge pillow will not.",
                    "Caregivers should not pull on the surgical arm to help you up. If transfers need real lifting, an Arjo Sara sit-to-stand lift holds you by the legs and handles instead of the shoulder. The Sara Stedy steadies shorter stands when your legs are fine and balance is the only gap. Text 202-525-6184 and say which shoulder.",
                ],
            },
            {
                "h2": "Have the recliner waiting",
                "paragraphs": [
                    "We deliver in Arlington, Alexandria, Fairfax, Silver Spring, Washington, DC, and the rest of Maryland and Virginia. Same-day and next-day delivery include the day before surgery. There is no deposit. Two or more items are 10 percent off. Four weeks or longer is discounted.",
                    "A rental may qualify for HSA or FSA reimbursement when medically necessary. Your plan administrator decides.",
                ],
                "items": [
                    "Control and table on the non-surgical side",
                    "Sling and ice within reach of the good arm",
                    "A practiced stand while someone is home",
                    "Shirts that button or zip, so dressing does not become a shoulder workout",
                ],
            },
        ],
        "faqs": [
            {
                "q": "Do people really sleep in a chair after rotator cuff surgery?",
                "a": "Many do for a few weeks, because flat and side-lying bother the repair. A lift chair is safer than a regular recliner because you can get up with one arm. A hospital bed is the other way to keep the head raised.",
            },
            {
                "q": "Which side should the lift chair control be on?",
                "a": "The side you can use. Tell us left or right shoulder when you book so the chair is placed with the control in reach.",
            },
            {
                "q": "Is a patient lift needed after shoulder replacement?",
                "a": "Usually the lift chair is enough if your legs are strong. Add a sit-to-stand lift if someone would otherwise be pulling you up by the arms.",
            },
            {
                "q": "Can you deliver a shoulder recovery chair in the DMV before surgery?",
                "a": "Yes. We deliver lift chairs, hospital beds, and patient lifts across Washington, DC, Maryland, and Virginia before you come home.",
            },
        ],
    },
    {
        "slug": "heart-surgery-recovery-dmv",
        "link": "Heart surgery recovery in the DMV",
        "hook": "After open-heart surgery, you are told not to push with your arms. A lift chair stands you up without that push.",
        "title": "Heart surgery recovery in DC, Maryland, and Virginia",
        "description": "After open-heart surgery, sternal precautions say not to push with your arms. A lift chair stands you up. Delivery in DC, Maryland, and Virginia.",
        "h1": "Heart surgery recovery at home in Washington, DC, Maryland, and Virginia",
        "related": ["lung-surgery-recovery-dmv", "shoulder-surgery-recovery-dmv", "mastectomy-recovery-dmv"],
        "sections": [
            {
                "h2": "Getting heart surgery soon?",
                "paragraphs": [
                    "Getting heart surgery soon? Patients getting bypass surgery, a valve repair, or a valve replacement through the breastbone should consider a lift chair. Sternal precautions tell you not to push, pull, or lift with your arms while the bone heals. The way everyone stands up from a chair is a push. That conflict is the whole problem at home.",
                    "Heart surgery recovery in the DMV means leaving a hospital that raised and lowered the bed for you, then facing a couch that does not move. A lift recliner stands you up so the healing sternum is not the hinge. Your surgeon sets how long the precautions last. The chair does not shorten them. It lets you follow them.",
                ],
            },
            {
                "h2": "Do not push, pull, or lift",
                "paragraphs": [
                    "Holding a cough pillow to the chest is familiar. Less obvious is the armrest. Pressing down on it to boost yourself is the motion precautions are written to stop. A medical-grade lift chair raises and tilts you forward. You come to your feet without a sternal push. Keep a walker or a sturdy counter in front of you, and do not grab it with a heave.",
                    "Breathing and coughing are easier when you are not flat. The chair reclines for rest and still lets you out. If nights in a regular bed mean someone hauling you to sitting, an electronic hospital bed sits you up without your arms. That is often the piece cardiac rehab teams wish was already in the house.",
                ],
            },
            {
                "h2": "When a caregiver would otherwise pull",
                "paragraphs": [
                    "Pulling a person up by the hands loads the sternum. An Arjo Sara sit-to-stand lift raises you while you hold handles at a height that does not turn into a pull from the floor. The Sara Stedy steadies a shorter stand when you can take weight through your legs and only need balance. Tell us if you are lightheaded when you stand. That changes how we place the chair and whether a helper should be present for the first days.",
                    "We deliver in Washington, DC, Maryland, and Virginia, including homes people return to after surgery at regional heart programs. Same-day and next-day delivery are available before discharge. There is no deposit.",
                ],
            },
            {
                "h2": "What to have ready",
                "paragraphs": [
                    "Text 202-525-6184 with the surgery date and whether you will be on the main floor. Two or more items are 10 percent off. Rentals of four weeks or longer are discounted. A rental may qualify for HSA or FSA reimbursement when medically necessary. Your plan administrator decides.",
                    "Move the recovery spot close to a bathroom. Stairs and a fresh sternum are a bad pair if you can avoid them for the first stretch.",
                ],
                "items": [
                    "A chair you can leave without pushing on the armrests",
                    "A bed that sits you up if nights are the hard part",
                    "A cough pillow within reach",
                    "Someone home the first times you stand, in case of dizziness",
                ],
            },
        ],
        "faqs": [
            {
                "q": "Why is a lift chair recommended after open-heart surgery?",
                "a": "Because standing from a normal chair is an arm push, and sternal precautions limit pushing, pulling, and lifting with the arms. The chair stands you up while the breastbone heals. Your surgeon still sets the rules and the timeline.",
            },
            {
                "q": "Do I need a hospital bed after bypass surgery?",
                "a": "Consider one if you cannot sit up in your own bed without using your arms or without help. Many people do well with a lift chair for the day and their own bed if they have a safe way in and out.",
            },
            {
                "q": "Can my spouse pull me up instead?",
                "a": "Pulling on your hands or under your arms loads the sternum. A sit-to-stand lift is the safer way to help if you cannot stand with the chair alone.",
            },
            {
                "q": "Do you deliver heart-surgery recovery equipment in the DMV?",
                "a": "Yes. Lift chairs, hospital beds, and patient lifts are delivered to homes in Washington, DC, Maryland, and Virginia.",
            },
        ],
    },
    {
        "slug": "abdominal-surgery-recovery-dmv",
        "link": "Abdominal surgery recovery in the DMV",
        "hook": "After abdominal surgery, a sit-up out of bed and a shove off the couch both pull on the incision.",
        "title": "Abdominal surgery recovery in DC, Maryland, and Virginia",
        "description": "After abdominal surgery, sitting up from a low couch uses the incision. A lift chair and hospital bed make home recovery easier in the DMV.",
        "h1": "Abdominal surgery recovery at home in Washington, DC, Maryland, and Virginia",
        "related": ["hernia-surgery-recovery-dmv", "hysterectomy-recovery-dmv", "bariatric-surgery-recovery-dmv"],
        "sections": [
            {
                "h2": "Getting abdominal surgery soon?",
                "paragraphs": [
                    "Getting abdominal surgery soon? Patients getting a colectomy, a bowel resection, ostomy surgery, an open gallbladder surgery, or a laparotomy should consider a lift chair and a bed that sits them up. The abdominal wall is the muscle you use to rise from flat and to climb out of a low seat. After surgery, that muscle is the incision.",
                    "Abdominal surgery recovery in the DMV may follow a large open procedure or a smaller laparoscopic one that still leaves you sore and slow. Either way, the couch is a trap. You sink in, then you brace, hold your breath, and pull. Splinting the incision with a pillow helps. Not having to do the sit-up helps more.",
                ],
            },
            {
                "h2": "Sit up without a crunch",
                "paragraphs": [
                    "An electronic hospital bed raises the head and the knees so you are not sliding and not doing a crunch. From there you swing your legs over and stand. The height adjusts so the edge meets a chair or a wheelchair instead of a drop.",
                    "By day, a lift recliner brings you from a supported sit to your feet. Hold the pillow to the incision as you rise if that is what you were shown. Let the chair, not your abdomen, supply the force. Keep walks short and frequent if that is the plan, and use the chair between them rather than a soft sofa.",
                ],
            },
            {
                "h2": "Ostomy, drains, and help with transfers",
                "paragraphs": [
                    "If you have a new ostomy or drains, you want a seat you can leave in a controlled way, not a lurch. Tell us about the bag and the side it is on so the chair and the table are not pressing on it. A caregiver who is lifting you should use an Arjo Sara sit-to-stand lift instead of pulling under your arms. The Sara Stedy fits when you can stand and need a frame for the few steps from bed to chair.",
                    "We set equipment up in Washington, DC, Maryland, and Virginia, including before you come home. There is no deposit. The chair and the bed together are 10 percent off.",
                ],
            },
            {
                "h2": "Text before the surgery date",
                "paragraphs": [
                    "Text 202-525-6184 with the procedure and the date. Same-day and next-day delivery are available. Rentals of four weeks or longer are discounted. A rental may qualify for HSA or FSA reimbursement when medically necessary. Your plan administrator decides.",
                    "Clear a path on one floor if you can. Stairs plus a fresh abdominal incision are worth avoiding for the first days.",
                ],
                "items": [
                    "A pillow to splint the incision when you stand or cough",
                    "Bed controls that sit you up without a crunch",
                    "Chair close to the bathroom",
                    "Supplies at table height, not in a low cabinet",
                ],
            },
        ],
        "faqs": [
            {
                "q": "Is a lift chair useful after laparoscopic abdominal surgery?",
                "a": "It can be, for the days when standing from a low seat still hurts, even if the incisions are small. If you are already getting up easily from your own chairs, you may not need one.",
            },
            {
                "q": "What helps more after a large open surgery, the chair or the bed?",
                "a": "Often both. The bed gets you to sitting at night. The lift chair is where you spend the daytime. Together they cover the two places people get stuck.",
            },
            {
                "q": "Can I rent equipment if I have a new ostomy?",
                "a": "Yes. Tell us which side the appliance is on so we place the chair and table without pressing on it.",
            },
            {
                "q": "Do you deliver abdominal recovery equipment in the DMV?",
                "a": "Yes. Lift chairs, hospital beds, and sit-to-stand lifts are delivered in Washington, DC, Maryland, and Virginia.",
            },
        ],
    },
    {
        "slug": "hysterectomy-recovery-dmv",
        "link": "Hysterectomy recovery in the DMV",
        "hook": "After a hysterectomy, hauling yourself out of a sofa strains a sore abdomen and pelvis. A lift chair does that work.",
        "title": "Hysterectomy recovery in DC, Maryland, and Virginia",
        "description": "Getting up after a hysterectomy should not mean hauling yourself out of a sofa. Lift chairs delivered for recovery in DC, Maryland, and Virginia.",
        "h1": "Hysterectomy recovery at home in Washington, DC, Maryland, and Virginia",
        "related": ["abdominal-surgery-recovery-dmv", "c-section-recovery-dmv", "hernia-surgery-recovery-dmv"],
        "sections": [
            {
                "h2": "Getting a hysterectomy soon?",
                "paragraphs": [
                    "Getting a hysterectomy soon? Patients getting an abdominal, vaginal, laparoscopic, or robotic hysterectomy should consider a lift chair for the first weeks at home. Standing up from a low couch uses the abdomen and the pelvic floor at the same time. Both are sore, and you may have been told not to strain.",
                    "Hysterectomy recovery in the DMV is often a short hospital stay and a longer stretch of moving carefully at home. Gas pain, fatigue, and a lifting limit are common. The chair does not speed healing. It removes the hardest part of leaving a seat so the walks you are encouraged to take actually happen.",
                ],
            },
            {
                "h2": "A higher start, and no shove",
                "paragraphs": [
                    "A medical-grade lift recliner brings you from sitting to a near-stand. You step away instead of rocking for momentum. Rocking is the strain people feel low in the pelvis. Keep the chair close to a bathroom so the trip is short, especially if getting there quickly matters in the first days.",
                    "If nights in your own bed mean a painful sit-up, an electronic hospital bed raises the head and knees and then lowers for a safer stand. Many people only need the chair. Take the bed if the bed is where you are getting stuck. The two together are 10 percent off.",
                ],
            },
            {
                "h2": "Help without pulling",
                "paragraphs": [
                    "A partner should not yank you forward by the hands. If you need that much help, an Arjo Sara sit-to-stand lift is the right tool, and the Sara Stedy covers shorter stands you can share. Most hysterectomy recoveries do not need a patient lift. It is there when dizziness, weakness, or a larger abdominal incision makes transfers unsafe.",
                    "We deliver across Washington, DC, Maryland, and Virginia, including before surgery. There is no deposit. Text 202-525-6184 and tell us the date and whether the hysterectomy is abdominal or minimally invasive, so we know how much help with standing you are expecting.",
                ],
            },
            {
                "h2": "A simple setup",
                "paragraphs": [
                    "Same-day and next-day delivery cover the region. Rentals of four weeks or longer are discounted. A rental may qualify for HSA or FSA reimbursement when medically necessary. Your plan administrator decides.",
                    "Stay on one floor if the bedroom is up a flight and your surgeon has limited lifting and straining. The chair can be the daytime spot on the floor with the kitchen and the bathroom.",
                ],
                "items": [
                    "Chair close to the bathroom",
                    "Pillow for the abdomen when standing or coughing",
                    "Water and medication at your side, not in another room",
                    "A plan for who is home the first day you are discharged",
                ],
            },
        ],
        "faqs": [
            {
                "q": "Do I need a lift chair after a laparoscopic hysterectomy?",
                "a": "Only if your own chairs are hard to get out of. Many people are sore for a short time and do fine. If the sofa is low and standing makes you brace and hold your breath, a lift chair is worth it for those weeks.",
            },
            {
                "q": "Is a recliner safe after hysterectomy?",
                "a": "A lift recliner that you can leave without straining is a reasonable daytime seat. Follow your lifting and activity limits. The chair does not replace the walks your surgeon wants.",
            },
            {
                "q": "How long do people usually keep it?",
                "a": "Often a few weeks. Send it back when you are standing from your own furniture without a struggle. Longer rentals are discounted after four weeks.",
            },
            {
                "q": "Do you deliver hysterectomy recovery chairs in the DMV?",
                "a": "Yes. We deliver lift chairs, hospital beds, and patient lifts in Washington, DC, Maryland, and Virginia.",
            },
        ],
    },
    {
        "slug": "bariatric-surgery-recovery-dmv",
        "link": "Bariatric surgery recovery in the DMV",
        "hook": "After weight-loss surgery, a low soft seat is hard to leave and easy to sink into. A firmer lift chair stands you up.",
        "title": "Bariatric surgery recovery in DC, Maryland, and Virginia",
        "description": "After bariatric surgery, a low soft seat is hard to leave. Ask about a wider lift chair. We deliver in Washington, DC, Maryland, and Virginia.",
        "h1": "Bariatric surgery recovery at home in Washington, DC, Maryland, and Virginia",
        "related": ["abdominal-surgery-recovery-dmv", "hernia-surgery-recovery-dmv", "knee-replacement-recovery-dmv"],
        "sections": [
            {
                "h2": "Getting bariatric surgery soon?",
                "paragraphs": [
                    "Getting bariatric surgery soon? Patients getting a gastric sleeve, a gastric bypass, or a duodenal switch should consider a lift chair that actually fits. Abdominal incisions make a sit-up painful, and a soft, low couch lets you sink to a depth that is hard to leave even on a good day. After surgery, that sink is worse.",
                    "Bariatric surgery recovery in the DMV still happens at home, often quickly. The house needs a firm seat, a way to stand without grabbing a relative, and a clear path. Tell us about width. We rent wider medical-grade lift chairs, including extra-wide models, when a standard seat will not do.",
                ],
            },
            {
                "h2": "Fit the chair to the person and the room",
                "paragraphs": [
                    "A chair that is too narrow is not a recovery plan. When you text, tell us the doorway widths, the room you have in mind, and the fit you need. We would rather place the right chair once than swap it after you are home sore. The lift brings you forward to stand so you are not rocking for momentum against a fresh incision.",
                    "Hold a pillow to the abdomen as you rise if that feels better. Keep drinks on a table beside you. Bending to the floor for a water bottle is an unnecessary pull on the incisions.",
                ],
            },
            {
                "h2": "Bed height and help with standing",
                "paragraphs": [
                    "If your current bed is low or very soft, standing from the edge can fail. An electronic hospital bed is firmer, and the height is adjustable so your feet are flat before you stand. Say so if you need a wider sleep surface and we will tell you what we can bring.",
                    "If a family member has been the one pulling you up, stop planning on that after surgery. An Arjo Sara sit-to-stand lift or a Sara Stedy gives them a tool instead of a back injury. Tell us how transfers work today so the lift matches the person, not a guess. There is no deposit, and two or more items are 10 percent off.",
                ],
            },
            {
                "h2": "Delivery across the region",
                "paragraphs": [
                    "We deliver to homes in Washington, DC, Baltimore, Fairfax, Prince George’s County, Montgomery County, and the rest of Maryland and Virginia. Same-day and next-day delivery include the day before surgery. Text 202-525-6184.",
                    "Rentals of four weeks or longer are discounted. A rental may qualify for HSA or FSA reimbursement when medically necessary. Your plan administrator decides.",
                ],
                "items": [
                    "A chair wide enough to sit and stand from comfortably",
                    "Doorways measured before delivery day",
                    "A table at your side for fluids",
                    "Help available for the first stands if dizziness is likely",
                ],
            },
        ],
        "faqs": [
            {
                "q": "Do you have a lift chair that fits a larger person?",
                "a": "We rent wider medical-grade lift chairs, including extra-wide models. Tell us the fit you need and the doorway width so we bring a chair that can get into the room and do the job.",
            },
            {
                "q": "Is a recliner a bad idea right after gastric bypass or a sleeve?",
                "a": "A soft recliner you must climb out of is a bad idea. A firm lift chair that stands you up is a different piece of equipment. Follow your program’s walking plan. The chair is where you rest between walks.",
            },
            {
                "q": "What if I cannot stand even with a lift chair?",
                "a": "Then a sit-to-stand lift is the conversation, not a bigger push from the family. Tell us that in your first text.",
            },
            {
                "q": "Do you deliver bariatric recovery equipment in the DMV?",
                "a": "Yes. Lift chairs, hospital beds, and patient lifts are delivered in Washington, DC, Maryland, and Virginia.",
            },
        ],
    },
    {
        "slug": "prostate-surgery-recovery-dmv",
        "link": "Prostate surgery recovery in the DMV",
        "hook": "After prostate surgery, standing from a low seat strains a sore abdomen. A lift chair brings you up without that brace.",
        "title": "Prostate surgery recovery in DC, Maryland, and Virginia",
        "description": "After prostate surgery, standing from a low seat strains a sore abdomen. Lift chairs and hospital beds for recovery at home in the DMV.",
        "h1": "Prostate surgery recovery at home in Washington, DC, Maryland, and Virginia",
        "related": ["abdominal-surgery-recovery-dmv", "hernia-surgery-recovery-dmv", "hip-replacement-recovery-dmv"],
        "sections": [
            {
                "h2": "Getting prostate surgery soon?",
                "paragraphs": [
                    "Getting prostate surgery soon? Patients getting a radical prostatectomy, including robotic prostatectomy, should consider a lift chair for the first stretch at home. The incisions are on the abdomen. Standing from a deep seat means bracing the belly and sometimes the pelvic floor. You may also be moving carefully because of a catheter for a short time.",
                    "Prostate surgery recovery in the DMV is usually a short admission and a longer list of things to avoid: heavy lifting, straining, and long car rides. A chair that stands you up removes one strain from every trip to the bathroom, which is not a small thing in the first week.",
                ],
            },
            {
                "h2": "Short walks, easy stands",
                "paragraphs": [
                    "Walking is part of recovery. The enemy is the low sofa you fall into between walks and then cannot leave without a grunt. A lift recliner holds you supported and brings you to your feet so the walk is the effort, not the exit from the cushion.",
                    "Keep the path to the bathroom short and lit. If a catheter is still in place when you come home, you want a controlled stand, not a rush and a twist. Put what you need on a side table. Bending to the floor pulls on the abdomen.",
                ],
            },
            {
                "h2": "Nighttime and extra help",
                "paragraphs": [
                    "If getting out of a flat bed is the painful part, an electronic hospital bed sits you up and lowers so your feet are on the floor. Most people start with the chair. Add the bed if nights are failing. Together they are 10 percent off.",
                    "A patient lift is uncommon after prostate surgery unless you were already unsteady on your feet. If a caregiver is lifting you, say so. The Arjo Sara and the Sara Stedy are available, and we would rather place one than have someone hurt their back. We deliver in Washington, DC, Maryland, and Virginia. There is no deposit.",
                ],
            },
            {
                "h2": "Book it with the surgery date",
                "paragraphs": [
                    "Text 202-525-6184. Same-day and next-day delivery include the day before you go in, which is the easy day to set the room up. Four weeks or longer is discounted.",
                    "A rental may qualify for HSA or FSA reimbursement when medically necessary. Your plan administrator decides, and we can provide an itemized receipt.",
                ],
                "items": [
                    "Chair within a short walk of the bathroom",
                    "Night light and a clear floor",
                    "Supplies at table height",
                    "A pillow for the abdomen when you cough or stand",
                ],
            },
        ],
        "faqs": [
            {
                "q": "Do I need recovery equipment after robotic prostate surgery?",
                "a": "Not everyone does. You need it if your chairs are low and standing makes you strain, or if getting out of bed is already failing. A lift chair for a few weeks is enough for many men.",
            },
            {
                "q": "Can I sit in a recliner with a catheter?",
                "a": "Yes, if you can stand back up in a controlled way and the tubing is not kinked or pulled. The lift feature is what makes the recliner practical. Follow the catheter instructions you were sent home with.",
            },
            {
                "q": "How soon can it be delivered?",
                "a": "Same day and next day across the DMV, including before surgery so the house is ready.",
            },
            {
                "q": "Where do you deliver prostate recovery equipment?",
                "a": "To homes in Washington, DC, Maryland, and Virginia.",
            },
        ],
    },
    {
        "slug": "lung-surgery-recovery-dmv",
        "link": "Lung surgery recovery in the DMV",
        "hook": "After lung surgery, breathing is easier with your head up, and pushing yourself out of a chair hurts the chest.",
        "title": "Lung surgery recovery in DC, Maryland, and Virginia",
        "description": "After lung surgery, breathing is easier with your head raised. Hospital beds and lift chairs delivered in DC, Maryland, and Virginia.",
        "h1": "Lung surgery recovery at home in Washington, DC, Maryland, and Virginia",
        "related": ["heart-surgery-recovery-dmv", "back-surgery-recovery-dmv", "shoulder-surgery-recovery-dmv"],
        "sections": [
            {
                "h2": "Getting lung surgery soon?",
                "paragraphs": [
                    "Getting lung surgery soon? Patients getting a lobectomy, a wedge resection, VATS, or a thoracotomy should consider a hospital bed and a lift chair. Lying flat makes breathing feel harder. Pushing up to sitting uses the chest wall that was just operated on. Home needs a surface that holds you up and lets you out.",
                    "Lung surgery recovery in the DMV often includes a chest tube in the hospital and a very sore side once you are home. You will be asked to walk and to cough so the lung stays open. Both are more likely if getting upright is not a fight with the mattress.",
                ],
            },
            {
                "h2": "Head elevated, without a pile of pillows",
                "paragraphs": [
                    "An electronic hospital bed keeps the head and the knees where you set them. Pillows slide, and at night you end up flat, then you struggle to rebuild the stack with a sore chest. The bed also raises so a caregiver is not bending to the floor to help you, and it lowers so your feet reach the ground before you stand.",
                    "A lift chair is the daytime version. You rest reclined, which many people prefer to lying flat, and the chair stands you up when it is time to walk. You are not pressing a painful ribcage into an armrest to boost yourself. A small table holds water, the incentive spirometer if you were given one, and tissues.",
                ],
            },
            {
                "h2": "Help that does not compress the chest",
                "paragraphs": [
                    "Caregivers should not hug you under the arms and haul. That squeezes the side that hurts and is how helpers get hurt too. If you cannot stand with the chair, an Arjo Sara sit-to-stand lift raises you by the legs and handles. The Sara Stedy is the lighter standing aid when you can take weight and need steadiness for a short move.",
                    "We deliver the bed, the chair, or both in Washington, DC, Maryland, and Virginia. Both together are 10 percent off. There is no deposit. Text 202-525-6184 and mention lung surgery so we plan for head elevation from the start.",
                ],
            },
            {
                "h2": "Ready before discharge",
                "paragraphs": [
                    "Same-day and next-day delivery include the day before you go in. Stairs are worth talking about. A main-floor setup is easier while breathing is still the work of the day. Four weeks or longer is discounted.",
                    "A rental may qualify for HSA or FSA reimbursement when medically necessary. Your plan administrator decides.",
                ],
                "items": [
                    "Head of the bed up for rest and sleep",
                    "Chair you can leave without pushing through the chest",
                    "Water and a way to cough supported, within reach",
                    "A short, clear walking loop in the house",
                ],
            },
        ],
        "faqs": [
            {
                "q": "Is a hospital bed or a lift chair more useful after lung surgery?",
                "a": "The bed is often the priority because breathing and sleep want the head up all night. The lift chair matters if you will spend the day reclined and need a safe way to stand. Many families rent both.",
            },
            {
                "q": "Can I sleep flat after a lobectomy?",
                "a": "Follow your surgeon. A lot of people breathe more comfortably with the head raised for a while. A hospital bed holds that position. It does not replace the walking and coughing you were taught.",
            },
            {
                "q": "What if I am short of breath when I stand?",
                "a": "Tell your surgical team. For the equipment, sit the chair fully up, pause, then stand, and have someone with you. A sit-to-stand lift is appropriate if standing is not safe to do by bracing.",
            },
            {
                "q": "Do you deliver lung-surgery equipment in the DMV?",
                "a": "Yes. Hospital beds, lift chairs, and patient lifts are delivered in Washington, DC, Maryland, and Virginia.",
            },
        ],
    },
    {
        "slug": "foot-and-ankle-surgery-recovery-dmv",
        "link": "Foot and ankle surgery recovery in the DMV",
        "hook": "After foot or ankle surgery, hopping out of a couch is how people fall. A lift chair stands you onto the other leg.",
        "title": "Foot and ankle surgery recovery in DC, Maryland, and Virginia",
        "description": "After foot or ankle surgery, hopping out of a couch is unsafe. A lift chair helps you stand on the other leg. Delivery across the DMV.",
        "h1": "Foot and ankle surgery recovery at home in Washington, DC, Maryland, and Virginia",
        "related": ["knee-replacement-recovery-dmv", "hip-replacement-recovery-dmv", "amputation-recovery-dmv"],
        "sections": [
            {
                "h2": "Getting foot or ankle surgery soon?",
                "paragraphs": [
                    "Getting foot or ankle surgery soon? Patients getting ankle fracture repair, ankle fusion, Achilles repair, or another procedure that keeps weight off the foot should consider a lift chair. You will stand on one leg, often onto a knee scooter or crutches. Doing that from the bottom of a sofa is a hop with no plan. People miss, and the surgical foot hits the floor.",
                    "Foot and ankle surgery recovery in the DMV also means elevation. Swelling is the daily battle. A recliner raises the leg while you are stuck in the house, and the lift feature is what lets you leave that spot for the bathroom without a scramble.",
                ],
            },
            {
                "h2": "Stand onto the good leg",
                "paragraphs": [
                    "A medical-grade lift chair brings you high enough that the good foot can take your weight under you, not out in front in a lunge. Have the scooter or crutches in place before the chair moves. Let it finish. Then go. Rushing the last second is how the surgical foot gets used as a brake.",
                    "Ask your surgeon how they want the leg elevated. The chair can hold the leg up for rest. It should not twist the ankle to make it fit. A pillow under the calf, if you were told that is acceptable, keeps pressure off the heel.",
                ],
            },
            {
                "h2": "The bed, the bathroom, and tight rooms",
                "paragraphs": [
                    "A low bed has the same problem as a low couch: you stand by pitching forward onto one foot. An electronic hospital bed sets the height and sits you up first. It is most useful if the bedroom is where you will be at night and the path is narrow. By day, many people live in the lift chair on the floor with the bathroom.",
                    "If you cannot stand on the remaining leg safely, a caregiver plus an Arjo Sara or a Sara Stedy is safer than a family lift under the arms. Tell us about stairs. A lot of foot recoveries move to the living room for weeks because the bedroom is a flight up. We deliver in Washington, DC, Maryland, and Virginia. There is no deposit.",
                ],
            },
            {
                "h2": "Set it up before the nerve block wears off",
                "paragraphs": [
                    "The chair should be in the house before you get home, not that evening. Same-day and next-day delivery cover Fairfax, Rockville, Alexandria, Arlington, and the wider DMV. Text 202-525-6184. Two or more items are 10 percent off. Four weeks or longer is discounted.",
                    "A rental may qualify for HSA or FSA reimbursement when medically necessary. Your plan administrator decides.",
                ],
                "items": [
                    "Scooter or crutches staged at the chair before you stand",
                    "Leg elevated the way your surgeon described",
                    "A clear turn radius for the scooter to the bathroom",
                    "Night light, because one-leg stands in the dark go badly",
                ],
            },
        ],
        "faqs": [
            {
                "q": "Can a lift chair keep my foot elevated after ankle surgery?",
                "a": "Yes. Recline and support the leg the way your surgeon or therapist showed you. The lift is there so elevation does not trap you in the chair.",
            },
            {
                "q": "I was told not to put any weight on the foot. Is a recliner safe?",
                "a": "It is safe if you can leave it onto the other leg without touching the surgical foot down. Practice with someone home. If you cannot, use a patient lift instead of hoping.",
            },
            {
                "q": "Do I need a hospital bed for a broken ankle?",
                "a": "Only if the bed is low, soft, or far from a safe stand. The lift chair solves the daytime problem for most people.",
            },
            {
                "q": "Do you deliver foot and ankle recovery chairs in the DMV?",
                "a": "Yes. Lift chairs, hospital beds, and standing aids are delivered in Washington, DC, Maryland, and Virginia.",
            },
        ],
    },
    {
        "slug": "hip-fracture-recovery-dmv",
        "link": "Hip fracture recovery in the DMV",
        "hook": "Coming home after a hip fracture means weakness and fall risk. A lift chair, a bed at the right height, and sometimes a patient lift belong in the house first.",
        "title": "Hip fracture recovery in DC, Maryland, and Virginia",
        "description": "Coming home after a hip fracture means fall risk and a hard time standing. Lift chairs, beds, and patient lifts in DC, Maryland, and Virginia.",
        "h1": "Hip fracture recovery at home in Washington, DC, Maryland, and Virginia",
        "related": ["hip-replacement-recovery-dmv", "knee-replacement-recovery-dmv", "back-surgery-recovery-dmv"],
        "sections": [
            {
                "h2": "Coming home after a hip fracture?",
                "paragraphs": [
                    "Coming home after a hip fracture? Families should consider a lift chair, a hospital bed, and often a patient lift before discharge, not after the first near-fall. Repair may have been pins, a partial replacement, or a total hip replacement. The person is usually older, weaker than they were a week ago, and allowed only partial weight on the leg.",
                    "Hip fracture recovery in the DMV often runs through a hospital and a rehab stay, then a house with the same low bed and soft chairs as before the fall. That furniture is how the next fall happens. Change the seat and the bed height before the ride home.",
                ],
            },
            {
                "h2": "A chair that does not start from the floor",
                "paragraphs": [
                    "A lift recliner is higher, firmer, and it stands the person up most of the way. The walker has to be in position first. Someone should be beside them for the early tries, not pulling on the arms. If they cannot help with the stand, do not force the chair to be the whole answer.",
                    "That is when an Arjo Sara electronic sit-to-stand lift belongs in the room. It raises them while they hold the handles, and the caregiver guides instead of lifting. The Sara Stedy is the non-powered standing aid for shorter transfers when they can take some weight and need a frame. Tell us which one matches their strength. Guessing wrong is how caregivers get hurt.",
                ],
            },
            {
                "h2": "Bed height is a fall plan",
                "paragraphs": [
                    "An electronic hospital bed set at the right height lets them sit on the edge with both feet down before any stand. Too low is a drop. Too high is a slide. Rails, if you want them, are a handhold for turning, not a restraint. Line the bed up with the chair so the transfer is one step.",
                    "We deliver in Washington, DC, Maryland, and Virginia, including the day someone is discharged from rehab. There is no deposit. The bed and the chair together are 10 percent off. Text 202-525-6184 as soon as the discharge date is even a guess.",
                ],
            },
            {
                "h2": "What families set up",
                "paragraphs": [
                    "Rentals of four weeks or longer are discounted, which matters because hip fracture recovery is often longer than a simple joint replacement. A rental may qualify for HSA or FSA reimbursement when medically necessary. Your plan administrator decides.",
                    "Pick one floor. Bring the bathroom tools you were given. Remove rugs. The equipment cannot fix a cluttered path.",
                ],
                "items": [
                    "Chair and bed on the same floor as a bathroom",
                    "Walker in reach before any lift starts",
                    "A caregiver who knows the buttons, because we review them at delivery",
                    "Night light and a phone within reach",
                ],
            },
        ],
        "faqs": [
            {
                "q": "What should be in the house before someone comes home from a hip fracture?",
                "a": "At least a higher seat they can leave without a deep bend, and a bed at a height they can stand from. Add a sit-to-stand lift if a person, rather than a machine, would otherwise be lifting them.",
            },
            {
                "q": "Is a lift chair enough if they are very weak?",
                "a": "No. The chair helps someone who can take part in standing. If they cannot, rent a patient lift and still use a bed at the right height.",
            },
            {
                "q": "Can you deliver on discharge day?",
                "a": "Often yes. Same-day and next-day delivery cover the DMV. Text when the rehab unit first mentions a date, not when the car is in the driveway.",
            },
            {
                "q": "Where do you deliver hip fracture equipment?",
                "a": "Homes in Washington, DC, Maryland, and Virginia.",
            },
        ],
    },
    {
        "slug": "c-section-recovery-dmv",
        "link": "C-section recovery in the DMV",
        "hook": "After a C-section, every trip to the baby starts with standing up. A lift chair saves the abdomen from doing that job.",
        "title": "C-section recovery in DC, Maryland, and Virginia",
        "description": "After a C-section, every trip to the baby starts with standing up. A lift chair reduces that strain. Delivered in DC, Maryland, and Virginia.",
        "h1": "C-section recovery at home in Washington, DC, Maryland, and Virginia",
        "related": ["hysterectomy-recovery-dmv", "abdominal-surgery-recovery-dmv", "hernia-surgery-recovery-dmv"],
        "sections": [
            {
                "h2": "Getting a C-section soon?",
                "paragraphs": [
                    "Getting a C-section soon? A lift chair is worth considering because the first weeks at home are a series of stands: feeding, changing, the bathroom, the door. The incision is low on the abdomen. A soft couch asks you to brace that incision every time you get up, and you will get up more often than you did in the hospital.",
                    "C-section recovery in the DMV happens fast. Many people are home in a couple of days, with a newborn and furniture that was fine during pregnancy and is now too low. You do not need a house full of equipment. You need one seat you can leave without holding your breath.",
                ],
            },
            {
                "h2": "A seat near the baby, not a sinkhole",
                "paragraphs": [
                    "Put the lift chair where the night feedings will actually happen. The chair reclines enough to rest between feeds and rises when the baby cries again. You are not rocking out of a deep cushion at 2 a.m. with a healing abdomen. A small table on your stronger side holds water, a phone, and supplies so you are not twisting down to the floor.",
                    "If the bedroom sit-up is the part that hurts, an electronic hospital bed raises the head first. Many new parents skip the bed and only rent the chair, especially if they are resting in the living room near a bassinet. Rent both if nights and days are failing in different rooms. Two items are 10 percent off.",
                ],
            },
            {
                "h2": "Partners, stairs, and what not to do",
                "paragraphs": [
                    "A partner can hand you the baby and spot the stand. They should not pull you by the arms out of the couch. That yank lands on the incision. If standing is truly unsafe because of dizziness or weakness, tell us. A Sara Stedy or an Arjo Sara is available, though most C-section recoveries need the chair and a second adult, not a patient lift.",
                    "Stay off the stairs when you can. A main-floor corner with the chair, the bassinet, and a bathroom is a complete recovery spot. We deliver it in Washington, DC, Maryland, and Virginia before the due date or the scheduled surgery. There is no deposit.",
                ],
            },
            {
                "h2": "Have it waiting before the birth",
                "paragraphs": [
                    "Scheduled C-sections are easy to plan. Text 202-525-6184 with the date. If the birth moves faster than the plan, same-day and next-day delivery still cover the region. Four weeks or longer is discounted, which fits the lifting limits many people are given.",
                    "A rental may qualify for HSA or FSA reimbursement when medically necessary. Your plan administrator decides.",
                ],
                "items": [
                    "Chair on the same floor as the bassinet and a bathroom",
                    "Supplies at hand height",
                    "Someone to hand you the baby while the chair rises",
                    "A pillow for the incision when you cough or laugh",
                ],
            },
        ],
        "faqs": [
            {
                "q": "Is a recliner recommended after a C-section?",
                "a": "A lift recliner is useful because you can rest and still stand without bracing the incision. A deep couch recliner without a lift is harder to leave. Follow your obstetrician’s activity limits, including lifting.",
            },
            {
                "q": "Can I rent a lift chair before a scheduled C-section?",
                "a": "Yes. Delivery before the surgery date means the seat is ready when you get home with the baby.",
            },
            {
                "q": "Do I need a hospital bed too?",
                "a": "Only if getting out of bed is the painful part and you are sleeping there. A lot of families rent only the chair and set it up beside the bassinet.",
            },
            {
                "q": "Do you deliver C-section recovery chairs in the DMV?",
                "a": "Yes. We deliver in Washington, DC, Maryland, and Virginia.",
            },
        ],
    },
    {
        "slug": "hernia-surgery-recovery-dmv",
        "link": "Hernia surgery recovery in the DMV",
        "hook": "After hernia repair, you are told not to strain. Climbing out of a low chair is a strain. A lift chair removes it.",
        "title": "Hernia surgery recovery in DC, Maryland, and Virginia",
        "description": "After hernia surgery, you are told not to strain. Climbing out of a low chair is a strain. Lift chairs for recovery in the DMV.",
        "h1": "Hernia surgery recovery at home in Washington, DC, Maryland, and Virginia",
        "related": ["abdominal-surgery-recovery-dmv", "bariatric-surgery-recovery-dmv", "prostate-surgery-recovery-dmv"],
        "sections": [
            {
                "h2": "Getting hernia surgery soon?",
                "paragraphs": [
                    "Getting hernia surgery soon? Patients getting an inguinal, umbilical, ventral, or incisional hernia repair should consider a lift chair, especially after an open repair. You will be told not to lift and not to strain. Standing up from a low, soft seat is a strain. It is also something you do dozens of times a day.",
                    "Hernia surgery recovery in the DMV may be laparoscopic and fairly quick, or an open repair of a larger abdominal wall hernia that hurts to rise from for weeks. Match the equipment to that difference. A small repair and a house full of firm chairs may need nothing. A large open repair and a deep sofa need a plan.",
                ],
            },
            {
                "h2": "Stand without bracing",
                "paragraphs": [
                    "A lift recliner brings you up so the abdominal wall is not the engine. Support the site with a pillow or your hand as you were shown, then walk. The chair is the rest spot between those walks, not a place to spend the entire recovery. Your surgeon still wants you moving.",
                    "Coughing and sneezing pull on a fresh repair. Being stuck flat makes both worse. If your bed is the problem, an electronic hospital bed raises the head so you are not doing a sit-up to cough, then lowers so you can stand. Chair and bed together are 10 percent off.",
                ],
            },
            {
                "h2": "Larger repairs and previous abdominal surgery",
                "paragraphs": [
                    "Incisional and ventral hernias often follow earlier surgery, and the people having them may already struggle with chairs. Tell us if standing was hard before the operation. A wider lift chair is available. If a caregiver has to lift you, use an Arjo Sara sit-to-stand lift or a Sara Stedy instead of a family member’s back.",
                    "We deliver in Washington, DC, Maryland, and Virginia, including before the surgery date. There is no deposit. Text 202-525-6184 and say open or laparoscopic, and where the hernia is, so we know how cautious the stands need to be.",
                ],
            },
            {
                "h2": "A short list before surgery day",
                "paragraphs": [
                    "Same-day and next-day delivery cover the region. Four weeks or longer is discounted. A rental may qualify for HSA or FSA reimbursement when medically necessary. Your plan administrator decides.",
                    "Move anything you would have to bend for. The lifting limit applies to laundry baskets and pet food, not only to furniture.",
                ],
                "items": [
                    "A seat you can leave without holding your breath",
                    "Pillow to support the repair when you cough",
                    "Daily items moved off the floor and out of low cabinets",
                    "Help lined up for the ride home and the first night",
                ],
            },
        ],
        "faqs": [
            {
                "q": "Do I need a lift chair after laparoscopic hernia surgery?",
                "a": "Often no. Consider one if your sofas are very low or the repair is large enough that standing still makes you strain. An open abdominal wall repair is the clearer case for a lift chair.",
            },
            {
                "q": "Can straining to stand hurt a hernia repair?",
                "a": "Your surgeon limited straining and lifting for a reason. A lift chair reduces the strain of standing. It does not replace the lifting limit for everything else.",
            },
            {
                "q": "What if I already have trouble getting out of chairs?",
                "a": "Say that when you book. We can place a wider lift chair, and a patient lift if someone is currently pulling you up.",
            },
            {
                "q": "Do you deliver hernia recovery equipment in the DMV?",
                "a": "Yes. Lift chairs, hospital beds, and sit-to-stand lifts are delivered in Washington, DC, Maryland, and Virginia.",
            },
        ],
    },
    {
        "slug": "amputation-recovery-dmv",
        "link": "Amputation recovery in the DMV",
        "hook": "After a lower-limb amputation, standing from a low seat is unsafe. A lift chair, a bed at the right height, and a patient lift give the transfers a plan.",
        "title": "Amputation recovery in DC, Maryland, and Virginia",
        "description": "After a lower-limb amputation, standing from a low seat is unsafe. Lift chairs, hospital beds, and patient lifts delivered in DC, Maryland, and Virginia.",
        "h1": "Lower-limb amputation recovery at home in Washington, DC, Maryland, and Virginia",
        "related": ["foot-and-ankle-surgery-recovery-dmv", "knee-replacement-recovery-dmv", "hip-fracture-recovery-dmv"],
        "sections": [
            {
                "h2": "Coming home after an amputation?",
                "paragraphs": [
                    "Coming home after a below-knee or above-knee amputation? The house needs a transfer plan before discharge. Standing from a low couch onto one leg, or pivoting on a new residual limb before you have been taught, is how people fall. A lift chair, a hospital bed at a set height, and often a patient lift are the pieces families actually use.",
                    "Amputation recovery in the DMV may follow diabetes, vascular disease, trauma, or infection. The reason changes the medical care. It does not change the furniture problem. You will move between a bed, a chair, and a wheelchair many times a day. Those three heights should match.",
                ],
            },
            {
                "h2": "Heights that agree with each other",
                "paragraphs": [
                    "An electronic hospital bed raises and lowers so the edge lines up with the wheelchair. A lift recliner is the supported seat for the hours out of bed, and it brings you forward if you are allowed to stand on the remaining leg with a walker or crutches. Do that only the way the therapist showed you. The chair is not a reason to invent a new transfer.",
                    "If standing is not allowed yet, or is not safe, skip the idea that the person will push up. An Arjo Sara sit-to-stand lift is for people who can take some weight and hold the handles. If they cannot stand at all, tell us before we roll a standing aid into the house. We would rather talk it through than deliver the wrong tool. The Sara Stedy is only for shorter stands the person can participate in.",
                ],
            },
            {
                "h2": "The room, the wheelchair, and the caregiver",
                "paragraphs": [
                    "Leave room for the wheelchair to come alongside the bed and the chair. A tight bedroom causes more falls than a missing gadget. We look at that path at delivery and set the bed where the transfer stays straight. Caregivers learn the controls the same day. They should not be lifting under the arms.",
                    "We deliver in Washington, DC, Maryland, and Virginia, including the day someone leaves rehab. There is no deposit. Bed and chair together are 10 percent off. Text 202-525-6184 early. Limb loss recoveries are easier to equip before the ambulance or the family car arrives.",
                ],
            },
            {
                "h2": "Practical prep",
                "paragraphs": [
                    "Rentals of four weeks or longer are discounted. These recoveries are often measured in more than a few days, especially while swelling settles and therapy starts. A rental may qualify for HSA or FSA reimbursement when medically necessary. Your plan administrator decides.",
                    "One floor, rugs gone, bathroom path clear. The equipment supports the therapy plan. It does not replace it.",
                ],
                "items": [
                    "Bed height matched to the wheelchair",
                    "Chair for daytime that does not start from a sink into the cushion",
                    "A patient lift if standing is not safe",
                    "Space beside the bed for the wheelchair, not a nightstand in the way",
                ],
            },
        ],
        "faqs": [
            {
                "q": "What equipment helps most after a below-knee amputation?",
                "a": "A bed at wheelchair height, a supportive chair, and a clear transfer path. Add a lift chair if standing on the other leg is part of the plan, and a patient lift if it is not safe to stand.",
            },
            {
                "q": "Is a sit-to-stand lift appropriate right after amputation?",
                "a": "Only if the person can bear weight the way their therapist allows and can hold the handles. If they cannot stand, say that when you text so we do not bring a standing aid for a transfer that should not be a stand.",
            },
            {
                "q": "Can you set this up before rehab discharge?",
                "a": "Yes. Text when a date is first discussed. Same-day and next-day delivery cover homes in the DMV.",
            },
            {
                "q": "Where do you deliver amputation recovery equipment?",
                "a": "To homes in Washington, DC, Maryland, and Virginia.",
            },
        ],
    },
]


def page_shell(*, title: str, description: str, path: str, graph: list, h1: str, eyebrow: str, body: str) -> str:
    head = seo.head_block(
        title=f"{title} | District Medical Rentals",
        description=description,
        path=path,
        graph=graph,
    )
    return f"""<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
{head}
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,400&family=Sora:wght@500;600;700;800&display=swap"
      rel="stylesheet"
    />
    <link rel="icon" type="image/png" sizes="192x192" href="https://districtmedicalrentals.com/images/favicon-192.png" />
    <link rel="icon" href="https://districtmedicalrentals.com/favicon.ico" sizes="48x48" />
    <link rel="apple-touch-icon" href="https://districtmedicalrentals.com/apple-touch-icon.png" />
    <link rel="stylesheet" href="../styles.css?v=holiday-red" />
  </head>
  <body>
    <header class="site-header">
      <div class="holiday-banner" role="status">
        <p>
          <span class="holiday-banner-mark" aria-hidden="true">❄</span>
          Happy holidays. Our phone line is currently down.
          <a href="sms:+19173465309">Text</a>
          or
          <a href="tel:+19173465309">call</a>
          917-346-5309, or email
          <a href="mailto:info@districtmedicalrentals.com">info@districtmedicalrentals.com</a>
          for prompt info. We are still reachable during the holidays.
          <span class="holiday-banner-mark" aria-hidden="true">❄</span>
        </p>
      </div>
      <div class="header-inner">
        <a class="brand brand-with-logo" href="/">
          <img class="header-logo" src="../images/logo.webp" alt="" width="72" height="82" />
          <span>District Medical Rentals</span>
        </a>
        <nav class="nav" aria-label="Primary">
          <a href="/">Home</a>
          <a href="../about.html">About</a>
          <a href="../rates.html">Rates</a>
          <a href="../contact.html">Contact</a>
        </nav>
      </div>
    </header>

    <main id="main" class="page page-centered">
      <header class="page-header">
        <p class="eyebrow">{html.escape(eyebrow)}</p>
        <h1>{html.escape(h1)}</h1>
      </header>
{body}
    </main>

    <footer class="site-footer">
      <img class="footer-logo" src="../images/logo.webp" alt="District Medical Rentals logo" width="120" height="136" />
      <p class="footer-brand">District Medical Rentals LLC</p>
      <p>Medical-grade lift chairs, sit-to-stand lifts, and beds delivered in DC, Maryland, and Virginia.</p>
      <p><a href="/contact.html?item=lift-recliner">Text 202-525-6184</a></p>
      <p class="footer-mail"><a href="mailto:info@districtmedicalrentals.com">info@districtmedicalrentals.com</a> <a href="mailto:rentals@districtmedicalrentals.com">rentals@districtmedicalrentals.com</a></p>
      <nav class="footer-nav" aria-label="Footer">
        <a href="/">Home</a>
        <a href="../about.html">About</a>
        <a href="../rates.html">Rates</a>
        <a href="../contact.html">Contact</a>
        <a href="../locations.html">Locations</a>
        <a href="../hsa-fsa.html">HSA/FSA</a>
        <a href="../surgery-recovery.html">Surgery recovery</a>
        <a href="../privacy.html">Privacy Policy</a>
      </nav>
    </footer>
    <a class="sticky-call" href="../contact.html">Book Now</a>
  </body>
</html>
"""


def guide_by_slug(slug: str) -> dict:
    for guide in GUIDES:
        if guide["slug"] == slug:
            return guide
    raise KeyError(slug)


def article_graph(guide: dict, path: str) -> list:
    return [
        seo.business_entity(),
        {
            "@type": "Article",
            "headline": guide["h1"],
            "description": guide["description"],
            "datePublished": TODAY,
            "dateModified": TODAY,
            "author": {"@id": seo.abs_url("#business")},
            "publisher": {"@id": seo.abs_url("#business")},
            "mainEntityOfPage": seo.abs_url(path),
            "image": seo.abs_url("images/og-image.jpg"),
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": item["q"],
                    "acceptedAnswer": {"@type": "Answer", "text": item["a"]},
                }
                for item in guide["faqs"]
            ],
        },
        seo.breadcrumb(
            [
                ("Home", ""),
                ("Surgery recovery", "surgery-recovery.html"),
                (guide["link"], path),
            ]
        ),
    ]


def render_guide(guide: dict) -> str:
    path = f"recovery/{guide['slug']}.html"
    parts = ["      <article class=\"article-body\">"]
    for section in guide["sections"]:
        parts.append(f"        <h2>{html.escape(section['h2'])}</h2>")
        for paragraph in section["paragraphs"]:
            parts.append(f"        <p>{html.escape(paragraph)}</p>")
        if section.get("items"):
            parts.append("        <ul>")
            for item in section["items"]:
                parts.append(f"          <li>{html.escape(item)}</li>")
            parts.append("        </ul>")
    parts.append("        <p>")
    parts.append(
        "          See <a href=\"../#lift-examples\">examples of the lift chairs and the Sara Stedy</a>, "
        "or <a href=\"../locations.html\">where we deliver in the DMV</a>."
    )
    parts.append("        </p>")
    parts.append("        <p class=\"article-note\">")
    parts.append(
        "          General information for home recovery, not medical advice. Follow the instructions "
        "from your surgeon or therapist. District Medical Rentals LLC delivers medical-grade lift "
        "recliners, sit-to-stand lifts, and electronic hospital beds in Washington, DC, Maryland, and Virginia."
    )
    parts.append("        </p>")
    parts.append("        <div class=\"article-links\">")
    parts.append("          <a class=\"btn btn-primary\" href=\"../contact.html\">Book Now</a>")
    parts.append("          <a class=\"btn btn-outline\" href=\"sms:+12025256184\">Text 202-525-6184</a>")
    parts.append("        </div>")
    parts.append("        <h2>Related recovery guides</h2>")
    parts.append("        <ul>")
    for slug in guide["related"]:
        other = guide_by_slug(slug)
        parts.append(
            f"          <li><a href=\"{html.escape(other['slug'])}.html\">{html.escape(other['link'])}</a></li>"
        )
    parts.append("          <li><a href=\"../surgery-recovery.html\">All surgery recovery guides</a></li>")
    parts.append("        </ul>")
    parts.append("      </article>")
    parts.append("      <section class=\"about-block\" aria-labelledby=\"faq-heading\">")
    parts.append("        <h2 id=\"faq-heading\">Questions people ask</h2>")
    parts.append("        <div class=\"faq-list\">")
    for item in guide["faqs"]:
        parts.append("          <details class=\"faq-item\">")
        parts.append(f"            <summary>{html.escape(item['q'])}</summary>")
        parts.append(f"            <p>{html.escape(item['a'])}</p>")
        parts.append("          </details>")
    parts.append("        </div>")
    parts.append("      </section>")
    body = "\n".join(parts)
    return page_shell(
        title=guide["title"],
        description=guide["description"],
        path=path,
        graph=article_graph(guide, path),
        h1=guide["h1"],
        eyebrow="Surgery recovery",
        body=body,
    )


def render_hub() -> str:
    path = "surgery-recovery.html"
    items = []
    for index, guide in enumerate(GUIDES, start=1):
        items.append(
            {
                "@type": "ListItem",
                "position": index,
                "name": guide["link"],
                "url": seo.abs_url(f"recovery/{guide['slug']}.html"),
            }
        )
    graph = [
        seo.business_entity(),
        {
            "@type": "CollectionPage",
            "name": "Surgery recovery guides",
            "description": (
                "Lift chair, patient lift, and hospital bed guides for mastectomy, joint replacement, "
                "back surgery, heart surgery, and other recoveries at home in Washington, DC, Maryland, and Virginia."
            ),
            "url": seo.abs_url(path),
            "mainEntity": {"@type": "ItemList", "itemListElement": items},
        },
        seo.breadcrumb([("Home", ""), ("Surgery recovery", path)]),
    ]
    cards = []
    for guide in GUIDES:
        cards.append(
            "          <a href=\"recovery/{slug}.html\">\n"
            "            <strong>{link}</strong>\n"
            "            <span>{hook}</span>\n"
            "          </a>".format(
                slug=html.escape(guide["slug"]),
                link=html.escape(guide["link"]),
                hook=html.escape(guide["hook"]),
            )
        )
    body = """      <article class="article-body">
        <p>
          Getting surgery soon in Washington, DC, Maryland, or Virginia? The hard part at home is
          usually the same: standing up from a bed or a couch that does not move. A medical-grade
          lift chair, a sit-to-stand lift, or an electronic hospital bed covers that job for the
          weeks you need it. These guides are organized by surgery so you can see what people
          actually set up after a mastectomy, hip or knee replacement, back or neck surgery,
          shoulder surgery, heart surgery, abdominal surgery, hysterectomy, C-section, hernia repair,
          bariatric surgery, prostate surgery, lung surgery, foot and ankle surgery, hip fracture,
          or lower-limb amputation.
        </p>
        <p>
          District Medical Rentals LLC delivers the equipment, sets it up, and picks it up when
          recovery moves on. There is no deposit. Two or more items are 10 percent off. Text <a href="sms:+12025256184">202-525-6184</a>, or start with the guide that matches
          the procedure. This is general information, not medical advice.
        </p>
      </article>
      <div class="guide-list">
{cards}
      </div>
      <div class="article-links">
        <a class="btn btn-primary" href="contact.html">Book Now</a>
        <a class="btn btn-outline" href="locations.html">Delivery areas</a>
      </div>""".format(cards="\n".join(cards))
    head = seo.head_block(
        title="Surgery recovery guides for the DMV | District Medical Rentals",
        description="Lift chair and patient lift guides for mastectomy, joint, back, heart, and other surgery recovery at home in Washington, DC, Maryland, and Virginia.",
        path=path,
        graph=graph,
    )
    return f"""<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
{head}
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,400&family=Sora:wght@500;600;700;800&display=swap"
      rel="stylesheet"
    />
    <link rel="icon" type="image/png" sizes="192x192" href="https://districtmedicalrentals.com/images/favicon-192.png" />
    <link rel="icon" href="https://districtmedicalrentals.com/favicon.ico" sizes="48x48" />
    <link rel="apple-touch-icon" href="https://districtmedicalrentals.com/apple-touch-icon.png" />
    <link rel="stylesheet" href="styles.css?v=holiday-red" />
  </head>
  <body>
    <header class="site-header">
      <div class="holiday-banner" role="status">
        <p>
          <span class="holiday-banner-mark" aria-hidden="true">❄</span>
          Happy holidays. Our phone line is currently down.
          <a href="sms:+19173465309">Text</a>
          or
          <a href="tel:+19173465309">call</a>
          917-346-5309, or email
          <a href="mailto:info@districtmedicalrentals.com">info@districtmedicalrentals.com</a>
          for prompt info. We are still reachable during the holidays.
          <span class="holiday-banner-mark" aria-hidden="true">❄</span>
        </p>
      </div>
      <div class="header-inner">
        <a class="brand brand-with-logo" href="/">
          <img class="header-logo" src="images/logo.webp" alt="" width="72" height="82" />
          <span>District Medical Rentals</span>
        </a>
        <nav class="nav" aria-label="Primary">
          <a href="/">Home</a>
          <a href="about.html">About</a>
          <a href="rates.html">Rates</a>
          <a href="contact.html">Contact</a>
        </nav>
      </div>
    </header>

    <main id="main" class="page page-centered">
      <header class="page-header">
        <p class="eyebrow">Home recovery</p>
        <h1>Lift chairs and patient lifts for surgery recovery in DC, Maryland, and Virginia</h1>
      </header>
{body}
    </main>

    <footer class="site-footer">
      <img class="footer-logo" src="images/logo.webp" alt="District Medical Rentals logo" width="120" height="136" />
      <p class="footer-brand">District Medical Rentals LLC</p>
      <p>Medical-grade lift chairs, sit-to-stand lifts, and beds delivered in DC, Maryland, and Virginia.</p>
      <p><a href="/contact.html?item=lift-recliner">Text 202-525-6184</a></p>
      <p class="footer-mail"><a href="mailto:info@districtmedicalrentals.com">info@districtmedicalrentals.com</a> <a href="mailto:rentals@districtmedicalrentals.com">rentals@districtmedicalrentals.com</a></p>
      <nav class="footer-nav" aria-label="Footer">
        <a href="/">Home</a>
        <a href="about.html">About</a>
        <a href="rates.html">Rates</a>
        <a href="contact.html">Contact</a>
        <a href="locations.html">Locations</a>
        <a href="hsa-fsa.html">HSA/FSA</a>
        <a href="surgery-recovery.html" aria-current="page">Surgery recovery</a>
        <a href="privacy.html">Privacy Policy</a>
      </nav>
    </footer>
    <a class="sticky-call" href="contact.html">Book Now</a>
  </body>
</html>
"""


def add_footer_links() -> int:
    changed = 0
    for path in ROOT.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        if "surgery-recovery.html" in text:
            continue
        depth = len(path.relative_to(ROOT).parts) - 1
        prefix = "../" * depth
        needle = f'<a href="{prefix}hsa-fsa.html">HSA/FSA</a>'
        if needle not in text:
            continue
        insert = needle + f'\n        <a href="{prefix}surgery-recovery.html">Surgery recovery</a>'
        path.write_text(text.replace(needle, insert, 1), encoding="utf-8")
        changed += 1
    return changed


def update_sitemap() -> None:
    sitemap = ROOT / "sitemap.xml"
    text = sitemap.read_text(encoding="utf-8")
    base = seo.base_url()
    paths = ["surgery-recovery.html"] + [f"recovery/{guide['slug']}.html" for guide in GUIDES]
    inserts = []
    for path in paths:
        loc = f"{base}/{path}"
        if loc in text:
            continue
        inserts.append(
            "  <url>\n"
            f"    <loc>{loc}</loc>\n"
            f"    <lastmod>{TODAY}</lastmod>\n"
            "  </url>\n"
        )
    if not inserts:
        return
    if "</urlset>" not in text:
        raise SystemExit("sitemap.xml is missing </urlset>")
    sitemap.write_text(text.replace("</urlset>", "".join(inserts) + "</urlset>", 1), encoding="utf-8")


def add_css() -> None:
    styles = ROOT / "styles.css"
    text = styles.read_text(encoding="utf-8")
    if CSS_MARKER in text:
        return
    text += """

/* surgery recovery guides */
.article-body h2 {
  margin: 2rem 0 0.7rem;
  font-family: var(--font-display);
  font-size: clamp(1.35rem, 2.4vw, 1.7rem);
  line-height: 1.2;
  color: var(--blue-dark);
  letter-spacing: -0.03em;
  font-weight: 800;
}

.article-body ul {
  margin: 0 0 1rem;
  padding-left: 1.2rem;
  color: var(--text-muted);
}

.article-body li {
  margin: 0 0 0.45rem;
}

.article-body li a {
  font-weight: 600;
}

.guide-list {
  width: 100%;
  max-width: 42rem;
  margin: 0 auto 1.5rem;
  text-align: left;
  display: grid;
  gap: 0.85rem;
}

.guide-list a {
  display: block;
  padding: 1rem 1.1rem;
  background: var(--white);
  border-radius: var(--radius);
  box-shadow: var(--shadow-sm);
  text-decoration: none;
}

.guide-list strong {
  display: block;
  color: var(--blue-dark);
  font-family: var(--font-display);
  font-size: 1.05rem;
  letter-spacing: -0.02em;
  margin-bottom: 0.25rem;
}

.guide-list span {
  color: var(--text-muted);
  font-size: 0.98rem;
}
"""
    styles.write_text(text, encoding="utf-8")


def main() -> None:
    RECOVERY.mkdir(exist_ok=True)
    for guide in GUIDES:
        target = RECOVERY / f"{guide['slug']}.html"
        target.write_text(render_guide(guide), encoding="utf-8")
    (ROOT / "surgery-recovery.html").write_text(render_hub(), encoding="utf-8")
    linked = add_footer_links()
    update_sitemap()
    add_css()
    print(f"Wrote {len(GUIDES)} surgery guides, the hub, and {linked} footer links.")


if __name__ == "__main__":
    main()
