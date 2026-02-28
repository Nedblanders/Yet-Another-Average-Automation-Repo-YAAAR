# SNMP MIB module (CISCO-EPM-NOTIFICATION-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-EPM-NOTIFICATION-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:16:18 2026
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

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 TextualConvention,
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoEpmNotificationMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 311)
)
if mibBuilder.loadTexts:
    ciscoEpmNotificationMIB.setRevisions(
        ("2004-06-07 00:00",
         "2003-08-21 00:00",
         "2002-07-28 14:20")
    )
if mibBuilder.loadTexts:
    ciscoEpmNotificationMIB.setLastUpdated("200406070000Z")
if mibBuilder.loadTexts:
    ciscoEpmNotificationMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEpmNotificationMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: tac@cisco.com")
if mibBuilder.loadTexts:
    ciscoEpmNotificationMIB.setDescription("Notifications directly from hardware and software and processed notifications from various management applications can be further processed and forwarded by still other management applications to indicate the status of devices and software (managed objects). The status of these managed objects can be reported by traps. The CISCO-EPM-NOTIFICATION-MIB contains the trap structure which carries the identity and status info of the managed object as analyzed by such an event processor. It is not possible for receivers of these traps to query the mib objects. A unique but optional feature of the application generating the trap defined in this mib is the ability to contain multiple partitions in the same system running the application. A 'Partition' is a logical grouping of a set of managed devices. These devices can belong to only one partition at any given time. The trap structure will contain information on the exact partition number and the partition name of the device where it resides. The need for trap generation is to enable multiple management applications in the network to have a consolidated view of the whole network of Cisco and non-Cisco devices.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoEpmNotificationMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoEpmNotificationMIBNotifs = _CiscoEpmNotificationMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 0)
)
_CiscoEpmNotificationMIBObjects_ObjectIdentity = ObjectIdentity
ciscoEpmNotificationMIBObjects = _CiscoEpmNotificationMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1)
)
_CenAlarmData_ObjectIdentity = ObjectIdentity
cenAlarmData = _CenAlarmData_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1)
)


class _CenAlarmTableMaxLength_Type(Unsigned32):
    """Custom type cenAlarmTableMaxLength based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CenAlarmTableMaxLength_Type.__name__ = "Unsigned32"
_CenAlarmTableMaxLength_Object = MibScalar
cenAlarmTableMaxLength = _CenAlarmTableMaxLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 1),
    _CenAlarmTableMaxLength_Type()
)
cenAlarmTableMaxLength.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cenAlarmTableMaxLength.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmTableMaxLength.setDescription("Maximum number of entries permissible in the cenAlarmTable.")
_CenAlarmTable_Object = MibTable
cenAlarmTable = _CenAlarmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cenAlarmTable.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmTable.setDescription("A table containing the device identification and alarm value. The maximum number of entries permissible in this table is defined by cenAlarmTableMaxLength. When the number of entries in the table reaches the maximum limit, the next entry would replace the oldest existing entry in the table.")
_CenAlarmEntry_Object = MibTableRow
cenAlarmEntry = _CenAlarmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1)
)
cenAlarmEntry.setIndexNames(
    (0, "CISCO-EPM-NOTIFICATION-MIB", "cenAlarmIndex"),
)
if mibBuilder.loadTexts:
    cenAlarmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmEntry.setDescription("The information regarding a single device status alarm. An entry is created when an alarm is processed.")


class _CenAlarmIndex_Type(Unsigned32):
    """Custom type cenAlarmIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CenAlarmIndex_Type.__name__ = "Unsigned32"
_CenAlarmIndex_Object = MibTableColumn
cenAlarmIndex = _CenAlarmIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 1),
    _CenAlarmIndex_Type()
)
cenAlarmIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cenAlarmIndex.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmIndex.setDescription("A monotonically increasing integer for the sole purpose of indexing the attributes in ciscoEpmNotificationMIBObjects. When the maximum value is reached, this value wraps back to 1.")


