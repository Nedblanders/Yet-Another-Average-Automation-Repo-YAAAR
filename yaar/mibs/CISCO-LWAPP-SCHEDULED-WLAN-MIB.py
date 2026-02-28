# SNMP MIB module (CISCO-LWAPP-SCHEDULED-WLAN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-SCHEDULED-WLAN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:47:48 2026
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

(DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoCapwapScheduledWlanMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 864)
)
if mibBuilder.loadTexts:
    ciscoCapwapScheduledWlanMIB.setRevisions(
        ("2019-04-07 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCapwapScheduledWlanMIB.setLastUpdated("201904070000Z")
if mibBuilder.loadTexts:
    ciscoCapwapScheduledWlanMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoCapwapScheduledWlanMIB.setContactInfo("Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wnbu-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoCapwapScheduledWlanMIB.setDescription("This MIB is intended to be implemented on all those devices operating as Central Controllers (CC) that terminate the Light Weight Access Point Protocol tunnel from Cisco Light-weight LWAPP Access Points. This MIB helps to manage calendar profiles on the controller. The relationship between CC and the LWAPP APs can be depicted as follows: +......+ +......+ +......+ +......+ + + + + + + + + + CC + + CC + + CC + + CC + + + + + + + + + +......+ +......+ +......+ +......+ .. . . . .. . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + AP + + AP + + AP + + AP + + AP + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ . . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + MN + + MN + + MN + + MN + + MN + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ The LWAPP tunnel exists between the controller and the APs. The MNs communicate with the APs through the protocol defined by the 802.11 standard. LWAPP APs, upon bootup, discover and join one of the controllers and the controller pushes the configuration, that includes the WLAN parameters, to the LWAPP APs. The APs then encapsulate all the 802.11 frames from wireless clients inside LWAPP frames and forward the LWAPP frames to the controller. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. LWAPP APs encapsulate all the 802.11 frames in LWAPP frames and sends it to the controller to which it is logically connected to. Central Controller ( CC ) The central entity that terminates the LWAPP protocol tunnel from the LWAPP APs. Throughout this MIB, this entity also referred to as 'controller'. Light Weight Access Point Protocol ( LWAPP ) This is a generic protocol that defines the communication between the Access Points and the controllers. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. Calendar Profile Calendar profile enables controller to do specific action in time intervals. Calendar profile is provisioned with configuring start and end timer, recurrentce(daiy, weekly and monthly). Schedule WLAN and Denial of service features inherits calander profile functioanlity by configuring calendar profile information in policy profile and provide action as schedule WLAN or Denial of server in policy profile. On the expiration of start and end time, feature specifice functionality will be invoked. REFERENCE [1] Wireless LAN Medium Access Control ( MAC ) and Physical Layer ( PHY ) Specifications. [2] Draft-obara-capwap-lwapp-00.txt, IETF Light Weight Access Point Protocol [3] IEEE 802.11 - The original 1 Mbit/s and 2 Mbit/s, 2.4 GHz RF and IR standard.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoLwappScheduledWlanMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLwappScheduledWlanMIBNotifs = _CiscoLwappScheduledWlanMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 0)
)
_CiscoLwappScheduledWlanMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLwappScheduledWlanMIBObjects = _CiscoLwappScheduledWlanMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 1)
)
_CiscoLwappScheduledWlanConfig_ObjectIdentity = ObjectIdentity
ciscoLwappScheduledWlanConfig = _CiscoLwappScheduledWlanConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 1, 1)
)
_CLCalendarProfileConfigTable_Object = MibTable
cLCalendarProfileConfigTable = _CLCalendarProfileConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cLCalendarProfileConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLCalendarProfileConfigTable.setDescription("This table represent calendar profile definition which is provisioned with start and end timer configuration, recurrence information.")
_CLCalendarProfileConfigEntry_Object = MibTableRow
cLCalendarProfileConfigEntry = _CLCalendarProfileConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 1, 1, 1, 1)
)
cLCalendarProfileConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-SCHEDULED-WLAN-MIB", "cLCalendarProfileName"),
)
if mibBuilder.loadTexts:
    cLCalendarProfileConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLCalendarProfileConfigEntry.setDescription("Each entry in this table represents information about calendar profile.")


