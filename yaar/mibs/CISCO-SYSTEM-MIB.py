# SNMP MIB module (CISCO-SYSTEM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SYSTEM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:08:27 2026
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

(CountryCode,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CountryCode")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoSystemMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 131)
)
if mibBuilder.loadTexts:
    ciscoSystemMIB.setRevisions(
        ("2007-09-16 00:00",
         "2007-05-29 00:00",
         "2001-06-22 00:00",
         "2000-01-25 17:00",
         "1999-02-02 17:00")
    )
if mibBuilder.loadTexts:
    ciscoSystemMIB.setLastUpdated("200709160000Z")
if mibBuilder.loadTexts:
    ciscoSystemMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSystemMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSystemMIB.setDescription("The systemGroup (see RFC 1907) provides a standard set of basic system information. This MIB module contains Cisco-defined extensions to the systemGroup.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoSystemMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSystemMIBObjects = _CiscoSystemMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1)
)
_CsyClock_ObjectIdentity = ObjectIdentity
csyClock = _CsyClock_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 1)
)
_CsyClockDateAndTime_Type = DateAndTime
_CsyClockDateAndTime_Object = MibScalar
csyClockDateAndTime = _CsyClockDateAndTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 1, 1),
    _CsyClockDateAndTime_Type()
)
csyClockDateAndTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csyClockDateAndTime.setStatus("current")
if mibBuilder.loadTexts:
    csyClockDateAndTime.setDescription("The current local date and time for the system. Setting this object is equivalent to setting an automated clock and calendar. The value of the object will track the date and time from the value set. Note that due to hardware limitations some systems may not be able to preserve such meaning across reboots of the system, as indicated by csyClockLostOnReboot. A constant value of all zeros and length 8 indicates the system is not aware of the present date and time. This object may be read-only on some systems.")
_CsyClockLostOnReboot_Type = TruthValue
_CsyClockLostOnReboot_Object = MibScalar
csyClockLostOnReboot = _CsyClockLostOnReboot_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 1, 2),
    _CsyClockLostOnReboot_Type()
)
csyClockLostOnReboot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csyClockLostOnReboot.setStatus("current")
if mibBuilder.loadTexts:
    csyClockLostOnReboot.setDescription("Indication of whether the system can preserve knowledge of current date and time across a system reboot. A value of 'true' indicates the clock must be reset from some external source each time the system reboots. A value of 'false' indicates the system has the ability to keep time across reboots.")
_CsyLocation_ObjectIdentity = ObjectIdentity
csyLocation = _CsyLocation_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 2)
)
_CsyLocationCountry_Type = CountryCode
_CsyLocationCountry_Object = MibScalar
csyLocationCountry = _CsyLocationCountry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 2, 1),
    _CsyLocationCountry_Type()
)
csyLocationCountry.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csyLocationCountry.setStatus("current")
if mibBuilder.loadTexts:
    csyLocationCountry.setDescription("The country where the system is physically located. On some systems and for some technologies this value affects behavior, such as standards for communication. All such technologies should default to using the setting of this value, but may provide an override if necessary. The default value of this object is 'US'. Systems destined for other countries may use a different default. Systems in which the value does not affect operation should default to a zero-length value.")
_CsySummerTime_ObjectIdentity = ObjectIdentity
csySummerTime = _CsySummerTime_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 3)
)
_CsySummerTimeStatus_Type = TruthValue
_CsySummerTimeStatus_Object = MibScalar
csySummerTimeStatus = _CsySummerTimeStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 3, 1),
    _CsySummerTimeStatus_Type()
)
csySummerTimeStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csySummerTimeStatus.setStatus("current")
if mibBuilder.loadTexts:
    csySummerTimeStatus.setDescription("An indication of whether the summertime feature is enabled on this device. When this object is set to true, then csySummerTimeOffset, csySummerTimeRecurringStart and csySummerTimeRecurringEnd objects are set to default values provided by the system. When this object is set to false, then csySummerTimeOffset, csySummerTimeRecurringStart, csySummerTimeRecurringEnd objects are not instantiated and the summertime feature is disabled.")