class _CenAlarmVersion_Type(SnmpAdminString):
    """Custom type cenAlarmVersion based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 16),
    )


_CenAlarmVersion_Type.__name__ = "SnmpAdminString"
_CenAlarmVersion_Object = MibTableColumn
cenAlarmVersion = _CenAlarmVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 2),
    _CenAlarmVersion_Type()
)
cenAlarmVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmVersion.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmVersion.setDescription("The release version of this MIB. The version string will be of the form <major version>.<minorversion>.")
_CenAlarmTimestamp_Type = TimeStamp
_CenAlarmTimestamp_Object = MibTableColumn
cenAlarmTimestamp = _CenAlarmTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 3),
    _CenAlarmTimestamp_Type()
)
cenAlarmTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmTimestamp.setDescription("The time when the alarm was raised.")
_CenAlarmUpdatedTimestamp_Type = TimeStamp
_CenAlarmUpdatedTimestamp_Object = MibTableColumn
cenAlarmUpdatedTimestamp = _CenAlarmUpdatedTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 4),
    _CenAlarmUpdatedTimestamp_Type()
)
cenAlarmUpdatedTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmUpdatedTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmUpdatedTimestamp.setDescription("Alarms persist over time and can have their field(s) change values. The last time a field(s) changed, this alarm is updated. The updated time denotes this time. Each alarm is identified by the unique alarm instance id, cenAlarmInstanceID.")


class _CenAlarmInstanceID_Type(SnmpAdminString):
    """Custom type cenAlarmInstanceID based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 20),
    )


_CenAlarmInstanceID_Type.__name__ = "SnmpAdminString"
_CenAlarmInstanceID_Object = MibTableColumn
cenAlarmInstanceID = _CenAlarmInstanceID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 5),
    _CenAlarmInstanceID_Type()
)
cenAlarmInstanceID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmInstanceID.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmInstanceID.setDescription("The Unique Alarm Instance ID.")


class _CenAlarmStatus_Type(Integer32):
    """Custom type cenAlarmStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 250),
    )


_CenAlarmStatus_Type.__name__ = "Integer32"
_CenAlarmStatus_Object = MibTableColumn
cenAlarmStatus = _CenAlarmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 6),
    _CenAlarmStatus_Type()
)
cenAlarmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmStatus.setDescription("The alarm status indicates the status of the alarm in integer value.")


class _CenAlarmStatusDefinition_Type(SnmpAdminString):
    """Custom type cenAlarmStatusDefinition based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CenAlarmStatusDefinition_Type.__name__ = "SnmpAdminString"
_CenAlarmStatusDefinition_Object = MibTableColumn
cenAlarmStatusDefinition = _CenAlarmStatusDefinition_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 7),
    _CenAlarmStatusDefinition_Type()
)
cenAlarmStatusDefinition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmStatusDefinition.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmStatusDefinition.setDescription("The short description of the status of the alarm. The string is formatted in '<integer>,<alarmStatus description>' tuples. The <integer> value is the same value that the 'cenAlarmStatus' attribute holds. <alarmStatus description> contains one line description of the alarm status generated.")


class _CenAlarmType_Type(Integer32):
    """Custom type cenAlarmType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("direct", 2),
          ("indirect", 3),
          ("mixed", 4))
    )


_CenAlarmType_Type.__name__ = "Integer32"
_CenAlarmType_Object = MibTableColumn
cenAlarmType = _CenAlarmType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 8),
    _CenAlarmType_Type()
)
cenAlarmType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmType.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmType.setDescription("unknown: When the value for this attribute could not be determined. direct: Denotes an alarm generated by a set of events where all events are reported by an observation(s) of a managed object. indirect: Denotes an alarm generated by a set of events where all events were deduced or inferred by the status of managed objects as determined by the network management system. mixed: Denotes an alarm generated by a set of events which were either direct or indirect.")


class _CenAlarmCategory_Type(Integer32):
    """Custom type cenAlarmCategory based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 250),
    )


_CenAlarmCategory_Type.__name__ = "Integer32"
_CenAlarmCategory_Object = MibTableColumn
cenAlarmCategory = _CenAlarmCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 9),
    _CenAlarmCategory_Type()
)
cenAlarmCategory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmCategory.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmCategory.setDescription("The category of the alarm generated represented in integer value.")