class _CLCalendarProfileName_Type(SnmpAdminString):
    """Custom type cLCalendarProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLCalendarProfileName_Type.__name__ = "SnmpAdminString"
_CLCalendarProfileName_Object = MibTableColumn
cLCalendarProfileName = _CLCalendarProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 1, 1, 1, 1, 1),
    _CLCalendarProfileName_Type()
)
cLCalendarProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLCalendarProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLCalendarProfileName.setDescription("This object specifies unique instance of calendar profile")
_CLCalendarProfileRowStatus_Type = RowStatus
_CLCalendarProfileRowStatus_Object = MibTableColumn
cLCalendarProfileRowStatus = _CLCalendarProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 1, 1, 1, 1, 2),
    _CLCalendarProfileRowStatus_Type()
)
cLCalendarProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLCalendarProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLCalendarProfileRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")


class _CLCalendarProfileStartTime_Type(SnmpAdminString):
    """Custom type cLCalendarProfileStartTime based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CLCalendarProfileStartTime_Type.__name__ = "SnmpAdminString"
_CLCalendarProfileStartTime_Object = MibTableColumn
cLCalendarProfileStartTime = _CLCalendarProfileStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 1, 1, 1, 1, 3),
    _CLCalendarProfileStartTime_Type()
)
cLCalendarProfileStartTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLCalendarProfileStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cLCalendarProfileStartTime.setDescription("This object specifies starting time of calendar profile. At the scheduled time, feature specific fuctionalities will be executed.")


class _CLCalendarProfileEndTime_Type(SnmpAdminString):
    """Custom type cLCalendarProfileEndTime based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CLCalendarProfileEndTime_Type.__name__ = "SnmpAdminString"
_CLCalendarProfileEndTime_Object = MibTableColumn
cLCalendarProfileEndTime = _CLCalendarProfileEndTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 1, 1, 1, 1, 4),
    _CLCalendarProfileEndTime_Type()
)
cLCalendarProfileEndTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLCalendarProfileEndTime.setStatus("current")
if mibBuilder.loadTexts:
    cLCalendarProfileEndTime.setDescription("This object specifies ending time of calendar profile. At the scheduled time, feature specific functionalities will be executed.")


class _CLCalendarProfileRecurrence_Type(Integer32):
    """Custom type cLCalendarProfileRecurrence based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("daily", 0),
          ("weekly", 1),
          ("monthly", 2))
    )


_CLCalendarProfileRecurrence_Type.__name__ = "Integer32"
_CLCalendarProfileRecurrence_Object = MibTableColumn
cLCalendarProfileRecurrence = _CLCalendarProfileRecurrence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 1, 1, 1, 1, 5),
    _CLCalendarProfileRecurrence_Type()
)
cLCalendarProfileRecurrence.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLCalendarProfileRecurrence.setStatus("current")
if mibBuilder.loadTexts:
    cLCalendarProfileRecurrence.setDescription("This object specifies recurrence of the calendar profile. daily - Feature specific functionality will be triggered daily on specified time. weekly - Feature specific funtionality will be triggered on specified time only on configured week days. monthly - Feature specific functionality will be triggered on specified time only on configured dates.")
_CLCalendarProfileWeeklyConfigTable_Object = MibTable
cLCalendarProfileWeeklyConfigTable = _CLCalendarProfileWeeklyConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cLCalendarProfileWeeklyConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLCalendarProfileWeeklyConfigTable.setDescription("This table specifies weekly calendar table which is provisioned with configuring multiple weekly days for recurrence weekly.")
_CLCalendarProfileWeeklyConfigEntry_Object = MibTableRow
cLCalendarProfileWeeklyConfigEntry = _CLCalendarProfileWeeklyConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 1, 1, 2, 1)
)
cLCalendarProfileWeeklyConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-SCHEDULED-WLAN-MIB", "cLCalendarProfileName"),
    (0, "CISCO-LWAPP-SCHEDULED-WLAN-MIB", "cLCalendarProfileWeeklyProfileDay"),
)
if mibBuilder.loadTexts:
    cLCalendarProfileWeeklyConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLCalendarProfileWeeklyConfigEntry.setDescription("Each entry in this table represents information about weekly calendar profile.")


