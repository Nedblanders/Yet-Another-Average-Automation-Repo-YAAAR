# SNMP MIB module (CISCO-MODULE-AUTO-SHUTDOWN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MODULE-AUTO-SHUTDOWN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:51:45 2026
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

(entPhysicalIndex,
 entPhysicalModelName,
 entPhysicalName) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex",
    "entPhysicalModelName",
    "entPhysicalName")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoModuleAutoShutdownMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 386)
)
if mibBuilder.loadTexts:
    ciscoModuleAutoShutdownMIB.setRevisions(
        ("2008-03-12 00:00",
         "2003-12-29 00:00")
    )
if mibBuilder.loadTexts:
    ciscoModuleAutoShutdownMIB.setLastUpdated("200803120000Z")
if mibBuilder.loadTexts:
    ciscoModuleAutoShutdownMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoModuleAutoShutdownMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoModuleAutoShutdownMIB.setDescription("The CISCO-MODULE-AUTO-SHUTDOWN-MIB is used to configure the module automatic shutdown feature. Modules will be reset by the system when they become faulty. The module auto shutdown feature will shutdown such faulty modules when the resets occur too often. Once the modules are shutdown by this feature, they will stay shutdown until the administrator manually brings them back up. This will prevent the system from constantly resetting the faulty modules. This MIB module also covers the system initiated action occuring on a module.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoModuleAutoShutSysAction(TextualConvention, Integer32):
    status = "current"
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
        *(("other", 1),
          ("reset", 2),
          ("powerCycle", 3),
          ("powerDown", 4))
    )

    if mibBuilder.loadTexts:
        description = "The type of system initiated action. Valid values are: other(1): none of the below. reset(2): reset the module. powerCycle(3): power cycle the module. powerDown(4): power down the module."


# MIB Managed Objects in the order of their OIDs

_CmasMIBNotifs_ObjectIdentity = ObjectIdentity
cmasMIBNotifs = _CmasMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 0)
)
_CmasMIBObjects_ObjectIdentity = ObjectIdentity
cmasMIBObjects = _CmasMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 1)
)
_CmasGlobal_ObjectIdentity = ObjectIdentity
cmasGlobal = _CmasGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 1, 1)
)
_CmasFrequency_Type = Unsigned32
_CmasFrequency_Object = MibScalar
cmasFrequency = _CmasFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 1, 1, 1),
    _CmasFrequency_Type()
)
cmasFrequency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmasFrequency.setStatus("current")
if mibBuilder.loadTexts:
    cmasFrequency.setDescription("This indicates the threshold of the number of times the system can reset a faulty module, within the period specified by 'cmasPeriod'. Once the number of these system initiated resets exceeds this threshold, the module auto shutdown feature will shut down the module.")
_CmasPeriod_Type = Unsigned32
_CmasPeriod_Object = MibScalar
cmasPeriod = _CmasPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 1, 1, 2),
    _CmasPeriod_Type()
)
cmasPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmasPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cmasPeriod.setUnits("minutes")
if mibBuilder.loadTexts:
    cmasPeriod.setDescription("This indicates the period of time over which the number of system initiated module resets is monitored. In order for the module to be automatically shutdown, the number of times the system must reset the module has to exceed cmasFreqency times, in a span of cmasPeriod.")
_CmasNotifObjects_ObjectIdentity = ObjectIdentity
cmasNotifObjects = _CmasNotifObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 1, 2)
)


class _CmasMIBEnableNotification_Type(TruthValue):
    """Custom type cmasMIBEnableNotification based on TruthValue"""
    defaultValue = 2


_CmasMIBEnableNotification_Type.__name__ = "TruthValue"
_CmasMIBEnableNotification_Object = MibScalar
cmasMIBEnableNotification = _CmasMIBEnableNotification_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 1, 2, 1),
    _CmasMIBEnableNotification_Type()
)
cmasMIBEnableNotification.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmasMIBEnableNotification.setStatus("current")
if mibBuilder.loadTexts:
    cmasMIBEnableNotification.setDescription("This object indicates whether the system produces the cmasModuleAutoShutdown notification.")