class _CenAlarmCategoryDefinition_Type(SnmpAdminString):
    """Custom type cenAlarmCategoryDefinition based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CenAlarmCategoryDefinition_Type.__name__ = "SnmpAdminString"
_CenAlarmCategoryDefinition_Object = MibTableColumn
cenAlarmCategoryDefinition = _CenAlarmCategoryDefinition_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 10),
    _CenAlarmCategoryDefinition_Type()
)
cenAlarmCategoryDefinition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmCategoryDefinition.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmCategoryDefinition.setDescription("The short description of the category of the alarm generated. The String is formatted in '<integer>,<alarmCategory description>' tuples. The <integer> value is the same value that the 'cenAlarmCategory' attribute holds. <alarmCategory description> contains one line description of the alarm category generated.")
_CenAlarmServerAddressType_Type = InetAddressType
_CenAlarmServerAddressType_Object = MibTableColumn
cenAlarmServerAddressType = _CenAlarmServerAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 11),
    _CenAlarmServerAddressType_Type()
)
cenAlarmServerAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmServerAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmServerAddressType.setDescription("The type of Internet address by which the server is reachable. The Server is the server that is generating this trap.")
_CenAlarmServerAddress_Type = InetAddress
_CenAlarmServerAddress_Object = MibTableColumn
cenAlarmServerAddress = _CenAlarmServerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 12),
    _CenAlarmServerAddress_Type()
)
cenAlarmServerAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmServerAddress.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmServerAddress.setDescription("The IP Address or the DNS name of the Management Server that raised this alarm to be notified.")


class _CenAlarmManagedObjectClass_Type(SnmpAdminString):
    """Custom type cenAlarmManagedObjectClass based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CenAlarmManagedObjectClass_Type.__name__ = "SnmpAdminString"
_CenAlarmManagedObjectClass_Object = MibTableColumn
cenAlarmManagedObjectClass = _CenAlarmManagedObjectClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 13),
    _CenAlarmManagedObjectClass_Type()
)
cenAlarmManagedObjectClass.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmManagedObjectClass.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmManagedObjectClass.setDescription("The class of the managed object for which this alarm was generated. For example, Router, Switch, GateKeeper and VoicePort.")
_CenAlarmManagedObjectAddressType_Type = InetAddressType
_CenAlarmManagedObjectAddressType_Object = MibTableColumn
cenAlarmManagedObjectAddressType = _CenAlarmManagedObjectAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 14),
    _CenAlarmManagedObjectAddressType_Type()
)
cenAlarmManagedObjectAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmManagedObjectAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmManagedObjectAddressType.setDescription("The type of Internet address by which the managed object is reachable.")
_CenAlarmManagedObjectAddress_Type = InetAddress
_CenAlarmManagedObjectAddress_Object = MibTableColumn
cenAlarmManagedObjectAddress = _CenAlarmManagedObjectAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 15),
    _CenAlarmManagedObjectAddress_Type()
)
cenAlarmManagedObjectAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmManagedObjectAddress.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmManagedObjectAddress.setDescription("The IP Address or the DNS name of the Managed Object.")


class _CenAlarmDescription_Type(OctetString):
    """Custom type cenAlarmDescription based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1024),
    )


_CenAlarmDescription_Type.__name__ = "OctetString"
_CenAlarmDescription_Object = MibTableColumn
cenAlarmDescription = _CenAlarmDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 16),
    _CenAlarmDescription_Type()
)
cenAlarmDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmDescription.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmDescription.setDescription("A detailed description of the alarm.")


class _CenAlarmSeverity_Type(Integer32):
    """Custom type cenAlarmSeverity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CenAlarmSeverity_Type.__name__ = "Integer32"
_CenAlarmSeverity_Object = MibTableColumn
cenAlarmSeverity = _CenAlarmSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 17),
    _CenAlarmSeverity_Type()
)
cenAlarmSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmSeverity.setDescription("The alarm severity indicates the severity of the alarm in integer value.")


class _CenAlarmSeverityDefinition_Type(SnmpAdminString):
    """Custom type cenAlarmSeverityDefinition based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CenAlarmSeverityDefinition_Type.__name__ = "SnmpAdminString"
_CenAlarmSeverityDefinition_Object = MibTableColumn
cenAlarmSeverityDefinition = _CenAlarmSeverityDefinition_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 18),
    _CenAlarmSeverityDefinition_Type()
)
cenAlarmSeverityDefinition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmSeverityDefinition.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmSeverityDefinition.setDescription("The short description of the severity of the alarm generated. The String is formatted in '<integer>,<alarmSeverity description>' tuples. The <integer> value is the same value that the 'cenAlarmSeverity ' attribute holds. <alarmSeverity description> contains one line description of the alarm severity generated.")


class _CenAlarmTriageValue_Type(Integer32):
    """Custom type cenAlarmTriageValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CenAlarmTriageValue_Type.__name__ = "Integer32"