class _CLCalendarProfileWeeklyProfileDay_Type(Integer32):
    """Custom type cLCalendarProfileWeeklyProfileDay based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("monday", 1),
          ("tuesday", 2),
          ("wednesday", 3),
          ("thursday", 4),
          ("friday", 5),
          ("saturday", 6),
          ("sunday", 7))
    )


_CLCalendarProfileWeeklyProfileDay_Type.__name__ = "Integer32"
_CLCalendarProfileWeeklyProfileDay_Object = MibTableColumn
cLCalendarProfileWeeklyProfileDay = _CLCalendarProfileWeeklyProfileDay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 1, 1, 2, 1, 1),
    _CLCalendarProfileWeeklyProfileDay_Type()
)
cLCalendarProfileWeeklyProfileDay.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLCalendarProfileWeeklyProfileDay.setStatus("current")
if mibBuilder.loadTexts:
    cLCalendarProfileWeeklyProfileDay.setDescription("This object specifies week day information which is a unique instance for weekly calendar profile table.")
_CLCalendarProfileWeeklyProfileRowStatus_Type = RowStatus
_CLCalendarProfileWeeklyProfileRowStatus_Object = MibTableColumn
cLCalendarProfileWeeklyProfileRowStatus = _CLCalendarProfileWeeklyProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 1, 1, 2, 1, 2),
    _CLCalendarProfileWeeklyProfileRowStatus_Type()
)
cLCalendarProfileWeeklyProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLCalendarProfileWeeklyProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLCalendarProfileWeeklyProfileRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_CLCalendarProfileMonthlyConfigTable_Object = MibTable
cLCalendarProfileMonthlyConfigTable = _CLCalendarProfileMonthlyConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cLCalendarProfileMonthlyConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLCalendarProfileMonthlyConfigTable.setDescription("This table specifies monthly calendar table which is provisioned with configuring multiple date for recurrence monthly.")
_CLCalendarProfileMonthlyConfigEntry_Object = MibTableRow
cLCalendarProfileMonthlyConfigEntry = _CLCalendarProfileMonthlyConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 1, 1, 3, 1)
)
cLCalendarProfileMonthlyConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-SCHEDULED-WLAN-MIB", "cLCalendarProfileName"),
    (0, "CISCO-LWAPP-SCHEDULED-WLAN-MIB", "cLCalendarProfileMonthlyProfileDate"),
)
if mibBuilder.loadTexts:
    cLCalendarProfileMonthlyConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLCalendarProfileMonthlyConfigEntry.setDescription("Each entry in this table represents information about monthly calendar profile.")
_CLCalendarProfileMonthlyProfileDate_Type = Unsigned32
_CLCalendarProfileMonthlyProfileDate_Object = MibTableColumn
cLCalendarProfileMonthlyProfileDate = _CLCalendarProfileMonthlyProfileDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 1, 1, 3, 1, 1),
    _CLCalendarProfileMonthlyProfileDate_Type()
)
cLCalendarProfileMonthlyProfileDate.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLCalendarProfileMonthlyProfileDate.setStatus("current")
if mibBuilder.loadTexts:
    cLCalendarProfileMonthlyProfileDate.setDescription("This object specifies date information which is a unique instance for monthly calendar profile table.")
_CLCalendarProfileMonthlyProfileRowStatus_Type = RowStatus
_CLCalendarProfileMonthlyProfileRowStatus_Object = MibTableColumn
cLCalendarProfileMonthlyProfileRowStatus = _CLCalendarProfileMonthlyProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 1, 1, 3, 1, 2),
    _CLCalendarProfileMonthlyProfileRowStatus_Type()
)
cLCalendarProfileMonthlyProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLCalendarProfileMonthlyProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLCalendarProfileMonthlyProfileRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_CiscoLwappScheduledWlanConform_ObjectIdentity = ObjectIdentity
ciscoLwappScheduledWlanConform = _CiscoLwappScheduledWlanConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 2)
)
_CiscoLwappScheduledWlanCompliances_ObjectIdentity = ObjectIdentity
ciscoLwappScheduledWlanCompliances = _CiscoLwappScheduledWlanCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 2, 1)
)
_CiscoLwappScheduledWlanGroups_ObjectIdentity = ObjectIdentity
ciscoLwappScheduledWlanGroups = _CiscoLwappScheduledWlanGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 2, 2)
)

# Managed Objects groups

ciscoLwappScheduledWlanConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 2, 2, 1)
)
ciscoLwappScheduledWlanConfigGroup.setObjects(
      *(("CISCO-LWAPP-SCHEDULED-WLAN-MIB", "cLCalendarProfileRowStatus"),
        ("CISCO-LWAPP-SCHEDULED-WLAN-MIB", "cLCalendarProfileStartTime"),
        ("CISCO-LWAPP-SCHEDULED-WLAN-MIB", "cLCalendarProfileEndTime"),
        ("CISCO-LWAPP-SCHEDULED-WLAN-MIB", "cLCalendarProfileRecurrence"),
        ("CISCO-LWAPP-SCHEDULED-WLAN-MIB", "cLCalendarProfileWeeklyProfileRowStatus"),
        ("CISCO-LWAPP-SCHEDULED-WLAN-MIB", "cLCalendarProfileMonthlyProfileRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoLwappScheduledWlanConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappScheduledWlanConfigGroup.setDescription("This collection of objects represent the calendar profile specific configuration parameters.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoLwappScheduledWlanCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 864, 2, 1, 1)
)
ciscoLwappScheduledWlanCompliance.setObjects(
    ("CISCO-LWAPP-SCHEDULED-WLAN-MIB", "ciscoLwappScheduledWlanConfigGroup")
)
if mibBuilder.loadTexts:
    ciscoLwappScheduledWlanCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappScheduledWlanCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoCapwapScheduledWlanMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-SCHEDULED-WLAN-MIB",
    **{"ciscoCapwapScheduledWlanMIB": ciscoCapwapScheduledWlanMIB,
       "ciscoLwappScheduledWlanMIBNotifs": ciscoLwappScheduledWlanMIBNotifs,
       "ciscoLwappScheduledWlanMIBObjects": ciscoLwappScheduledWlanMIBObjects,
       "ciscoLwappScheduledWlanConfig": ciscoLwappScheduledWlanConfig,
       "cLCalendarProfileConfigTable": cLCalendarProfileConfigTable,
       "cLCalendarProfileConfigEntry": cLCalendarProfileConfigEntry,
       "cLCalendarProfileName": cLCalendarProfileName,
       "cLCalendarProfileRowStatus": cLCalendarProfileRowStatus,
       "cLCalendarProfileStartTime": cLCalendarProfileStartTime,
       "cLCalendarProfileEndTime": cLCalendarProfileEndTime,
       "cLCalendarProfileRecurrence": cLCalendarProfileRecurrence,
       "cLCalendarProfileWeeklyConfigTable": cLCalendarProfileWeeklyConfigTable,
       "cLCalendarProfileWeeklyConfigEntry": cLCalendarProfileWeeklyConfigEntry,
       "cLCalendarProfileWeeklyProfileDay": cLCalendarProfileWeeklyProfileDay,
       "cLCalendarProfileWeeklyProfileRowStatus": cLCalendarProfileWeeklyProfileRowStatus,
       "cLCalendarProfileMonthlyConfigTable": cLCalendarProfileMonthlyConfigTable,
       "cLCalendarProfileMonthlyConfigEntry": cLCalendarProfileMonthlyConfigEntry,
       "cLCalendarProfileMonthlyProfileDate": cLCalendarProfileMonthlyProfileDate,
       "cLCalendarProfileMonthlyProfileRowStatus": cLCalendarProfileMonthlyProfileRowStatus,
       "ciscoLwappScheduledWlanConform": ciscoLwappScheduledWlanConform,
       "ciscoLwappScheduledWlanCompliances": ciscoLwappScheduledWlanCompliances,
       "ciscoLwappScheduledWlanCompliance": ciscoLwappScheduledWlanCompliance,
       "ciscoLwappScheduledWlanGroups": ciscoLwappScheduledWlanGroups,
       "ciscoLwappScheduledWlanConfigGroup": ciscoLwappScheduledWlanConfigGroup}
)