class _CmasModuleSysActionNotifEnable_Type(TruthValue):
    """Custom type cmasModuleSysActionNotifEnable based on TruthValue"""
    defaultValue = 2


_CmasModuleSysActionNotifEnable_Type.__name__ = "TruthValue"
_CmasModuleSysActionNotifEnable_Object = MibScalar
cmasModuleSysActionNotifEnable = _CmasModuleSysActionNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 1, 2, 2),
    _CmasModuleSysActionNotifEnable_Type()
)
cmasModuleSysActionNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmasModuleSysActionNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cmasModuleSysActionNotifEnable.setDescription("This object indicates whether the system produces the cmasModuleSysActionNotif notification.")
_CmasModule_ObjectIdentity = ObjectIdentity
cmasModule = _CmasModule_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 1, 3)
)
_CmasModuleTable_Object = MibTable
cmasModuleTable = _CmasModuleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cmasModuleTable.setStatus("current")
if mibBuilder.loadTexts:
    cmasModuleTable.setDescription("This table contains information regarding the module auto shutdown feature.")
_CmasModuleEntry_Object = MibTableRow
cmasModuleEntry = _CmasModuleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 1, 3, 1, 1)
)
cmasModuleEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cmasModuleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmasModuleEntry.setDescription("This entry contains information about the module auto shutdown feature. Each entry represents whether the feature is enabled, the number of resets, the last reset reason and the last reset time. Each entry is applicable for the modules capable of this feature and are identified by 'entPhysicalIndex' with entPhysicalClass value 'module'.")
_CmasModuleEnable_Type = TruthValue
_CmasModuleEnable_Object = MibTableColumn
cmasModuleEnable = _CmasModuleEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 1, 3, 1, 1, 1),
    _CmasModuleEnable_Type()
)
cmasModuleEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmasModuleEnable.setStatus("current")
if mibBuilder.loadTexts:
    cmasModuleEnable.setDescription("This object enables or disables the auto shutdown feature on a module. When the object is true(1), auto shutdown is enabled for that module. The feature will start monitoring system initiated module resets, and initiate a shutdown operation on the module if the number of resets, cmasModuleNumResets, exceeds the cmasFrequency within the previous cmasPeriod of time. When the object is false(2), auto shutdown is disabled for that module.")
_CmasModuleNumResets_Type = Gauge32
_CmasModuleNumResets_Object = MibTableColumn
cmasModuleNumResets = _CmasModuleNumResets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 1, 3, 1, 1, 2),
    _CmasModuleNumResets_Type()
)
cmasModuleNumResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmasModuleNumResets.setStatus("current")
if mibBuilder.loadTexts:
    cmasModuleNumResets.setDescription("This indicates the number of system initiated module resets that have occurred. This does not include user initiated module resets.")
_CmasModuleLastResetReason_Type = SnmpAdminString
_CmasModuleLastResetReason_Object = MibTableColumn
cmasModuleLastResetReason = _CmasModuleLastResetReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 1, 3, 1, 1, 3),
    _CmasModuleLastResetReason_Type()
)
cmasModuleLastResetReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmasModuleLastResetReason.setStatus("current")
if mibBuilder.loadTexts:
    cmasModuleLastResetReason.setDescription("This object identifies the reason for the last module reset initiated by the system. This object will contain a zero-length string if no such resets have occurred.")
_CmasModuleLastResetTime_Type = DateAndTime
_CmasModuleLastResetTime_Object = MibTableColumn
cmasModuleLastResetTime = _CmasModuleLastResetTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 1, 3, 1, 1, 4),
    _CmasModuleLastResetTime_Type()
)
cmasModuleLastResetTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmasModuleLastResetTime.setStatus("current")
if mibBuilder.loadTexts:
    cmasModuleLastResetTime.setDescription("This object corresponds to the date and time when the last system initiated module reset occurred. This object will contain 0-1-1,00:00:00:0 if no system initiated resets have occurred.")
