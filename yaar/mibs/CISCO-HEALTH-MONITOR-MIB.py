# SNMP MIB module (CISCO-HEALTH-MONITOR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-HEALTH-MONITOR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:31:02 2026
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

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoHealthMonitorMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 243)
)
if mibBuilder.loadTexts:
    ciscoHealthMonitorMIB.setRevisions(
        ("2003-09-12 12:30",)
    )
if mibBuilder.loadTexts:
    ciscoHealthMonitorMIB.setLastUpdated("200309121230Z")
if mibBuilder.loadTexts:
    ciscoHealthMonitorMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoHealthMonitorMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-healthmonitor@cisco.com")
if mibBuilder.loadTexts:
    ciscoHealthMonitorMIB.setDescription("Health Monitor MIB module. The Health Monitor uses a model based on events of varying severity and frequency, and predefined rules, to generate a metric that represents a system's (and its subsystems') level of health. The events are typically internally generated notifications in response to detrimental or correctional changes in the state of the hardware or software of the system. Detrimental events are classified under one of the following severity levels: Catastrophic - Causes or leads to system failure Critical - Major subsystem or functionality failure High - Potential for major impact to important functions Medium - Potential for minor impact to functionality Low - Negligible impact to functionality Whilst correctional events fall under the following classification: Positive - Not a fault event. May cause or lead to the return of functionality This MIB module provides information for tracking occurrences of the above events, and presents the associated health metric for the system and its component subsystems.")


# Types definitions


# TEXTUAL-CONVENTIONS



class HealthLevel(TextualConvention, Gauge32):
    status = "current"
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10000),
    )

    if mibBuilder.loadTexts:
        description = "Reflects the health of a system or subsystem based on system events and predefined rules, expressed as a percentage. The UNITS clause associated with each object will indicate the degree of precision."


# MIB Managed Objects in the order of their OIDs

_CiscoHealthMonitorMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoHealthMonitorMIBNotifs = _CiscoHealthMonitorMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 0)
)
_CiscoHealthMonitorMIBObjects_ObjectIdentity = ObjectIdentity
ciscoHealthMonitorMIBObjects = _CiscoHealthMonitorMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 1)
)
_CiscoHealthMonitorTable_Object = MibTable
ciscoHealthMonitorTable = _CiscoHealthMonitorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoHealthMonitorTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonitorTable.setDescription("This table contains Health Monitor statistics for physical entities and their constituent hardware and/or software subsystems. The Health Monitor statistics present in each row provide information such as the computed health of the indicated subsystem and the number of faults it has experienced.")
_CiscoHealthMonitorEntry_Object = MibTableRow
ciscoHealthMonitorEntry = _CiscoHealthMonitorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 1, 1, 1)
)
ciscoHealthMonitorEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (1, "CISCO-HEALTH-MONITOR-MIB", "ciscoHealthMonitorSubsysName"),
)
if mibBuilder.loadTexts:
    ciscoHealthMonitorEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonitorEntry.setDescription("A Health Monitor statistics entry. The entPhysicalIndex identifies the physical entity (chassis or container), while the ciscoHealthMonitorSubsysName identifies by name the appropriate subsystem for which these statistics apply. If there are other entities such as peer routers or line cards then, in the context of this MIB, these are also defined to be in the same system. If these entities also run an instance of the Health Monitor then the summary information from the distributed Health Monitors is obtained here.")


