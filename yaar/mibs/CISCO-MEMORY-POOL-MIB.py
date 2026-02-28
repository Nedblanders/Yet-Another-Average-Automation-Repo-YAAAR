# SNMP MIB module (CISCO-MEMORY-POOL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MEMORY-POOL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:50:12 2026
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

(Percent,) = mibBuilder.importSymbols(
    "CISCO-QOS-PIB-MIB",
    "Percent")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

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

ciscoMemoryPoolMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 48)
)
if mibBuilder.loadTexts:
    ciscoMemoryPoolMIB.setRevisions(
        ("2013-09-18 00:00",
         "2001-07-31 00:00",
         "1996-02-01 00:00")
    )
if mibBuilder.loadTexts:
    ciscoMemoryPoolMIB.setLastUpdated("201309180000Z")
if mibBuilder.loadTexts:
    ciscoMemoryPoolMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMemoryPoolMIB.setContactInfo("Postal: Cisco Systems, Inc. 170 West Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 408 526 4000 E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoMemoryPoolMIB.setDescription("MIB module for monitoring memory pools")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoMemoryPoolTypes(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )

    if mibBuilder.loadTexts:
        description = "Represents the different types of memory pools that may be present in a managed device. Memory pools can be roughly categorized into two groups, predefined pools and dynamic pools. The following pool types are currently predefined: 1: processor memory 2: i/o memory 3: pci memory 4: fast memory 5: multibus memory Dynamic pools will have a pool type value greater than any of the predefined types listed above. Note that only the processor pool is required to be supported by all devices. Support for other pool types is dependent on the device being managed."


# MIB Managed Objects in the order of their OIDs

_CiscoMemoryPoolObjects_ObjectIdentity = ObjectIdentity
ciscoMemoryPoolObjects = _CiscoMemoryPoolObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 1)
)
_CiscoMemoryPoolTable_Object = MibTable
ciscoMemoryPoolTable = _CiscoMemoryPoolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoMemoryPoolTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolTable.setDescription("A table of memory pool monitoring entries.")
_CiscoMemoryPoolEntry_Object = MibTableRow
ciscoMemoryPoolEntry = _CiscoMemoryPoolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 1, 1, 1)
)
ciscoMemoryPoolEntry.setIndexNames(
    (0, "CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolType"),
)
if mibBuilder.loadTexts:
    ciscoMemoryPoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolEntry.setDescription("An entry in the memory pool monitoring table.")
_CiscoMemoryPoolType_Type = CiscoMemoryPoolTypes
_CiscoMemoryPoolType_Object = MibTableColumn
ciscoMemoryPoolType = _CiscoMemoryPoolType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 1, 1, 1, 1),
    _CiscoMemoryPoolType_Type()
)
ciscoMemoryPoolType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMemoryPoolType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolType.setDescription("The type of memory pool for which this entry contains information.")
_CiscoMemoryPoolName_Type = DisplayString
_CiscoMemoryPoolName_Object = MibTableColumn
ciscoMemoryPoolName = _CiscoMemoryPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 1, 1, 1, 2),
    _CiscoMemoryPoolName_Type()
)
ciscoMemoryPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMemoryPoolName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolName.setDescription("A textual name assigned to the memory pool. This object is suitable for output to a human operator, and may also be used to distinguish among the various pool types, especially among dynamic pools.")