_CmasModuleSysActionObjects_ObjectIdentity = ObjectIdentity
cmasModuleSysActionObjects = _CmasModuleSysActionObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 1, 4)
)
_CmasModuleSysAction_Type = CiscoModuleAutoShutSysAction
_CmasModuleSysAction_Object = MibScalar
cmasModuleSysAction = _CmasModuleSysAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 1, 4, 1),
    _CmasModuleSysAction_Type()
)
cmasModuleSysAction.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmasModuleSysAction.setStatus("current")
if mibBuilder.loadTexts:
    cmasModuleSysAction.setDescription("This object identifies the system initiated action which is applied to a module.")
_CmasModuleSysActionReason_Type = SnmpAdminString
_CmasModuleSysActionReason_Object = MibScalar
cmasModuleSysActionReason = _CmasModuleSysActionReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 1, 4, 2),
    _CmasModuleSysActionReason_Type()
)
cmasModuleSysActionReason.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmasModuleSysActionReason.setStatus("current")
if mibBuilder.loadTexts:
    cmasModuleSysActionReason.setDescription("This object identifies the reason of system initiated action which is applied to a module.")
_CmasMIBConformance_ObjectIdentity = ObjectIdentity
cmasMIBConformance = _CmasMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 2)
)
_CmasMIBCompliances_ObjectIdentity = ObjectIdentity
cmasMIBCompliances = _CmasMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 2, 1)
)
_CmasMIBGroups_ObjectIdentity = ObjectIdentity
cmasMIBGroups = _CmasMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 2, 2)
)

# Managed Objects groups

cmasModuleGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 2, 2, 1)
)
cmasModuleGroup.setObjects(
      *(("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasFrequency"),
        ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasPeriod"),
        ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasModuleEnable"),
        ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasModuleNumResets"),
        ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasModuleLastResetReason"),
        ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasModuleLastResetTime"))
)
if mibBuilder.loadTexts:
    cmasModuleGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmasModuleGroup.setDescription("A collection of objects which are used to configure as well as show information regarding the module auto shutdown feature.")

cmasNotificationEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 2, 2, 2)
)
cmasNotificationEnableGroup.setObjects(
    ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasMIBEnableNotification")
)
if mibBuilder.loadTexts:
    cmasNotificationEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmasNotificationEnableGroup.setDescription("A collection of objects which are used to enable notifications.")

cmasModuleSysActionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 2, 2, 4)
)
cmasModuleSysActionGroup.setObjects(
      *(("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasModuleSysActionNotifEnable"),
        ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasModuleSysAction"),
        ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasModuleSysActionReason"))
)
if mibBuilder.loadTexts:
    cmasModuleSysActionGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmasModuleSysActionGroup.setDescription("A collection of objects which are related with the notification cmasModuleSysActionNotif. They are either used to enable and disable this notification or included in this notification PDU.")


# Notification objects

cmasModuleAutoShutdown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 0, 1)
)
cmasModuleAutoShutdown.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("ENTITY-MIB", "entPhysicalModelName"),
        ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasModuleNumResets"),
        ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasModuleLastResetReason"))
)
if mibBuilder.loadTexts:
    cmasModuleAutoShutdown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmasModuleAutoShutdown.setDescription("This notification is generated when the module auto shutdown feature shuts down a module.")

cmasModuleSysActionNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 0, 2)
)
cmasModuleSysActionNotif.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("ENTITY-MIB", "entPhysicalModelName"),
        ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasModuleSysAction"),
        ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasModuleSysActionReason"))
)
if mibBuilder.loadTexts:
    cmasModuleSysActionNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmasModuleSysActionNotif.setDescription("This notification is generated when a system initiated action occurs on a module.")