class _CiscoHealthMonitorSubsysName_Type(SnmpAdminString):
    """Custom type ciscoHealthMonitorSubsysName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 128),
    )


_CiscoHealthMonitorSubsysName_Type.__name__ = "SnmpAdminString"
_CiscoHealthMonitorSubsysName_Object = MibTableColumn
ciscoHealthMonitorSubsysName = _CiscoHealthMonitorSubsysName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 1, 1, 1, 1),
    _CiscoHealthMonitorSubsysName_Type()
)
ciscoHealthMonitorSubsysName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoHealthMonitorSubsysName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonitorSubsysName.setDescription("A textual string containing the name of the hardware or software subsystem. A management station wishing to obtain summary statistics for a physical entity should use a value of 'system' for this object.")
_CiscoHealthMonitorHealth_Type = HealthLevel
_CiscoHealthMonitorHealth_Object = MibTableColumn
ciscoHealthMonitorHealth = _CiscoHealthMonitorHealth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 1, 1, 1, 2),
    _CiscoHealthMonitorHealth_Type()
)
ciscoHealthMonitorHealth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonitorHealth.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonitorHealth.setUnits("0.01 percent")
if mibBuilder.loadTexts:
    ciscoHealthMonitorHealth.setDescription("The computed current health of this subsystem on the specified entity. This health metric is based on predefined rules that specify how the health should be adjusted in response to certain events of varying severity and frequency. As these events are encountered by each subsystem or physical entity, the appropriate rules are applied and the health is modified accordingly.")


class _CiscoHealthMonitorHealthNotifyEnable_Type(TruthValue):
    """Custom type ciscoHealthMonitorHealthNotifyEnable based on TruthValue"""
    defaultValue = 2


_CiscoHealthMonitorHealthNotifyEnable_Type.__name__ = "TruthValue"
_CiscoHealthMonitorHealthNotifyEnable_Object = MibTableColumn
ciscoHealthMonitorHealthNotifyEnable = _CiscoHealthMonitorHealthNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 1, 1, 1, 3),
    _CiscoHealthMonitorHealthNotifyEnable_Type()
)
ciscoHealthMonitorHealthNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoHealthMonitorHealthNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonitorHealthNotifyEnable.setDescription("Enables or disables health level notifications. When set to true(1), the ciscoHealthMonitorHealthLevel notification is enabled. When set to false(0), the ciscoHealthMonitorHealthLevel notification is disabled. If such a notification is desired, it is the responsibility of the management entity to ensure that the SNMP administrative model is configured in such a way as to allow the notification to be delivered.")


class _CiscoHealthMonitorHealthNotifyHighThreshold_Type(HealthLevel):
    """Custom type ciscoHealthMonitorHealthNotifyHighThreshold based on HealthLevel"""
    defaultValue = 10000


_CiscoHealthMonitorHealthNotifyHighThreshold_Type.__name__ = "HealthLevel"
_CiscoHealthMonitorHealthNotifyHighThreshold_Object = MibTableColumn
ciscoHealthMonitorHealthNotifyHighThreshold = _CiscoHealthMonitorHealthNotifyHighThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 1, 1, 1, 4),
    _CiscoHealthMonitorHealthNotifyHighThreshold_Type()
)
ciscoHealthMonitorHealthNotifyHighThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoHealthMonitorHealthNotifyHighThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonitorHealthNotifyHighThreshold.setUnits("0.01 percent")
if mibBuilder.loadTexts:
    ciscoHealthMonitorHealthNotifyHighThreshold.setDescription("Specifies the health level at which a ciscoHealthMonitorHealthLevel notification will be generated for the specified subsystem and entity. A notification will only be generated if the health level had previously reached the low threshold level prior to reaching this high threshold level. Health levels oscillating within the high and the low threshold levels do not generate notifications. A health level going from low threshold (or below) to high threshold (or above) represents a return to normal health for the specified subsystem. Set your optimal health level to this threshold.")


class _CiscoHealthMonitorHealthNotifyLowThreshold_Type(HealthLevel):
    """Custom type ciscoHealthMonitorHealthNotifyLowThreshold based on HealthLevel"""
    defaultValue = 0


_CiscoHealthMonitorHealthNotifyLowThreshold_Type.__name__ = "HealthLevel"
_CiscoHealthMonitorHealthNotifyLowThreshold_Object = MibTableColumn
ciscoHealthMonitorHealthNotifyLowThreshold = _CiscoHealthMonitorHealthNotifyLowThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 1, 1, 1, 5),
    _CiscoHealthMonitorHealthNotifyLowThreshold_Type()
)
ciscoHealthMonitorHealthNotifyLowThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoHealthMonitorHealthNotifyLowThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonitorHealthNotifyLowThreshold.setUnits("0.01 percent")
if mibBuilder.loadTexts:
    ciscoHealthMonitorHealthNotifyLowThreshold.setDescription("Specifies the health level at which a ciscoHealthMonitorHealthLevel notification will be generated for the specified subsystem and entity. A notification will only be generated if the health level had previously reached the high threshold level prior to reaching this low threshold level. Health levels oscillating within the high and the low threshold levels do not generate notifications. A health level going from high threshold (or above) to low threshold (or below) represents a deterioration of the health for the specified subsystem. Set your unacceptable health level to this threshold.")
_CiscoHealthMonitorCatastrophicFaults_Type = Counter32
_CiscoHealthMonitorCatastrophicFaults_Object = MibTableColumn
ciscoHealthMonitorCatastrophicFaults = _CiscoHealthMonitorCatastrophicFaults_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 1, 1, 1, 6),
    _CiscoHealthMonitorCatastrophicFaults_Type()
)
ciscoHealthMonitorCatastrophicFaults.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonitorCatastrophicFaults.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonitorCatastrophicFaults.setDescription("The number of catastrophic faults that have occurred in this subsystem on the specified entity since the system was initialized.")
_CiscoHealthMonitorCriticalFaults_Type = Counter32
_CiscoHealthMonitorCriticalFaults_Object = MibTableColumn
ciscoHealthMonitorCriticalFaults = _CiscoHealthMonitorCriticalFaults_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 1, 1, 1, 7),
    _CiscoHealthMonitorCriticalFaults_Type()
)
ciscoHealthMonitorCriticalFaults.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonitorCriticalFaults.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonitorCriticalFaults.setDescription("The number of critical faults that have occurred in this subsystem on the specified entity since the system was initialized.")
_CiscoHealthMonitorHighSeverityFaults_Type = Counter32
_CiscoHealthMonitorHighSeverityFaults_Object = MibTableColumn
ciscoHealthMonitorHighSeverityFaults = _CiscoHealthMonitorHighSeverityFaults_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 1, 1, 1, 8),
    _CiscoHealthMonitorHighSeverityFaults_Type()
)
ciscoHealthMonitorHighSeverityFaults.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonitorHighSeverityFaults.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonitorHighSeverityFaults.setDescription("The number of high severity faults that have occurred in this subsystem on the specified entity since the system was initialized.")
_CiscoHealthMonitorMediumSeverityFaults_Type = Counter32
_CiscoHealthMonitorMediumSeverityFaults_Object = MibTableColumn
ciscoHealthMonitorMediumSeverityFaults = _CiscoHealthMonitorMediumSeverityFaults_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 1, 1, 1, 9),
    _CiscoHealthMonitorMediumSeverityFaults_Type()
)
ciscoHealthMonitorMediumSeverityFaults.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonitorMediumSeverityFaults.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonitorMediumSeverityFaults.setDescription("The number of medium severity faults that have occurred in this subsystem on the specified entity since the system was initialized.")
_CiscoHealthMonitorLowSeverityFaults_Type = Counter32
_CiscoHealthMonitorLowSeverityFaults_Object = MibTableColumn
ciscoHealthMonitorLowSeverityFaults = _CiscoHealthMonitorLowSeverityFaults_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 1, 1, 1, 10),
    _CiscoHealthMonitorLowSeverityFaults_Type()
)
ciscoHealthMonitorLowSeverityFaults.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonitorLowSeverityFaults.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonitorLowSeverityFaults.setDescription("The number of low severity faults that have occurred in this subsystem on the specified entity since the system was initialized.")
_CiscoHealthMonitorPositiveEvents_Type = Counter32
_CiscoHealthMonitorPositiveEvents_Object = MibTableColumn
ciscoHealthMonitorPositiveEvents = _CiscoHealthMonitorPositiveEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 1, 1, 1, 11),
    _CiscoHealthMonitorPositiveEvents_Type()
)
ciscoHealthMonitorPositiveEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoHealthMonitorPositiveEvents.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonitorPositiveEvents.setDescription("The number of positive events that have occurred in this subsystem on the specified entity since the system was initialized.")
_CiscoHealthMonitorMIBConform_ObjectIdentity = ObjectIdentity
ciscoHealthMonitorMIBConform = _CiscoHealthMonitorMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 2)
)
_CiscoHealthMonitorMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoHealthMonitorMIBCompliances = _CiscoHealthMonitorMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 2, 1)
)
_CiscoHealthMonitorMIBGroups_ObjectIdentity = ObjectIdentity
ciscoHealthMonitorMIBGroups = _CiscoHealthMonitorMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 2, 2)
)

# Managed Objects groups

ciscoHealthMonitorGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 2, 2, 1)
)
ciscoHealthMonitorGroup.setObjects(
      *(("CISCO-HEALTH-MONITOR-MIB", "ciscoHealthMonitorHealth"),
        ("CISCO-HEALTH-MONITOR-MIB", "ciscoHealthMonitorHealthNotifyEnable"),
        ("CISCO-HEALTH-MONITOR-MIB", "ciscoHealthMonitorHealthNotifyHighThreshold"),
        ("CISCO-HEALTH-MONITOR-MIB", "ciscoHealthMonitorHealthNotifyLowThreshold"),
        ("CISCO-HEALTH-MONITOR-MIB", "ciscoHealthMonitorCatastrophicFaults"),
        ("CISCO-HEALTH-MONITOR-MIB", "ciscoHealthMonitorCriticalFaults"),
        ("CISCO-HEALTH-MONITOR-MIB", "ciscoHealthMonitorHighSeverityFaults"),
        ("CISCO-HEALTH-MONITOR-MIB", "ciscoHealthMonitorMediumSeverityFaults"),
        ("CISCO-HEALTH-MONITOR-MIB", "ciscoHealthMonitorLowSeverityFaults"),
        ("CISCO-HEALTH-MONITOR-MIB", "ciscoHealthMonitorPositiveEvents"))
)
if mibBuilder.loadTexts:
    ciscoHealthMonitorGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHealthMonitorGroup.setDescription("The collection of objects providing health information.")


# Notification objects

ciscoHealthMonitorHealthLevel = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 0, 1)
)
ciscoHealthMonitorHealthLevel.setObjects(
    ("CISCO-HEALTH-MONITOR-MIB", "ciscoHealthMonitorHealth")
)
if mibBuilder.loadTexts:
    ciscoHealthMonitorHealthLevel.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoHealthMonitorHealthLevel.setDescription("A ciscoHealthMonitorHealthLevel notification is sent when the health of a subsystem reaches either the ciscoHealthMonitorHealthNotifyLowThreshold or ciscoHealthMonitorHealthNotifyHighThreshold threshold as described above.")


# Notifications groups

ciscoHealthMonitorMIBNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 2, 2, 2)
)
ciscoHealthMonitorMIBNotificationGroup.setObjects(
    ("CISCO-HEALTH-MONITOR-MIB", "ciscoHealthMonitorHealthLevel")
)
if mibBuilder.loadTexts:
    ciscoHealthMonitorMIBNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoHealthMonitorMIBNotificationGroup.setDescription("Set of notifications implemented in this module.")


# Agent capabilities


# Module compliance

ciscoHealthMonitorMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 243, 2, 1, 1)
)
ciscoHealthMonitorMIBCompliance.setObjects(
    ("CISCO-HEALTH-MONITOR-MIB", "ciscoHealthMonitorGroup")
)
if mibBuilder.loadTexts:
    ciscoHealthMonitorMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoHealthMonitorMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Health Monitor MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-HEALTH-MONITOR-MIB",
    **{"HealthLevel": HealthLevel,
       "ciscoHealthMonitorMIB": ciscoHealthMonitorMIB,
       "ciscoHealthMonitorMIBNotifs": ciscoHealthMonitorMIBNotifs,
       "ciscoHealthMonitorHealthLevel": ciscoHealthMonitorHealthLevel,
       "ciscoHealthMonitorMIBObjects": ciscoHealthMonitorMIBObjects,
       "ciscoHealthMonitorTable": ciscoHealthMonitorTable,
       "ciscoHealthMonitorEntry": ciscoHealthMonitorEntry,
       "ciscoHealthMonitorSubsysName": ciscoHealthMonitorSubsysName,
       "ciscoHealthMonitorHealth": ciscoHealthMonitorHealth,
       "ciscoHealthMonitorHealthNotifyEnable": ciscoHealthMonitorHealthNotifyEnable,
       "ciscoHealthMonitorHealthNotifyHighThreshold": ciscoHealthMonitorHealthNotifyHighThreshold,
       "ciscoHealthMonitorHealthNotifyLowThreshold": ciscoHealthMonitorHealthNotifyLowThreshold,
       "ciscoHealthMonitorCatastrophicFaults": ciscoHealthMonitorCatastrophicFaults,
       "ciscoHealthMonitorCriticalFaults": ciscoHealthMonitorCriticalFaults,
       "ciscoHealthMonitorHighSeverityFaults": ciscoHealthMonitorHighSeverityFaults,
       "ciscoHealthMonitorMediumSeverityFaults": ciscoHealthMonitorMediumSeverityFaults,
       "ciscoHealthMonitorLowSeverityFaults": ciscoHealthMonitorLowSeverityFaults,
       "ciscoHealthMonitorPositiveEvents": ciscoHealthMonitorPositiveEvents,
       "ciscoHealthMonitorMIBConform": ciscoHealthMonitorMIBConform,
       "ciscoHealthMonitorMIBCompliances": ciscoHealthMonitorMIBCompliances,
       "ciscoHealthMonitorMIBCompliance": ciscoHealthMonitorMIBCompliance,
       "ciscoHealthMonitorMIBGroups": ciscoHealthMonitorMIBGroups,
       "ciscoHealthMonitorGroup": ciscoHealthMonitorGroup,
       "ciscoHealthMonitorMIBNotificationGroup": ciscoHealthMonitorMIBNotificationGroup}
)