class _CiscoMemoryPoolAlternate_Type(Integer32):
    """Custom type ciscoMemoryPoolAlternate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CiscoMemoryPoolAlternate_Type.__name__ = "Integer32"
_CiscoMemoryPoolAlternate_Object = MibTableColumn
ciscoMemoryPoolAlternate = _CiscoMemoryPoolAlternate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 1, 1, 1, 3),
    _CiscoMemoryPoolAlternate_Type()
)
ciscoMemoryPoolAlternate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMemoryPoolAlternate.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolAlternate.setDescription("Indicates whether or not this memory pool has an alternate pool configured. Alternate pools are used for fallback when the current pool runs out of memory. If an instance of this object has a value of zero, then this pool does not have an alternate. Otherwise the value of this object is the same as the value of ciscoMemoryPoolType of the alternate pool.")
_CiscoMemoryPoolValid_Type = TruthValue
_CiscoMemoryPoolValid_Object = MibTableColumn
ciscoMemoryPoolValid = _CiscoMemoryPoolValid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 1, 1, 1, 4),
    _CiscoMemoryPoolValid_Type()
)
ciscoMemoryPoolValid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMemoryPoolValid.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolValid.setDescription("Indicates whether or not the remaining objects in this entry contain accurate data. If an instance of this object has the value false (which in and of itself indicates an internal error condition), the values of the remaining objects in the conceptual row may contain inaccurate information (specifically, the reported values may be less than the actual values).")
_CiscoMemoryPoolUsed_Type = Gauge32
_CiscoMemoryPoolUsed_Object = MibTableColumn
ciscoMemoryPoolUsed = _CiscoMemoryPoolUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 1, 1, 1, 5),
    _CiscoMemoryPoolUsed_Type()
)
ciscoMemoryPoolUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMemoryPoolUsed.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolUsed.setUnits("bytes")
if mibBuilder.loadTexts:
    ciscoMemoryPoolUsed.setDescription("Indicates the number of bytes from the memory pool that are currently in use by applications on the managed device.")
_CiscoMemoryPoolFree_Type = Gauge32
_CiscoMemoryPoolFree_Object = MibTableColumn
ciscoMemoryPoolFree = _CiscoMemoryPoolFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 1, 1, 1, 6),
    _CiscoMemoryPoolFree_Type()
)
ciscoMemoryPoolFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMemoryPoolFree.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolFree.setUnits("bytes")
if mibBuilder.loadTexts:
    ciscoMemoryPoolFree.setDescription("Indicates the number of bytes from the memory pool that are currently unused on the managed device. Note that the sum of ciscoMemoryPoolUsed and ciscoMemoryPoolFree is the total amount of memory in the pool")
_CiscoMemoryPoolLargestFree_Type = Gauge32
_CiscoMemoryPoolLargestFree_Object = MibTableColumn
ciscoMemoryPoolLargestFree = _CiscoMemoryPoolLargestFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 1, 1, 1, 7),
    _CiscoMemoryPoolLargestFree_Type()
)
ciscoMemoryPoolLargestFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMemoryPoolLargestFree.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolLargestFree.setUnits("bytes")
if mibBuilder.loadTexts:
    ciscoMemoryPoolLargestFree.setDescription("Indicates the largest number of contiguous bytes from the memory pool that are currently unused on the managed device.")
_CiscoMemoryPoolLowMemoryNotifThreshold_Type = Percent
_CiscoMemoryPoolLowMemoryNotifThreshold_Object = MibTableColumn
ciscoMemoryPoolLowMemoryNotifThreshold = _CiscoMemoryPoolLowMemoryNotifThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 1, 1, 1, 8),
    _CiscoMemoryPoolLowMemoryNotifThreshold_Type()
)
ciscoMemoryPoolLowMemoryNotifThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoMemoryPoolLowMemoryNotifThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolLowMemoryNotifThreshold.setDescription("This object is used to indicate the threshold value in percentage of free memory remaining in a memory pool. If the free memory available goes below this threshold value and if ciscoMemoryPoolLowMemoryNotifEnable is set to 'true', ciscoMemoryPoolLowMemoryNotif will be generated. When the available free memory comes back to the threshold value ciscoMemoryPoolLowMemoryRecoveryNotif will be generated.")
_CiscoMemoryPoolUtilizationTable_Object = MibTable
ciscoMemoryPoolUtilizationTable = _CiscoMemoryPoolUtilizationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 1, 2)
)
if mibBuilder.loadTexts:
    ciscoMemoryPoolUtilizationTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolUtilizationTable.setDescription("A table of memory pool utilization entries. Each of the objects provides a general idea of how much of the memory pool has been used over a given period of time. It is determined as a weighted decaying average.")
_CiscoMemoryPoolUtilizationEntry_Object = MibTableRow
ciscoMemoryPoolUtilizationEntry = _CiscoMemoryPoolUtilizationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ciscoMemoryPoolUtilizationEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolUtilizationEntry.setDescription("An entry in the memory pool utilization table.")
_CiscoMemoryPoolUtilization1Min_Type = Percent
_CiscoMemoryPoolUtilization1Min_Object = MibTableColumn
ciscoMemoryPoolUtilization1Min = _CiscoMemoryPoolUtilization1Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 1, 2, 1, 1),
    _CiscoMemoryPoolUtilization1Min_Type()
)
ciscoMemoryPoolUtilization1Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMemoryPoolUtilization1Min.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolUtilization1Min.setDescription("This is the memory pool utilization for 1 minute.")
_CiscoMemoryPoolUtilization5Min_Type = Percent
_CiscoMemoryPoolUtilization5Min_Object = MibTableColumn
ciscoMemoryPoolUtilization5Min = _CiscoMemoryPoolUtilization5Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 1, 2, 1, 2),
    _CiscoMemoryPoolUtilization5Min_Type()
)
ciscoMemoryPoolUtilization5Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMemoryPoolUtilization5Min.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolUtilization5Min.setDescription("This is the memory pool utilization for 5 minutes.")
_CiscoMemoryPoolUtilization10Min_Type = Percent
_CiscoMemoryPoolUtilization10Min_Object = MibTableColumn
ciscoMemoryPoolUtilization10Min = _CiscoMemoryPoolUtilization10Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 1, 2, 1, 3),
    _CiscoMemoryPoolUtilization10Min_Type()
)
ciscoMemoryPoolUtilization10Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMemoryPoolUtilization10Min.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolUtilization10Min.setDescription("This is the memory pool utilization for 10 minutes.")
_CiscoMemoryPoolLowMemoryNotifEnable_Type = TruthValue
_CiscoMemoryPoolLowMemoryNotifEnable_Object = MibScalar
ciscoMemoryPoolLowMemoryNotifEnable = _CiscoMemoryPoolLowMemoryNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 1, 3),
    _CiscoMemoryPoolLowMemoryNotifEnable_Type()
)
ciscoMemoryPoolLowMemoryNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoMemoryPoolLowMemoryNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolLowMemoryNotifEnable.setDescription("This object is used to enable or disable the generation of notification when the available memory in the system has fallen below ciscoMemoryPoolLowMemoryNotifThreshold and on recovery. Setting this object to 'true' will generate ciscoMemoryPoolLowMemoryNotif and ciscoMemoryPoolLowMemoryRecoveryNotif. Setting this object to 'false' will disable the generation of ciscoMemoryPoolLowMemoryNotif and ciscoMemoryPoolLowMemoryRecoveryNotif.")
_CiscoMemoryPoolNotifications_ObjectIdentity = ObjectIdentity
ciscoMemoryPoolNotifications = _CiscoMemoryPoolNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 2)
)
_CiscoMemoryPoolMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoMemoryPoolMIBNotificationPrefix = _CiscoMemoryPoolMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 2, 0)
)
_CiscoMemoryPoolConformance_ObjectIdentity = ObjectIdentity
ciscoMemoryPoolConformance = _CiscoMemoryPoolConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 3)
)
_CiscoMemoryPoolCompliances_ObjectIdentity = ObjectIdentity
ciscoMemoryPoolCompliances = _CiscoMemoryPoolCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 3, 1)
)
_CiscoMemoryPoolGroups_ObjectIdentity = ObjectIdentity
ciscoMemoryPoolGroups = _CiscoMemoryPoolGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 3, 2)
)
ciscoMemoryPoolEntry.registerAugmentions(
    ("CISCO-MEMORY-POOL-MIB",
     "ciscoMemoryPoolUtilizationEntry")
)
ciscoMemoryPoolUtilizationEntry.setIndexNames(*ciscoMemoryPoolEntry.getIndexNames())

# Managed Objects groups

ciscoMemoryPoolGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 3, 2, 1)
)
ciscoMemoryPoolGroup.setObjects(
      *(("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolName"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolAlternate"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolValid"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolUsed"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolFree"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolLargestFree"))
)
if mibBuilder.loadTexts:
    ciscoMemoryPoolGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoMemoryPoolGroup.setDescription("A collection of objects providing memory pool monitoring.")

ciscoMemoryPoolUtilizationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 3, 2, 2)
)
ciscoMemoryPoolUtilizationGroup.setObjects(
      *(("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolUtilization1Min"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolUtilization5Min"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolUtilization10Min"))
)
if mibBuilder.loadTexts:
    ciscoMemoryPoolUtilizationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolUtilizationGroup.setDescription("An optional group providing a collection of memory pool utilization objects.")

ciscoMemoryPoolNotificationCtrlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 3, 2, 4)
)
ciscoMemoryPoolNotificationCtrlGroup.setObjects(
    ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolLowMemoryNotifEnable")
)
if mibBuilder.loadTexts:
    ciscoMemoryPoolNotificationCtrlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolNotificationCtrlGroup.setDescription("A collection of all the notification control objects.")

ciscoMemoryPoolGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 3, 2, 5)
)
ciscoMemoryPoolGroupRev1.setObjects(
      *(("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolName"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolAlternate"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolValid"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolUsed"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolFree"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolLargestFree"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolLowMemoryNotifThreshold"))
)
if mibBuilder.loadTexts:
    ciscoMemoryPoolGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMemoryPoolGroupRev1.setDescription("A collection of objects providing memory pool monitoring.")


# Notification objects

ciscoMemoryPoolLowMemoryNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 2, 0, 1)
)
ciscoMemoryPoolLowMemoryNotif.setObjects(
      *(("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolName"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolUsed"))
)
if mibBuilder.loadTexts:
    ciscoMemoryPoolLowMemoryNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMemoryPoolLowMemoryNotif.setDescription("This notification is generated when the percentage of free memory in the system has fallen below ciscoMemoryPoolLowMemoryNotifThreshold and when the value of ciscoMemoryPoolLowMemoryNotifEnable is set to 'true'. ciscoMemoryPoolName indicates the name of the memory pool for which the notification is being generated. ciscoMemoryPoolUsed indicates the used memory in bytes for the memory pool.")

ciscoMemoryPoolLowMemoryRecoveryNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 2, 0, 2)
)
ciscoMemoryPoolLowMemoryRecoveryNotif.setObjects(
      *(("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolName"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolUsed"))
)
if mibBuilder.loadTexts:
    ciscoMemoryPoolLowMemoryRecoveryNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMemoryPoolLowMemoryRecoveryNotif.setDescription("This notification is generated when the percentage of free memory in the system has returned to ciscoMemoryPoolLowMemoryNotifThreshold after suffering from a low memory. This notification is generated when the value of ciscoMemoryPoolLowMemoryNotifEnable is set to 'true'. This notification is generated as a recovery notification for ciscoMemoryPoolLowMemoryNotif. ciscoMemoryPoolName indicates the name of the memory pool for which the notification is being generated. ciscoMemoryPoolUsed indicates the used memory in bytes for the memory pool.")


# Notifications groups

ciscoMemoryPoolNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 3, 2, 3)
)
ciscoMemoryPoolNotificationGroup.setObjects(
      *(("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolLowMemoryNotif"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolLowMemoryRecoveryNotif"))
)
if mibBuilder.loadTexts:
    ciscoMemoryPoolNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMemoryPoolNotificationGroup.setDescription("A collection of all the notifications supported in the CISCO-MEMORY-POOL-MIB.")


# Agent capabilities


# Module compliance

ciscoMemoryPoolCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 3, 1, 1)
)
ciscoMemoryPoolCompliance.setObjects(
    ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolGroup")
)
if mibBuilder.loadTexts:
    ciscoMemoryPoolCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoMemoryPoolCompliance.setDescription("The compliance statement for entities which implement the Cisco Memory Pool MIB")

ciscoMemoryPoolComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 3, 1, 2)
)
ciscoMemoryPoolComplianceRev1.setObjects(
      *(("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolGroup"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolUtilizationGroup"))
)
if mibBuilder.loadTexts:
    ciscoMemoryPoolComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoMemoryPoolComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco Memory Pool MIB")

ciscoMemoryPoolComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 48, 3, 1, 3)
)
ciscoMemoryPoolComplianceRev2.setObjects(
      *(("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolGroupRev1"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolUtilizationGroup"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolNotificationGroup"),
        ("CISCO-MEMORY-POOL-MIB", "ciscoMemoryPoolNotificationCtrlGroup"))
)
if mibBuilder.loadTexts:
    ciscoMemoryPoolComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMemoryPoolComplianceRev2.setDescription("The compliance statement for entities which implement the Cisco Memory Pool MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MEMORY-POOL-MIB",
    **{"CiscoMemoryPoolTypes": CiscoMemoryPoolTypes,
       "ciscoMemoryPoolMIB": ciscoMemoryPoolMIB,
       "ciscoMemoryPoolObjects": ciscoMemoryPoolObjects,
       "ciscoMemoryPoolTable": ciscoMemoryPoolTable,
       "ciscoMemoryPoolEntry": ciscoMemoryPoolEntry,
       "ciscoMemoryPoolType": ciscoMemoryPoolType,
       "ciscoMemoryPoolName": ciscoMemoryPoolName,
       "ciscoMemoryPoolAlternate": ciscoMemoryPoolAlternate,
       "ciscoMemoryPoolValid": ciscoMemoryPoolValid,
       "ciscoMemoryPoolUsed": ciscoMemoryPoolUsed,
       "ciscoMemoryPoolFree": ciscoMemoryPoolFree,
       "ciscoMemoryPoolLargestFree": ciscoMemoryPoolLargestFree,
       "ciscoMemoryPoolLowMemoryNotifThreshold": ciscoMemoryPoolLowMemoryNotifThreshold,
       "ciscoMemoryPoolUtilizationTable": ciscoMemoryPoolUtilizationTable,
       "ciscoMemoryPoolUtilizationEntry": ciscoMemoryPoolUtilizationEntry,
       "ciscoMemoryPoolUtilization1Min": ciscoMemoryPoolUtilization1Min,
       "ciscoMemoryPoolUtilization5Min": ciscoMemoryPoolUtilization5Min,
       "ciscoMemoryPoolUtilization10Min": ciscoMemoryPoolUtilization10Min,
       "ciscoMemoryPoolLowMemoryNotifEnable": ciscoMemoryPoolLowMemoryNotifEnable,
       "ciscoMemoryPoolNotifications": ciscoMemoryPoolNotifications,
       "ciscoMemoryPoolMIBNotificationPrefix": ciscoMemoryPoolMIBNotificationPrefix,
       "ciscoMemoryPoolLowMemoryNotif": ciscoMemoryPoolLowMemoryNotif,
       "ciscoMemoryPoolLowMemoryRecoveryNotif": ciscoMemoryPoolLowMemoryRecoveryNotif,
       "ciscoMemoryPoolConformance": ciscoMemoryPoolConformance,
       "ciscoMemoryPoolCompliances": ciscoMemoryPoolCompliances,
       "ciscoMemoryPoolCompliance": ciscoMemoryPoolCompliance,
       "ciscoMemoryPoolComplianceRev1": ciscoMemoryPoolComplianceRev1,
       "ciscoMemoryPoolComplianceRev2": ciscoMemoryPoolComplianceRev2,
       "ciscoMemoryPoolGroups": ciscoMemoryPoolGroups,
       "ciscoMemoryPoolGroup": ciscoMemoryPoolGroup,
       "ciscoMemoryPoolUtilizationGroup": ciscoMemoryPoolUtilizationGroup,
       "ciscoMemoryPoolNotificationGroup": ciscoMemoryPoolNotificationGroup,
       "ciscoMemoryPoolNotificationCtrlGroup": ciscoMemoryPoolNotificationCtrlGroup,
       "ciscoMemoryPoolGroupRev1": ciscoMemoryPoolGroupRev1}
)
