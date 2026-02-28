# SNMP MIB module (CISCO-BBSM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-BBSM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:58 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoBbsmMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 358)
)
if mibBuilder.loadTexts:
    ciscoBbsmMIB.setRevisions(
        ("2004-04-03 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoBbsmMIB.setLastUpdated("200404030000Z")
if mibBuilder.loadTexts:
    ciscoBbsmMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoBbsmMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-bbsm@cisco.com")
if mibBuilder.loadTexts:
    ciscoBbsmMIB.setDescription("This mib is designed to send BBSM specific notifications. There are variables that contain detail data that are bind to a notification. The SNMP Manager that receives the notifications should look at the binding variables for further details of the notification data. BBSM stands for Building Broadband Service Manager. It is a software-based service platform that enables customers to create, market, and operate broadband access services, such as high-speed Internet access with plug-and-play, multiple authentication and billing options and Web-based management, reporting, and configuration.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoBbsmNotifications_ObjectIdentity = ObjectIdentity
ciscoBbsmNotifications = _CiscoBbsmNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 358, 0)
)
_CiscoBbsmMIBObjects_ObjectIdentity = ObjectIdentity
ciscoBbsmMIBObjects = _CiscoBbsmMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 358, 1)
)
_CiscoBbsmEventInfo_ObjectIdentity = ObjectIdentity
ciscoBbsmEventInfo = _CiscoBbsmEventInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 358, 1, 1)
)
_CbbsmEventDescription_Type = OctetString
_CbbsmEventDescription_Object = MibScalar
cbbsmEventDescription = _CbbsmEventDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 358, 1, 1, 1),
    _CbbsmEventDescription_Type()
)
cbbsmEventDescription.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cbbsmEventDescription.setStatus("current")
if mibBuilder.loadTexts:
    cbbsmEventDescription.setDescription("The cbbsmEventDescription binds with notification. It displays the description of an event that caused a notification to be sent. Examples of cbbsmEventDescription value would be 'Failed to connect to RADIUS server xx.yy.zz.aa' or 'Failed to connect to ICS server xx.yy.zz.aa'")
_CbbsmEventSource_Type = SnmpAdminString
_CbbsmEventSource_Object = MibScalar
cbbsmEventSource = _CbbsmEventSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 358, 1, 1, 2),
    _CbbsmEventSource_Type()
)
cbbsmEventSource.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cbbsmEventSource.setStatus("current")
if mibBuilder.loadTexts:
    cbbsmEventSource.setDescription("The cbbsmEventSource binds with a notification. It displays the source of an event that caused the notification to be sent. The cbbsmEventSource also binds with cbbsmEventDescription. Examples of cbbsmEventSource value would be 'BBSM_RADIUS' or 'BBSM_ICS' ")
_CbbsmEventID_Type = Unsigned32
_CbbsmEventID_Object = MibScalar
cbbsmEventID = _CbbsmEventID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 358, 1, 1, 3),
    _CbbsmEventID_Type()
)
cbbsmEventID.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cbbsmEventID.setStatus("current")
if mibBuilder.loadTexts:
    cbbsmEventID.setDescription("The cbbsmEventID binds with a notification. It displays event ID of an event that caused the notification to be sent. The cbbsmEventID also binds with cbbsmEventDescription. Examples of a cbbsmEventID would be 1, 2, ...")