_CenAlarmTriageValue_Object = MibTableColumn
cenAlarmTriageValue = _CenAlarmTriageValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 19),
    _CenAlarmTriageValue_Type()
)
cenAlarmTriageValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmTriageValue.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmTriageValue.setDescription("The triage value of an alarm is a hierarchical weighting value (applied by the application, and more importantly customizable by the end user) to allow an artificial form of evaluating impact, interest, or other user-determined functions between alarms. The value is a positive number or zero where zero denotes an undetermined or uncomputable value.")


class _CenEventIDList_Type(OctetString):
    """Custom type cenEventIDList based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1024),
    )


_CenEventIDList_Type.__name__ = "OctetString"
_CenEventIDList_Object = MibTableColumn
cenEventIDList = _CenEventIDList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 20),
    _CenEventIDList_Type()
)
cenEventIDList.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenEventIDList.setStatus("current")
if mibBuilder.loadTexts:
    cenEventIDList.setDescription("Comma separated list of the Unique Event identifiers that led to the generation of this Alarm.")


class _CenUserMessage1_Type(SnmpAdminString):
    """Custom type cenUserMessage1 based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CenUserMessage1_Type.__name__ = "SnmpAdminString"
_CenUserMessage1_Object = MibTableColumn
cenUserMessage1 = _CenUserMessage1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 21),
    _CenUserMessage1_Type()
)
cenUserMessage1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenUserMessage1.setStatus("current")
if mibBuilder.loadTexts:
    cenUserMessage1.setDescription("User input message. This value can be configured.")


class _CenUserMessage2_Type(SnmpAdminString):
    """Custom type cenUserMessage2 based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CenUserMessage2_Type.__name__ = "SnmpAdminString"
_CenUserMessage2_Object = MibTableColumn
cenUserMessage2 = _CenUserMessage2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 22),
    _CenUserMessage2_Type()
)
cenUserMessage2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenUserMessage2.setStatus("current")
if mibBuilder.loadTexts:
    cenUserMessage2.setDescription("User input message. This value can be configured.")


class _CenUserMessage3_Type(SnmpAdminString):
    """Custom type cenUserMessage3 based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CenUserMessage3_Type.__name__ = "SnmpAdminString"
_CenUserMessage3_Object = MibTableColumn
cenUserMessage3 = _CenUserMessage3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 23),
    _CenUserMessage3_Type()
)
cenUserMessage3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenUserMessage3.setStatus("current")
if mibBuilder.loadTexts:
    cenUserMessage3.setDescription("User input message. This value can be configured.")


class _CenAlarmMode_Type(Integer32):
    """Custom type cenAlarmMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("alert", 2),
          ("event", 3))
    )


_CenAlarmMode_Type.__name__ = "Integer32"
_CenAlarmMode_Object = MibTableColumn
cenAlarmMode = _CenAlarmMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 24),
    _CenAlarmMode_Type()
)
cenAlarmMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlarmMode.setStatus("current")
if mibBuilder.loadTexts:
    cenAlarmMode.setDescription("unknown: When the value for this attribute could not be determined. alert: Denotes an alarm generated by a set of events where all events are reported by polling of managed objects and/or listening to SNMP notifications. event: Denotes an event generated by polling of managed ojects and/or listening to SNMP notifications.")


class _CenPartitionNumber_Type(Unsigned32):
    """Custom type cenPartitionNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CenPartitionNumber_Type.__name__ = "Unsigned32"
_CenPartitionNumber_Object = MibTableColumn
cenPartitionNumber = _CenPartitionNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 25),
    _CenPartitionNumber_Type()
)
cenPartitionNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenPartitionNumber.setStatus("current")
if mibBuilder.loadTexts:
    cenPartitionNumber.setDescription("In traps generated by the management application that support multiple partitions, the attribute will carry the integer value assigned to identify the logical group where the managed device resides.")