class _CsySummerTimeOffset_Type(Integer32):
    """Custom type csySummerTimeOffset based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1440),
    )


_CsySummerTimeOffset_Type.__name__ = "Integer32"
_CsySummerTimeOffset_Object = MibScalar
csySummerTimeOffset = _CsySummerTimeOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 3, 2),
    _CsySummerTimeOffset_Type()
)
csySummerTimeOffset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csySummerTimeOffset.setStatus("current")
if mibBuilder.loadTexts:
    csySummerTimeOffset.setUnits("Minutes")
if mibBuilder.loadTexts:
    csySummerTimeOffset.setDescription("The value of this object indicates number of minutes to add or to subtract during summertime. This object is not instantiated when csySummerTimeStatus object is set to false.")


class _CsySummerTimeRecurringStart_Type(OctetString):
    """Custom type csySummerTimeRecurringStart based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(6, 6),
    )
    fixed_length = 6


_CsySummerTimeRecurringStart_Type.__name__ = "OctetString"
_CsySummerTimeRecurringStart_Object = MibScalar
csySummerTimeRecurringStart = _CsySummerTimeRecurringStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 3, 3),
    _CsySummerTimeRecurringStart_Type()
)
csySummerTimeRecurringStart.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csySummerTimeRecurringStart.setStatus("current")
if mibBuilder.loadTexts:
    csySummerTimeRecurringStart.setDescription("Indicates summertime starts at this time every year. octets contents range 1 week 1..5,ff last = ff 2-3 day 1..7 where sunday = 1 saturday = 7 4 month 1..12 where january = 1 december = 12 5 hour 0..23 6 min 0..59 For example, the first Monday in Feb at 13:30pm should be given as 01 00 02 02 0e 1e For the last Tuesday in dec at 1:20am should be given as ff 00 03 0c 01 14 This object is not instantiated when csySummerTimeStatus object is set to false.")


class _CsySummerTimeRecurringEnd_Type(OctetString):
    """Custom type csySummerTimeRecurringEnd based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(6, 6),
    )
    fixed_length = 6


_CsySummerTimeRecurringEnd_Type.__name__ = "OctetString"
_CsySummerTimeRecurringEnd_Object = MibScalar
csySummerTimeRecurringEnd = _CsySummerTimeRecurringEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 3, 4),
    _CsySummerTimeRecurringEnd_Type()
)
csySummerTimeRecurringEnd.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csySummerTimeRecurringEnd.setStatus("current")
if mibBuilder.loadTexts:
    csySummerTimeRecurringEnd.setDescription("Indicates summertime ends at this time every year. octets contents range 1 week 1..5,ff where ff = last 2-3 day 1..7 where sunday = 1 saturday = 7 4 month 1..12 where january = 1 december = 12 5 hour 0..23 6 min 0..59 For example, the third friday in February at 3:30am should be given as 03 00 06 02 03 1e For the first Tuesday in May at 1:20am should be given as 01 00 03 05 01 14 This object is not instantiated when csySummerTimeStatus object is set to false.")


class _CsyStandardTmZnGMTOffset_Type(Integer32):
    """Custom type csyStandardTmZnGMTOffset based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-720, 720),
    )


_CsyStandardTmZnGMTOffset_Type.__name__ = "Integer32"
_CsyStandardTmZnGMTOffset_Object = MibScalar
csyStandardTmZnGMTOffset = _CsyStandardTmZnGMTOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 3, 5),
    _CsyStandardTmZnGMTOffset_Type()
)
csyStandardTmZnGMTOffset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csyStandardTmZnGMTOffset.setStatus("current")
if mibBuilder.loadTexts:
    csyStandardTmZnGMTOffset.setUnits("minutes")
if mibBuilder.loadTexts:
    csyStandardTmZnGMTOffset.setDescription("This object is used to set standard timezone offset from GMT in minutes.")