# Notifications groups

cmasNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 2, 2, 3)
)
cmasNotificationsGroup.setObjects(
    ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasModuleAutoShutdown")
)
if mibBuilder.loadTexts:
    cmasNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmasNotificationsGroup.setDescription("A collection of notifications for the module auto shutdown feature.")

cmasNotificationsGroup2 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 2, 2, 5)
)
cmasNotificationsGroup2.setObjects(
    ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasModuleSysActionNotif")
)
if mibBuilder.loadTexts:
    cmasNotificationsGroup2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmasNotificationsGroup2.setDescription("A collection of notifications for the system initiated module action feature.")


# Agent capabilities


# Module compliance

cmasMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 2, 1, 1)
)
cmasMIBCompliance.setObjects(
      *(("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasModuleGroup"),
        ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasNotificationEnableGroup"),
        ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasNotificationsGroup"))
)
if mibBuilder.loadTexts:
    cmasMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmasMIBCompliance.setDescription("The compliance statement for the CISCO-MODULE-AUTO-SHUTDOWN-MIB")

cmasMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 386, 2, 1, 2)
)
cmasMIBCompliance2.setObjects(
      *(("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasModuleGroup"),
        ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasNotificationEnableGroup"),
        ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasNotificationsGroup"),
        ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasModuleSysActionGroup"),
        ("CISCO-MODULE-AUTO-SHUTDOWN-MIB", "cmasNotificationsGroup2"))
)
if mibBuilder.loadTexts:
    cmasMIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmasMIBCompliance2.setDescription("The compliance statement for the CISCO-MODULE-AUTO-SHUTDOWN-MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MODULE-AUTO-SHUTDOWN-MIB",
    **{"CiscoModuleAutoShutSysAction": CiscoModuleAutoShutSysAction,
       "ciscoModuleAutoShutdownMIB": ciscoModuleAutoShutdownMIB,
       "cmasMIBNotifs": cmasMIBNotifs,
       "cmasModuleAutoShutdown": cmasModuleAutoShutdown,
       "cmasModuleSysActionNotif": cmasModuleSysActionNotif,
       "cmasMIBObjects": cmasMIBObjects,
       "cmasGlobal": cmasGlobal,
       "cmasFrequency": cmasFrequency,
       "cmasPeriod": cmasPeriod,
       "cmasNotifObjects": cmasNotifObjects,
       "cmasMIBEnableNotification": cmasMIBEnableNotification,
       "cmasModuleSysActionNotifEnable": cmasModuleSysActionNotifEnable,
       "cmasModule": cmasModule,
       "cmasModuleTable": cmasModuleTable,
       "cmasModuleEntry": cmasModuleEntry,
       "cmasModuleEnable": cmasModuleEnable,
       "cmasModuleNumResets": cmasModuleNumResets,
       "cmasModuleLastResetReason": cmasModuleLastResetReason,
       "cmasModuleLastResetTime": cmasModuleLastResetTime,
       "cmasModuleSysActionObjects": cmasModuleSysActionObjects,
       "cmasModuleSysAction": cmasModuleSysAction,
       "cmasModuleSysActionReason": cmasModuleSysActionReason,
       "cmasMIBConformance": cmasMIBConformance,
       "cmasMIBCompliances": cmasMIBCompliances,
       "cmasMIBCompliance": cmasMIBCompliance,
       "cmasMIBCompliance2": cmasMIBCompliance2,
       "cmasMIBGroups": cmasMIBGroups,
       "cmasModuleGroup": cmasModuleGroup,
       "cmasNotificationEnableGroup": cmasNotificationEnableGroup,
       "cmasNotificationsGroup": cmasNotificationsGroup,
       "cmasModuleSysActionGroup": cmasModuleSysActionGroup,
       "cmasNotificationsGroup2": cmasNotificationsGroup2}
)