class _CbbsmEventType_Type(Integer32):
    """Custom type cbbsmEventType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("error", 1),
          ("warning", 2),
          ("information", 3))
    )


_CbbsmEventType_Type.__name__ = "Integer32"
_CbbsmEventType_Object = MibScalar
cbbsmEventType = _CbbsmEventType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 358, 1, 1, 4),
    _CbbsmEventType_Type()
)
cbbsmEventType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cbbsmEventType.setStatus("current")
if mibBuilder.loadTexts:
    cbbsmEventType.setDescription("The cbbsmEventType binds with the notification. It displays the event type of an event that caused notification to be sent. The cbbsmEventType also binds with cbbsmEventDescription. error(1) : An Error event indicates a significant problem, such as loss of data or loss of functionality. warning(2): A Warning event is not necessarily significant, but may indicate a possible future problem. information(3): An Information event describes the successful operation of an application, driver, or service.")
_CbbsmEventTime_Type = DateAndTime
_CbbsmEventTime_Object = MibScalar
cbbsmEventTime = _CbbsmEventTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 358, 1, 1, 5),
    _CbbsmEventTime_Type()
)
cbbsmEventTime.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cbbsmEventTime.setStatus("current")
if mibBuilder.loadTexts:
    cbbsmEventTime.setDescription("The cbbsmEventTime binds with the notification. It is a date and time string that displays the time of the event that caused notification to be sent.")
_CiscoBbsmMIBConformance_ObjectIdentity = ObjectIdentity
ciscoBbsmMIBConformance = _CiscoBbsmMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 358, 2)
)
_CiscoBbsmMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoBbsmMIBCompliances = _CiscoBbsmMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 358, 2, 1)
)
_CiscoBbsmMIBGroups_ObjectIdentity = ObjectIdentity
ciscoBbsmMIBGroups = _CiscoBbsmMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 358, 2, 2)
)

# Managed Objects groups

ciscoBbsmMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 358, 2, 2, 1)
)
ciscoBbsmMIBGroup.setObjects(
      *(("CISCO-BBSM-MIB", "cbbsmEventDescription"),
        ("CISCO-BBSM-MIB", "cbbsmEventSource"),
        ("CISCO-BBSM-MIB", "cbbsmEventID"),
        ("CISCO-BBSM-MIB", "cbbsmEventType"),
        ("CISCO-BBSM-MIB", "cbbsmEventTime"))
)
if mibBuilder.loadTexts:
    ciscoBbsmMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBbsmMIBGroup.setDescription("A set of objects providing details of a event to a Cisco agent.")


# Notification objects

ciscoBbsmEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 358, 0, 1)
)
ciscoBbsmEvent.setObjects(
      *(("CISCO-BBSM-MIB", "cbbsmEventDescription"),
        ("CISCO-BBSM-MIB", "cbbsmEventSource"),
        ("CISCO-BBSM-MIB", "cbbsmEventID"),
        ("CISCO-BBSM-MIB", "cbbsmEventType"),
        ("CISCO-BBSM-MIB", "cbbsmEventTime"))
)
if mibBuilder.loadTexts:
    ciscoBbsmEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBbsmEvent.setDescription("Notification of a BBSM event. The details of the event is binded in variables listed. These variables are identical to the same event logged on the Microsoft Event Viewer. For example, if BBSM had problem connecting to RADIUS server and SNMP Service on BBSM is configured to send notifications, a notification of ciscoBbsmEvent will be sent and binded variables will have following values cbbsmEventDescription = 'Failed to connect to RADIUS server xx.yy.zz.aa' cbbsmEventSource = 'BBSM_RADIUS' cbbsmEventID = '1' cbbsmEventType = 2 ")


# Notifications groups

ciscoBbsmMIBNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 358, 2, 2, 2)
)
ciscoBbsmMIBNotificationGroup.setObjects(
    ("CISCO-BBSM-MIB", "ciscoBbsmEvent")
)
if mibBuilder.loadTexts:
    ciscoBbsmMIBNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBbsmMIBNotificationGroup.setDescription("Set of notifications implemented in this module.")


# Agent capabilities


# Module compliance

ciscoBbsmMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 358, 2, 1, 1)
)
ciscoBbsmMIBCompliance.setObjects(
      *(("CISCO-BBSM-MIB", "ciscoBbsmMIBGroup"),
        ("CISCO-BBSM-MIB", "ciscoBbsmMIBNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoBbsmMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBbsmMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco BBSM MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-BBSM-MIB",
    **{"ciscoBbsmMIB": ciscoBbsmMIB,
       "ciscoBbsmNotifications": ciscoBbsmNotifications,
       "ciscoBbsmEvent": ciscoBbsmEvent,
       "ciscoBbsmMIBObjects": ciscoBbsmMIBObjects,
       "ciscoBbsmEventInfo": ciscoBbsmEventInfo,
       "cbbsmEventDescription": cbbsmEventDescription,
       "cbbsmEventSource": cbbsmEventSource,
       "cbbsmEventID": cbbsmEventID,
       "cbbsmEventType": cbbsmEventType,
       "cbbsmEventTime": cbbsmEventTime,
       "ciscoBbsmMIBConformance": ciscoBbsmMIBConformance,
       "ciscoBbsmMIBCompliances": ciscoBbsmMIBCompliances,
       "ciscoBbsmMIBCompliance": ciscoBbsmMIBCompliance,
       "ciscoBbsmMIBGroups": ciscoBbsmMIBGroups,
       "ciscoBbsmMIBGroup": ciscoBbsmMIBGroup,
       "ciscoBbsmMIBNotificationGroup": ciscoBbsmMIBNotificationGroup}
)