class _CsySummerTmZnGMTOffset_Type(Integer32):
    """Custom type csySummerTmZnGMTOffset based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-720, 720),
    )


_CsySummerTmZnGMTOffset_Type.__name__ = "Integer32"
_CsySummerTmZnGMTOffset_Object = MibScalar
csySummerTmZnGMTOffset = _CsySummerTmZnGMTOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 3, 6),
    _CsySummerTmZnGMTOffset_Type()
)
csySummerTmZnGMTOffset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csySummerTmZnGMTOffset.setStatus("current")
if mibBuilder.loadTexts:
    csySummerTmZnGMTOffset.setUnits("minutes")
if mibBuilder.loadTexts:
    csySummerTmZnGMTOffset.setDescription("This object is used to set summer timezone offset from GMT in minutes.")
_CsyScheduledReset_ObjectIdentity = ObjectIdentity
csyScheduledReset = _CsyScheduledReset_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 4)
)
_CsyScheduledResetTime_Type = DateAndTime
_CsyScheduledResetTime_Object = MibScalar
csyScheduledResetTime = _CsyScheduledResetTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 4, 1),
    _CsyScheduledResetTime_Type()
)
csyScheduledResetTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csyScheduledResetTime.setStatus("current")
if mibBuilder.loadTexts:
    csyScheduledResetTime.setDescription("The scheduled date and time the switch will be reset at. The system will only take octet strings with length 8 for this object which indicates the local time of the switch. The maximum scheduled time is 24 days from the current system clock time. Setting this object value to be before the current system clock time or beyond the maximum scheduled time limit will be rejected by the system. Setting the object to all-zero octet strings will cancel the previously scheduled reset time and then the system will have no pending scheduled reset time. Setting this object value to be any valid octet strings other than the above cases will override the previously scheduled reset time and cause the system to be reset at the newly specified time. After the system has accepted the scheduled reset time, if the system clock is advanced ahead of the scheduled reset time, then reset will happen approximately 5 minutes after the current clock.")


class _CsyScheduledResetAction_Type(Integer32):
    """Custom type csyScheduledResetAction based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("reset", 1),
          ("resetMinDown", 2))
    )


_CsyScheduledResetAction_Type.__name__ = "Integer32"
_CsyScheduledResetAction_Object = MibScalar
csyScheduledResetAction = _CsyScheduledResetAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 4, 2),
    _CsyScheduledResetAction_Type()
)
csyScheduledResetAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csyScheduledResetAction.setStatus("current")
if mibBuilder.loadTexts:
    csyScheduledResetAction.setDescription("Writing reset(1) to this object perform the normal reset operation on the active supervisor module. Writing resetMinDown(2) to this object resets the system with the minimal system down time at the scheduled time. The resetMinDown(2) is only supported in systems with redundant supervisors.")
_CsyScheduledResetReason_Type = DisplayString
_CsyScheduledResetReason_Object = MibScalar
csyScheduledResetReason = _CsyScheduledResetReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 4, 3),
    _CsyScheduledResetReason_Type()
)
csyScheduledResetReason.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csyScheduledResetReason.setStatus("current")
if mibBuilder.loadTexts:
    csyScheduledResetReason.setDescription("Indicates the reason users input when issuing system's scheduled reset. After the system is reset, this object value will be empty octet string.")
_CsySnmpAuthentication_ObjectIdentity = ObjectIdentity
csySnmpAuthentication = _CsySnmpAuthentication_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 5)
)
_CsySnmpAuthFail_Type = Counter32
_CsySnmpAuthFail_Object = MibScalar
csySnmpAuthFail = _CsySnmpAuthFail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 5, 1),
    _CsySnmpAuthFail_Type()
)
csySnmpAuthFail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csySnmpAuthFail.setStatus("current")
if mibBuilder.loadTexts:
    csySnmpAuthFail.setDescription("The total number of SNMP messages received by the SNMP engine that were not properly authenticated.")
_CsySnmpAuthFailAddressType_Type = InetAddressType
_CsySnmpAuthFailAddressType_Object = MibScalar
csySnmpAuthFailAddressType = _CsySnmpAuthFailAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 5, 2),
    _CsySnmpAuthFailAddressType_Type()
)
csySnmpAuthFailAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csySnmpAuthFailAddressType.setStatus("current")
if mibBuilder.loadTexts:
    csySnmpAuthFailAddressType.setDescription("The type of Internet address by which the last received SNMP message that is not properly authenticated. The value of this object is irrelevant if the value of csySnmpAuthFail is zero.")