class _CenPartitionName_Type(SnmpAdminString):
    """Custom type cenPartitionName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CenPartitionName_Type.__name__ = "SnmpAdminString"
_CenPartitionName_Object = MibTableColumn
cenPartitionName = _CenPartitionName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 26),
    _CenPartitionName_Type()
)
cenPartitionName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenPartitionName.setStatus("current")
if mibBuilder.loadTexts:
    cenPartitionName.setDescription("In traps generated by the management application that support multiple partitions, the attribute will carry the name assigned to identify the logical group where the managed device resides.")


class _CenCustomerIdentification_Type(SnmpAdminString):
    """Custom type cenCustomerIdentification based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CenCustomerIdentification_Type.__name__ = "SnmpAdminString"
_CenCustomerIdentification_Object = MibTableColumn
cenCustomerIdentification = _CenCustomerIdentification_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 27),
    _CenCustomerIdentification_Type()
)
cenCustomerIdentification.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenCustomerIdentification.setStatus("current")
if mibBuilder.loadTexts:
    cenCustomerIdentification.setDescription("User input message. The attribute takes in a free format text. This attribute can be used by advanced management applications to sort responses from the fault management server.")


class _CenCustomerRevision_Type(SnmpAdminString):
    """Custom type cenCustomerRevision based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CenCustomerRevision_Type.__name__ = "SnmpAdminString"
_CenCustomerRevision_Object = MibTableColumn
cenCustomerRevision = _CenCustomerRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 28),
    _CenCustomerRevision_Type()
)
cenCustomerRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenCustomerRevision.setStatus("current")
if mibBuilder.loadTexts:
    cenCustomerRevision.setDescription("User input message. The attribute takes in a free format text. This attribute can be used by advanced management applications to sort responses from the fault management server.")


class _CenAlertID_Type(SnmpAdminString):
    """Custom type cenAlertID based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 20),
    )


_CenAlertID_Type.__name__ = "SnmpAdminString"
_CenAlertID_Object = MibTableColumn
cenAlertID = _CenAlertID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 1, 1, 2, 1, 29),
    _CenAlertID_Type()
)
cenAlertID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cenAlertID.setStatus("current")
if mibBuilder.loadTexts:
    cenAlertID.setDescription("In event based notification, this attribute will contain the alert id to which the generated event has been rolled up to. In alert based notification, the cenAlarmInstanceId and cenAlertID would be identical.")
_CiscoEpmNotificationMIBConform_ObjectIdentity = ObjectIdentity
ciscoEpmNotificationMIBConform = _CiscoEpmNotificationMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 2)
)
_CiscoEpmNotificationMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoEpmNotificationMIBCompliances = _CiscoEpmNotificationMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 2, 1)
)
_CiscoEpmNotificationMIBGroups_ObjectIdentity = ObjectIdentity
ciscoEpmNotificationMIBGroups = _CiscoEpmNotificationMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 2, 2)
)

# Managed Objects groups

ciscoEpmNotificationObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 2, 2, 2)
)
ciscoEpmNotificationObjectsGroup.setObjects(
      *(("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmVersion"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmTimestamp"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmUpdatedTimestamp"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmInstanceID"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmStatus"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmStatusDefinition"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmType"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmCategory"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmCategoryDefinition"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmServerAddressType"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmServerAddress"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmManagedObjectClass"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmManagedObjectAddressType"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmManagedObjectAddress"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmDescription"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmSeverity"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmSeverityDefinition"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmTriageValue"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenEventIDList"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenUserMessage1"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenUserMessage2"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenUserMessage3"))
)
if mibBuilder.loadTexts:
    ciscoEpmNotificationObjectsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoEpmNotificationObjectsGroup.setDescription("Trap reflecting the alarm. New attributes are added to the new notification ciscoEpmNotificationObjectsGroupRev1. Hence this object is deprecated.")

ciscoEpmAlarmConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 2, 2, 3)
)
ciscoEpmAlarmConfigGroup.setObjects(
    ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmTableMaxLength")
)
if mibBuilder.loadTexts:
    ciscoEpmAlarmConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEpmAlarmConfigGroup.setDescription("A collection of objects providing information about the total number of cenAlarmTable entries maintained.")

ciscoEpmNotificationObjectsGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 2, 2, 5)
)
ciscoEpmNotificationObjectsGroupRev1.setObjects(
      *(("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmVersion"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmTimestamp"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmUpdatedTimestamp"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmInstanceID"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmStatus"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmStatusDefinition"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmType"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmCategory"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmCategoryDefinition"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmServerAddressType"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmServerAddress"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmManagedObjectClass"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmManagedObjectAddressType"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmManagedObjectAddress"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmDescription"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmSeverity"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmSeverityDefinition"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmTriageValue"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenEventIDList"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenUserMessage1"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenUserMessage2"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenUserMessage3"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmMode"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenPartitionNumber"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenPartitionName"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenCustomerIdentification"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenCustomerRevision"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlertID"))
)
if mibBuilder.loadTexts:
    ciscoEpmNotificationObjectsGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEpmNotificationObjectsGroupRev1.setDescription("Notification reflecting the alarm.")


# Notification objects

ciscoEpmNotificationAlarm = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 0, 1)
)
ciscoEpmNotificationAlarm.setObjects(
      *(("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmVersion"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmTimestamp"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmUpdatedTimestamp"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmInstanceID"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmStatus"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmStatusDefinition"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmType"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmCategory"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmCategoryDefinition"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmServerAddressType"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmServerAddress"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmManagedObjectClass"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmManagedObjectAddressType"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmManagedObjectAddress"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmDescription"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmSeverity"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmSeverityDefinition"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmTriageValue"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenEventIDList"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenUserMessage1"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenUserMessage2"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenUserMessage3"))
)
if mibBuilder.loadTexts:
    ciscoEpmNotificationAlarm.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEpmNotificationAlarm.setDescription("Notification of the status of the managed object as generated by the management server. New attributes are added to the ciscoEpmNotificationAlarmRev1. Hence this notification is deprecated.")

ciscoEpmNotificationAlarmRev1 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 0, 2)
)
ciscoEpmNotificationAlarmRev1.setObjects(
      *(("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmVersion"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmTimestamp"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmUpdatedTimestamp"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmInstanceID"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmStatus"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmStatusDefinition"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmType"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmCategory"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmCategoryDefinition"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmServerAddressType"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmServerAddress"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmManagedObjectClass"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmManagedObjectAddressType"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmManagedObjectAddress"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmDescription"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmSeverity"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmSeverityDefinition"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmTriageValue"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenEventIDList"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenUserMessage1"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenUserMessage2"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenUserMessage3"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlarmMode"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenPartitionNumber"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenPartitionName"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenCustomerIdentification"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenCustomerRevision"),
        ("CISCO-EPM-NOTIFICATION-MIB", "cenAlertID"))
)
if mibBuilder.loadTexts:
    ciscoEpmNotificationAlarmRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEpmNotificationAlarmRev1.setDescription("Notification of the status of the managed object as generated by the management server.")


# Notifications groups

ciscoEpmNotificationAlarmGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 2, 2, 1)
)
ciscoEpmNotificationAlarmGroup.setObjects(
    ("CISCO-EPM-NOTIFICATION-MIB", "ciscoEpmNotificationAlarm")
)
if mibBuilder.loadTexts:
    ciscoEpmNotificationAlarmGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEpmNotificationAlarmGroup.setDescription("The collection of notifications used to indicate managed object status. ciscoEpmNotificationAlarmGroupRev1 is defined. Hence this object is deprecated.")

ciscoEpmNotificationAlarmGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 2, 2, 4)
)
ciscoEpmNotificationAlarmGroupRev1.setObjects(
    ("CISCO-EPM-NOTIFICATION-MIB", "ciscoEpmNotificationAlarmRev1")
)
if mibBuilder.loadTexts:
    ciscoEpmNotificationAlarmGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEpmNotificationAlarmGroupRev1.setDescription("The collection of notifications used to indicate managed object status.")


# Agent capabilities


# Module compliance

ciscoEpmNotificationMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 2, 1, 1)
)
ciscoEpmNotificationMIBCompliance.setObjects(
      *(("CISCO-EPM-NOTIFICATION-MIB", "ciscoEpmNotificationObjectsGroup"),
        ("CISCO-EPM-NOTIFICATION-MIB", "ciscoEpmNotificationAlarmGroup"),
        ("CISCO-EPM-NOTIFICATION-MIB", "ciscoEpmAlarmConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoEpmNotificationMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEpmNotificationMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-EPM-NOTIFICATION-MIB. New attributes are included in ciscoEpmNotificationMIBComplianceRev1. Hence this object is deprecated.")

ciscoEpmNotificationMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 311, 2, 1, 1, 2)
)
ciscoEpmNotificationMIBComplianceRev1.setObjects(
      *(("CISCO-EPM-NOTIFICATION-MIB", "ciscoEpmNotificationObjectsGroupRev1"),
        ("CISCO-EPM-NOTIFICATION-MIB", "ciscoEpmNotificationAlarmGroupRev1"),
        ("CISCO-EPM-NOTIFICATION-MIB", "ciscoEpmAlarmConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoEpmNotificationMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEpmNotificationMIBComplianceRev1.setDescription("The compliance statement for entities which implement the CISCO-EPM-NOTIFICATION-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-EPM-NOTIFICATION-MIB",
    **{"ciscoEpmNotificationMIB": ciscoEpmNotificationMIB,
       "ciscoEpmNotificationMIBNotifs": ciscoEpmNotificationMIBNotifs,
       "ciscoEpmNotificationAlarm": ciscoEpmNotificationAlarm,
       "ciscoEpmNotificationAlarmRev1": ciscoEpmNotificationAlarmRev1,
       "ciscoEpmNotificationMIBObjects": ciscoEpmNotificationMIBObjects,
       "cenAlarmData": cenAlarmData,
       "cenAlarmTableMaxLength": cenAlarmTableMaxLength,
       "cenAlarmTable": cenAlarmTable,
       "cenAlarmEntry": cenAlarmEntry,
       "cenAlarmIndex": cenAlarmIndex,
       "cenAlarmVersion": cenAlarmVersion,
       "cenAlarmTimestamp": cenAlarmTimestamp,
       "cenAlarmUpdatedTimestamp": cenAlarmUpdatedTimestamp,
       "cenAlarmInstanceID": cenAlarmInstanceID,
       "cenAlarmStatus": cenAlarmStatus,
       "cenAlarmStatusDefinition": cenAlarmStatusDefinition,
       "cenAlarmType": cenAlarmType,
       "cenAlarmCategory": cenAlarmCategory,
       "cenAlarmCategoryDefinition": cenAlarmCategoryDefinition,
       "cenAlarmServerAddressType": cenAlarmServerAddressType,
       "cenAlarmServerAddress": cenAlarmServerAddress,
       "cenAlarmManagedObjectClass": cenAlarmManagedObjectClass,
       "cenAlarmManagedObjectAddressType": cenAlarmManagedObjectAddressType,
       "cenAlarmManagedObjectAddress": cenAlarmManagedObjectAddress,
       "cenAlarmDescription": cenAlarmDescription,
       "cenAlarmSeverity": cenAlarmSeverity,
       "cenAlarmSeverityDefinition": cenAlarmSeverityDefinition,
       "cenAlarmTriageValue": cenAlarmTriageValue,
       "cenEventIDList": cenEventIDList,
       "cenUserMessage1": cenUserMessage1,
       "cenUserMessage2": cenUserMessage2,
       "cenUserMessage3": cenUserMessage3,
       "cenAlarmMode": cenAlarmMode,
       "cenPartitionNumber": cenPartitionNumber,
       "cenPartitionName": cenPartitionName,
       "cenCustomerIdentification": cenCustomerIdentification,
       "cenCustomerRevision": cenCustomerRevision,
       "cenAlertID": cenAlertID,
       "ciscoEpmNotificationMIBConform": ciscoEpmNotificationMIBConform,
       "ciscoEpmNotificationMIBCompliances": ciscoEpmNotificationMIBCompliances,
       "ciscoEpmNotificationMIBCompliance": ciscoEpmNotificationMIBCompliance,
       "ciscoEpmNotificationMIBComplianceRev1": ciscoEpmNotificationMIBComplianceRev1,
       "ciscoEpmNotificationMIBGroups": ciscoEpmNotificationMIBGroups,
       "ciscoEpmNotificationAlarmGroup": ciscoEpmNotificationAlarmGroup,
       "ciscoEpmNotificationObjectsGroup": ciscoEpmNotificationObjectsGroup,
       "ciscoEpmAlarmConfigGroup": ciscoEpmAlarmConfigGroup,
       "ciscoEpmNotificationAlarmGroupRev1": ciscoEpmNotificationAlarmGroupRev1,
       "ciscoEpmNotificationObjectsGroupRev1": ciscoEpmNotificationObjectsGroupRev1}
)