_CsySnmpAuthFailAddress_Type = InetAddress
_CsySnmpAuthFailAddress_Object = MibScalar
csySnmpAuthFailAddress = _CsySnmpAuthFailAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 5, 3),
    _CsySnmpAuthFailAddress_Type()
)
csySnmpAuthFailAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csySnmpAuthFailAddress.setStatus("current")
if mibBuilder.loadTexts:
    csySnmpAuthFailAddress.setDescription("The internet address of the SNMP entity which sent the last received SNMP message that is not properly authenticated. The value of this object is irrelevant if the value of csySnmpAuthFail is zero.")
_CsyGeneral_ObjectIdentity = ObjectIdentity
csyGeneral = _CsyGeneral_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 6)
)


class _CsyNotificationsEnable_Type(TruthValue):
    """Custom type csyNotificationsEnable based on TruthValue"""
    defaultValue = 2


_CsyNotificationsEnable_Type.__name__ = "TruthValue"
_CsyNotificationsEnable_Object = MibScalar
csyNotificationsEnable = _CsyNotificationsEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 6, 1),
    _CsyNotificationsEnable_Type()
)
csyNotificationsEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csyNotificationsEnable.setStatus("current")
if mibBuilder.loadTexts:
    csyNotificationsEnable.setDescription("This object indicates whether the system produces the notifications defined by the ciscoSystemNotificationsGroup. A false value will prevent notifications from being generated by this system.")
_CiscoSystemMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoSystemMIBNotificationPrefix = _CiscoSystemMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 2)
)
_CiscoSystemMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoSystemMIBNotifications = _CiscoSystemMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 2, 0)
)
_CiscoSystemMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSystemMIBConformance = _CiscoSystemMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 3)
)
_CiscoSystemMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSystemMIBCompliances = _CiscoSystemMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 1)
)
_CiscoSystemMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSystemMIBGroups = _CiscoSystemMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 2)
)

# Managed Objects groups

ciscoSystemClockGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 2, 1)
)
ciscoSystemClockGroup.setObjects(
      *(("CISCO-SYSTEM-MIB", "csyClockDateAndTime"),
        ("CISCO-SYSTEM-MIB", "csyClockLostOnReboot"))
)
if mibBuilder.loadTexts:
    ciscoSystemClockGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemClockGroup.setDescription("Clock attributes.")

ciscoSystemLocationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 2, 2)
)
ciscoSystemLocationGroup.setObjects(
    ("CISCO-SYSTEM-MIB", "csyLocationCountry")
)
if mibBuilder.loadTexts:
    ciscoSystemLocationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemLocationGroup.setDescription("Physical location attributes.")

ciscoSystemSummerTimeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 2, 3)
)
ciscoSystemSummerTimeGroup.setObjects(
      *(("CISCO-SYSTEM-MIB", "csySummerTimeStatus"),
        ("CISCO-SYSTEM-MIB", "csySummerTimeOffset"),
        ("CISCO-SYSTEM-MIB", "csySummerTimeRecurringStart"),
        ("CISCO-SYSTEM-MIB", "csySummerTimeRecurringEnd"))
)
if mibBuilder.loadTexts:
    ciscoSystemSummerTimeGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSystemSummerTimeGroup.setDescription("A collection of objects used to set Summertime. Implementation of this group is optional. If the generic Summertime feature is supported, the entire group should be implemented.")

ciscoSystemScheduledResetGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 2, 4)
)
ciscoSystemScheduledResetGroup.setObjects(
      *(("CISCO-SYSTEM-MIB", "csyScheduledResetTime"),
        ("CISCO-SYSTEM-MIB", "csyScheduledResetAction"),
        ("CISCO-SYSTEM-MIB", "csyScheduledResetReason"))
)
if mibBuilder.loadTexts:
    ciscoSystemScheduledResetGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemScheduledResetGroup.setDescription("A collection of objects used to set scheduled reset time. Implementation of this group is optional. If the system scheduled reset feature is supported, the entire group should be implemented.")

ciscoSystemSnmpAuthGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 2, 5)
)
ciscoSystemSnmpAuthGroup.setObjects(
      *(("CISCO-SYSTEM-MIB", "csySnmpAuthFail"),
        ("CISCO-SYSTEM-MIB", "csySnmpAuthFailAddressType"),
        ("CISCO-SYSTEM-MIB", "csySnmpAuthFailAddress"))
)
if mibBuilder.loadTexts:
    ciscoSystemSnmpAuthGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemSnmpAuthGroup.setDescription("A collection of objects which provide information about SNMP message that is not properly authenticated.")

ciscoSystemGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 2, 6)
)
ciscoSystemGeneralGroup.setObjects(
    ("CISCO-SYSTEM-MIB", "csyNotificationsEnable")
)
if mibBuilder.loadTexts:
    ciscoSystemGeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemGeneralGroup.setDescription("A collection of objects which provide information about general configuration within this MIB module.")

ciscoSystemSummerTimeGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 2, 8)
)
ciscoSystemSummerTimeGroupRev1.setObjects(
      *(("CISCO-SYSTEM-MIB", "csySummerTimeStatus"),
        ("CISCO-SYSTEM-MIB", "csySummerTimeOffset"),
        ("CISCO-SYSTEM-MIB", "csySummerTimeRecurringStart"),
        ("CISCO-SYSTEM-MIB", "csySummerTimeRecurringEnd"),
        ("CISCO-SYSTEM-MIB", "csyStandardTmZnGMTOffset"),
        ("CISCO-SYSTEM-MIB", "csySummerTmZnGMTOffset"))
)
if mibBuilder.loadTexts:
    ciscoSystemSummerTimeGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemSummerTimeGroupRev1.setDescription("A collection of objects used to set Summertime. Implementation of this group is optional. If the generic Summertime feature is supported, the entire group should be implemented.")


# Notification objects

ciscoSystemClockChanged = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 2, 0, 1)
)
ciscoSystemClockChanged.setObjects(
    ("CISCO-SYSTEM-MIB", "csyClockDateAndTime")
)
if mibBuilder.loadTexts:
    ciscoSystemClockChanged.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSystemClockChanged.setDescription("A clock changed notification is generated when the current local date and time for the system has been manually changed. The value of csyClockDateAndTime reflects new date and time.")


# Notifications groups

ciscoSystemNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 2, 7)
)
ciscoSystemNotificationsGroup.setObjects(
    ("CISCO-SYSTEM-MIB", "ciscoSystemClockChanged")
)
if mibBuilder.loadTexts:
    ciscoSystemNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSystemNotificationsGroup.setDescription("A collection of notifications in this MIB module.")


# Agent capabilities


# Module compliance

ciscoSystemMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 1, 1)
)
ciscoSystemMIBCompliance.setObjects(
      *(("CISCO-SYSTEM-MIB", "ciscoSystemClockGroup"),
        ("CISCO-SYSTEM-MIB", "ciscoSystemLocationGroup"))
)
if mibBuilder.loadTexts:
    ciscoSystemMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSystemMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco System MIB. Adherence to this compliance statement is expected of all Cisco systems.")

ciscoSystemMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 1, 2)
)
ciscoSystemMIBCompliance2.setObjects(
      *(("CISCO-SYSTEM-MIB", "ciscoSystemClockGroup"),
        ("CISCO-SYSTEM-MIB", "ciscoSystemLocationGroup"),
        ("CISCO-SYSTEM-MIB", "ciscoSystemSummerTimeGroup"),
        ("CISCO-SYSTEM-MIB", "ciscoSystemScheduledResetGroup"))
)
if mibBuilder.loadTexts:
    ciscoSystemMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSystemMIBCompliance2.setDescription("The compliance statement for entities which implement the Cisco System MIB. Adherence to this compliance statement is expected of all Cisco systems.")

ciscoSystemMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 1, 3)
)
ciscoSystemMIBCompliance3.setObjects(
      *(("CISCO-SYSTEM-MIB", "ciscoSystemClockGroup"),
        ("CISCO-SYSTEM-MIB", "ciscoSystemLocationGroup"),
        ("CISCO-SYSTEM-MIB", "ciscoSystemSummerTimeGroup"),
        ("CISCO-SYSTEM-MIB", "ciscoSystemScheduledResetGroup"),
        ("CISCO-SYSTEM-MIB", "ciscoSystemSnmpAuthGroup"),
        ("CISCO-SYSTEM-MIB", "ciscoSystemGeneralGroup"),
        ("CISCO-SYSTEM-MIB", "ciscoSystemNotificationsGroup"))
)
if mibBuilder.loadTexts:
    ciscoSystemMIBCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSystemMIBCompliance3.setDescription("The compliance statement for entities which implement the Cisco System MIB. Adherence to this compliance statement is expected of all Cisco systems.")

ciscoSystemMIBCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 1, 4)
)
ciscoSystemMIBCompliance4.setObjects(
      *(("CISCO-SYSTEM-MIB", "ciscoSystemClockGroup"),
        ("CISCO-SYSTEM-MIB", "ciscoSystemLocationGroup"),
        ("CISCO-SYSTEM-MIB", "ciscoSystemSummerTimeGroupRev1"),
        ("CISCO-SYSTEM-MIB", "ciscoSystemScheduledResetGroup"),
        ("CISCO-SYSTEM-MIB", "ciscoSystemSnmpAuthGroup"),
        ("CISCO-SYSTEM-MIB", "ciscoSystemGeneralGroup"),
        ("CISCO-SYSTEM-MIB", "ciscoSystemNotificationsGroup"))
)
if mibBuilder.loadTexts:
    ciscoSystemMIBCompliance4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSystemMIBCompliance4.setDescription("The compliance statement for entities which implement the Cisco System MIB. Adherence to this compliance statement is expected of all Cisco systems.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SYSTEM-MIB",
    **{"ciscoSystemMIB": ciscoSystemMIB,
       "ciscoSystemMIBObjects": ciscoSystemMIBObjects,
       "csyClock": csyClock,
       "csyClockDateAndTime": csyClockDateAndTime,
       "csyClockLostOnReboot": csyClockLostOnReboot,
       "csyLocation": csyLocation,
       "csyLocationCountry": csyLocationCountry,
       "csySummerTime": csySummerTime,
       "csySummerTimeStatus": csySummerTimeStatus,
       "csySummerTimeOffset": csySummerTimeOffset,
       "csySummerTimeRecurringStart": csySummerTimeRecurringStart,
       "csySummerTimeRecurringEnd": csySummerTimeRecurringEnd,
       "csyStandardTmZnGMTOffset": csyStandardTmZnGMTOffset,
       "csySummerTmZnGMTOffset": csySummerTmZnGMTOffset,
       "csyScheduledReset": csyScheduledReset,
       "csyScheduledResetTime": csyScheduledResetTime,
       "csyScheduledResetAction": csyScheduledResetAction,
       "csyScheduledResetReason": csyScheduledResetReason,
       "csySnmpAuthentication": csySnmpAuthentication,
       "csySnmpAuthFail": csySnmpAuthFail,
       "csySnmpAuthFailAddressType": csySnmpAuthFailAddressType,
       "csySnmpAuthFailAddress": csySnmpAuthFailAddress,
       "csyGeneral": csyGeneral,
       "csyNotificationsEnable": csyNotificationsEnable,
       "ciscoSystemMIBNotificationPrefix": ciscoSystemMIBNotificationPrefix,
       "ciscoSystemMIBNotifications": ciscoSystemMIBNotifications,
       "ciscoSystemClockChanged": ciscoSystemClockChanged,
       "ciscoSystemMIBConformance": ciscoSystemMIBConformance,
       "ciscoSystemMIBCompliances": ciscoSystemMIBCompliances,
       "ciscoSystemMIBCompliance": ciscoSystemMIBCompliance,
       "ciscoSystemMIBCompliance2": ciscoSystemMIBCompliance2,
       "ciscoSystemMIBCompliance3": ciscoSystemMIBCompliance3,
       "ciscoSystemMIBCompliance4": ciscoSystemMIBCompliance4,
       "ciscoSystemMIBGroups": ciscoSystemMIBGroups,
       "ciscoSystemClockGroup": ciscoSystemClockGroup,
       "ciscoSystemLocationGroup": ciscoSystemLocationGroup,
       "ciscoSystemSummerTimeGroup": ciscoSystemSummerTimeGroup,
       "ciscoSystemScheduledResetGroup": ciscoSystemScheduledResetGroup,
       "ciscoSystemSnmpAuthGroup": ciscoSystemSnmpAuthGroup,
       "ciscoSystemGeneralGroup": ciscoSystemGeneralGroup,
       "ciscoSystemNotificationsGroup": ciscoSystemNotificationsGroup,
       "ciscoSystemSummerTimeGroupRev1": ciscoSystemSummerTimeGroupRev1}
)
