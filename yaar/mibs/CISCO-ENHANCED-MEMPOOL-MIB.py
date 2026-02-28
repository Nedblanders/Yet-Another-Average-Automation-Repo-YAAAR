# SNMP MIB module (CISCO-ENHANCED-MEMPOOL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENHANCED-MEMPOOL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:14:43 2026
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

(CounterBasedGauge64,) = mibBuilder.importSymbols(
    "HCNUM-TC",
    "CounterBasedGauge64")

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

(AutonomousType,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "AutonomousType",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoEnhancedMemPoolMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 221)
)
if mibBuilder.loadTexts:
    ciscoEnhancedMemPoolMIB.setRevisions(
        ("2008-12-05 00:00",
         "2008-05-07 00:00",
         "2003-02-24 00:00",
         "2001-06-05 00:00")
    )
if mibBuilder.loadTexts:
    ciscoEnhancedMemPoolMIB.setLastUpdated("200812050000Z")
if mibBuilder.loadTexts:
    ciscoEnhancedMemPoolMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEnhancedMemPoolMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-memory@cisco.com")
if mibBuilder.loadTexts:
    ciscoEnhancedMemPoolMIB.setDescription("New MIB module for monitoring the memory pools of all physical entities on a managed system.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CempMemPoolIndex(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "A unique value, greater than zero, for each memory pool in a particular physical entity. It is recommended that values are assigned contiguously starting from 1 such that the index will be unique within a particular physical entity."


class CempMemPoolIndexOrNone(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is an extension of the CempMemPoolIndex. The latter defines a value greater than zero to identify a memory pool in a particular physical entity. This extension permits the additional value of zero. The value zero is object-specific and must therefore be defined as part of the description of any object which uses this syntax. Examples of the usage of zero might include situations where memory pool was unknown, or when none or all memory pools need to be referenced."


class CempMemPoolTypes(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("processorMemory", 2),
          ("ioMemory", 3),
          ("pciMemory", 4),
          ("fastMemory", 5),
          ("multibusMemory", 6),
          ("interruptStackMemory", 7),
          ("processStackMemory", 8),
          ("localExceptionMemory", 9),
          ("virtualMemory", 10),
          ("reservedMemory", 11),
          ("imageMemory", 12),
          ("asicMemory", 13),
          ("posixMemory", 14))
    )

    if mibBuilder.loadTexts:
        description = "Represents the different types of memory pools that may be present in a managed device. Note that only the processor pool is required to be supported by all devices. Support for other pool types is dependent on the device being managed. processorMemory - processor associated heap memory. ioMemory - shared memory for buffer data and controller descriptor blocks. pciMemory - Peripheral Component Interconnect bus memory which is visible to all devices on the PCI buses in a platform. fastMemory - memory defined by the particular platform for speed critical applications. multibusMemory - memory present on some platforms that is used as a fallback pool. interruptStackMemory - memory for allocating interrupt stacks. It is usually allocated from heap. processStackMemory - memory for allocating process stacks. It is usually allocated from heap. localExceptionMemory - memory reserved for processing a system core dump. virtualMemory - memory used to increase available RAM. reservedMemory - memory used for packet headers, particle headers and particles. imageMemory - memory which corresponds to the image file system. asicMemory - Application Specific Integrated Circuit memory. posixMemory - Heap memory associated with posix style processes in ion."


class CempMemBufferPoolIndex(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A unique value, greater than zero, for each buffer pool in the memory pool on a physical entity. It is recommended that values are assigned contiguously starting from 1 such that the index will be unique within a physical entity. Note that the index does not overlap among different memory pools."


# MIB Managed Objects in the order of their OIDs

_CempMIBNotifications_ObjectIdentity = ObjectIdentity
cempMIBNotifications = _CempMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 0)
)
_CempMIBObjects_ObjectIdentity = ObjectIdentity
cempMIBObjects = _CempMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1)
)
_CempMemPool_ObjectIdentity = ObjectIdentity
cempMemPool = _CempMemPool_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1)
)
_CempMemPoolTable_Object = MibTable
cempMemPoolTable = _CempMemPoolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cempMemPoolTable.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolTable.setDescription("A table of memory pool monitoring entries for all physical entities on a managed system.")
_CempMemPoolEntry_Object = MibTableRow
cempMemPoolEntry = _CempMemPoolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1)
)
cempMemPoolEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolIndex"),
)
if mibBuilder.loadTexts:
    cempMemPoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolEntry.setDescription("An entry in the memory pool monitoring table.")
_CempMemPoolIndex_Type = CempMemPoolIndex
_CempMemPoolIndex_Object = MibTableColumn
cempMemPoolIndex = _CempMemPoolIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 1),
    _CempMemPoolIndex_Type()
)
cempMemPoolIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cempMemPoolIndex.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolIndex.setDescription("Within each physical entity, the unique value greater than zero, used to represent each memory pool. It is recommended that values are assigned contiguously starting from 1.")
_CempMemPoolType_Type = CempMemPoolTypes
_CempMemPoolType_Object = MibTableColumn
cempMemPoolType = _CempMemPoolType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 2),
    _CempMemPoolType_Type()
)
cempMemPoolType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolType.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolType.setDescription("The type of memory pool for which this entry contains information.")
_CempMemPoolName_Type = SnmpAdminString
_CempMemPoolName_Object = MibTableColumn
cempMemPoolName = _CempMemPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 3),
    _CempMemPoolName_Type()
)
cempMemPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolName.setDescription("A textual name assigned to the memory pool. This object is suitable for output to a human operator, and may also be used to distinguish among the various pool types.")
_CempMemPoolPlatformMemory_Type = AutonomousType
_CempMemPoolPlatformMemory_Object = MibTableColumn
cempMemPoolPlatformMemory = _CempMemPoolPlatformMemory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 4),
    _CempMemPoolPlatformMemory_Type()
)
cempMemPoolPlatformMemory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolPlatformMemory.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolPlatformMemory.setDescription("An indication of the platform-specific memory pool type. The associated instance of cempMemPoolType is used to indicate the general type of memory pool. If no platform specific memory hardware type identifier exists for this physical entity, or the value is unknown by this agent, then the value { 0 0 } is returned.")
_CempMemPoolAlternate_Type = CempMemPoolIndexOrNone
_CempMemPoolAlternate_Object = MibTableColumn
cempMemPoolAlternate = _CempMemPoolAlternate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 5),
    _CempMemPoolAlternate_Type()
)
cempMemPoolAlternate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolAlternate.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolAlternate.setDescription("Indicates whether or not this memory pool has an alternate pool configured. Alternate pools are used for fallback when the current pool runs out of memory. If an instance of this object has a value of zero, then this pool does not have an alternate. Otherwise the value of this object is the same as the value of cempMemPoolType of the alternate pool.")
_CempMemPoolValid_Type = TruthValue
_CempMemPoolValid_Object = MibTableColumn
cempMemPoolValid = _CempMemPoolValid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 6),
    _CempMemPoolValid_Type()
)
cempMemPoolValid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolValid.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolValid.setDescription("Indicates whether or not cempMemPoolUsed, cempMemPoolFree, cempMemPoolLargestFree and cempMemPoolLowestFree in this entry contain accurate data. If an instance of this object has the value false (which in and of itself indicates an internal error condition), the values of these objects in the conceptual row may contain inaccurate information (specifically, the reported values may be less than the actual values).")
_CempMemPoolUsed_Type = Gauge32
_CempMemPoolUsed_Object = MibTableColumn
cempMemPoolUsed = _CempMemPoolUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 7),
    _CempMemPoolUsed_Type()
)
cempMemPoolUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolUsed.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolUsed.setUnits("bytes")
if mibBuilder.loadTexts:
    cempMemPoolUsed.setDescription("Indicates the number of bytes from the memory pool that are currently in use by applications on the physical entity.")
_CempMemPoolFree_Type = Gauge32
_CempMemPoolFree_Object = MibTableColumn
cempMemPoolFree = _CempMemPoolFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 8),
    _CempMemPoolFree_Type()
)
cempMemPoolFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolFree.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolFree.setUnits("bytes")
if mibBuilder.loadTexts:
    cempMemPoolFree.setDescription("Indicates the number of bytes from the memory pool that are currently unused on the physical entity. Note that the sum of cempMemPoolUsed and cempMemPoolFree is the total amount of memory in the pool")
_CempMemPoolLargestFree_Type = Gauge32
_CempMemPoolLargestFree_Object = MibTableColumn
cempMemPoolLargestFree = _CempMemPoolLargestFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 9),
    _CempMemPoolLargestFree_Type()
)
cempMemPoolLargestFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolLargestFree.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolLargestFree.setUnits("bytes")
if mibBuilder.loadTexts:
    cempMemPoolLargestFree.setDescription("Indicates the largest number of contiguous bytes from the memory pool that are currently unused on the physical entity.")
_CempMemPoolLowestFree_Type = Gauge32
_CempMemPoolLowestFree_Object = MibTableColumn
cempMemPoolLowestFree = _CempMemPoolLowestFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 10),
    _CempMemPoolLowestFree_Type()
)
cempMemPoolLowestFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolLowestFree.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolLowestFree.setUnits("bytes")
if mibBuilder.loadTexts:
    cempMemPoolLowestFree.setDescription("The lowest amount of available memory in the memory pool recorded at any time during the operation of the system.")
_CempMemPoolUsedLowWaterMark_Type = Gauge32
_CempMemPoolUsedLowWaterMark_Object = MibTableColumn
cempMemPoolUsedLowWaterMark = _CempMemPoolUsedLowWaterMark_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 11),
    _CempMemPoolUsedLowWaterMark_Type()
)
cempMemPoolUsedLowWaterMark.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolUsedLowWaterMark.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolUsedLowWaterMark.setDescription("Indicates the lowest number of bytes from the memory pool that have been used by applications on the physical entity since sysUpTime.Similarly,the Used High Watermark indicates the largest number of bytes from the memory pool that have been used by applications on the physical entity since sysUpTime.This can be derived as follows: Used High Watermark = cempMemPoolUsed + cempMemPoolFree - cempMemPoolLowestFree.")
_CempMemPoolAllocHit_Type = Counter32
_CempMemPoolAllocHit_Object = MibTableColumn
cempMemPoolAllocHit = _CempMemPoolAllocHit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 12),
    _CempMemPoolAllocHit_Type()
)
cempMemPoolAllocHit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolAllocHit.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolAllocHit.setDescription("Indicates the number of successful allocations from the memory pool")
_CempMemPoolAllocMiss_Type = Counter32
_CempMemPoolAllocMiss_Object = MibTableColumn
cempMemPoolAllocMiss = _CempMemPoolAllocMiss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 13),
    _CempMemPoolAllocMiss_Type()
)
cempMemPoolAllocMiss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolAllocMiss.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolAllocMiss.setDescription("Indicates the number of unsuccessful allocations from the memory pool")
_CempMemPoolFreeHit_Type = Counter32
_CempMemPoolFreeHit_Object = MibTableColumn
cempMemPoolFreeHit = _CempMemPoolFreeHit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 14),
    _CempMemPoolFreeHit_Type()
)
cempMemPoolFreeHit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolFreeHit.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolFreeHit.setDescription("Indicates the number of successful frees/ deallocations from the memory pool")
_CempMemPoolFreeMiss_Type = Counter32
_CempMemPoolFreeMiss_Object = MibTableColumn
cempMemPoolFreeMiss = _CempMemPoolFreeMiss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 15),
    _CempMemPoolFreeMiss_Type()
)
cempMemPoolFreeMiss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolFreeMiss.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolFreeMiss.setDescription("Indicates the number of unsuccessful attempts to free/deallocate memory from the memory pool. For example, this could be due to ownership errors where the application that did not assign the memory is trying to free it.")
_CempMemPoolShared_Type = Gauge32
_CempMemPoolShared_Object = MibTableColumn
cempMemPoolShared = _CempMemPoolShared_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 16),
    _CempMemPoolShared_Type()
)
cempMemPoolShared.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolShared.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolShared.setUnits("bytes")
if mibBuilder.loadTexts:
    cempMemPoolShared.setDescription("Indicates the number of bytes from the memory pool that are currently shared on the physical entity.")
_CempMemPoolUsedOvrflw_Type = Gauge32
_CempMemPoolUsedOvrflw_Object = MibTableColumn
cempMemPoolUsedOvrflw = _CempMemPoolUsedOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 17),
    _CempMemPoolUsedOvrflw_Type()
)
cempMemPoolUsedOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolUsedOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolUsedOvrflw.setUnits("bytes")
if mibBuilder.loadTexts:
    cempMemPoolUsedOvrflw.setDescription("This object represents the upper 32-bits of cempMemPoolUsed. This object needs to be supported only if the used bytes in the memory pool exceeds 32-bits, otherwise this object value would be set to 0.")
_CempMemPoolHCUsed_Type = CounterBasedGauge64
_CempMemPoolHCUsed_Object = MibTableColumn
cempMemPoolHCUsed = _CempMemPoolHCUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 18),
    _CempMemPoolHCUsed_Type()
)
cempMemPoolHCUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolHCUsed.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolHCUsed.setUnits("bytes")
if mibBuilder.loadTexts:
    cempMemPoolHCUsed.setDescription("Indicates the number of bytes from the memory pool that are currently in use by applications on the physical entity. This object is a 64-bit version of cempMemPoolUsed.")
_CempMemPoolFreeOvrflw_Type = Gauge32
_CempMemPoolFreeOvrflw_Object = MibTableColumn
cempMemPoolFreeOvrflw = _CempMemPoolFreeOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 19),
    _CempMemPoolFreeOvrflw_Type()
)
cempMemPoolFreeOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolFreeOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolFreeOvrflw.setUnits("bytes")
if mibBuilder.loadTexts:
    cempMemPoolFreeOvrflw.setDescription("This object represents the upper 32-bits of cempMemPoolFree. This object needs to be supported only if the unused bytes in the memory pool exceeds 32-bits, otherwise this object value would be set to 0.")
_CempMemPoolHCFree_Type = CounterBasedGauge64
_CempMemPoolHCFree_Object = MibTableColumn
cempMemPoolHCFree = _CempMemPoolHCFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 20),
    _CempMemPoolHCFree_Type()
)
cempMemPoolHCFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolHCFree.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolHCFree.setUnits("bytes")
if mibBuilder.loadTexts:
    cempMemPoolHCFree.setDescription("Indicates the number of bytes from the memory pool that are currently unused on the physical entity. This object is a 64-bit version of cempMemPoolFree.")
_CempMemPoolLargestFreeOvrflw_Type = Gauge32
_CempMemPoolLargestFreeOvrflw_Object = MibTableColumn
cempMemPoolLargestFreeOvrflw = _CempMemPoolLargestFreeOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 21),
    _CempMemPoolLargestFreeOvrflw_Type()
)
cempMemPoolLargestFreeOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolLargestFreeOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolLargestFreeOvrflw.setUnits("bytes")
if mibBuilder.loadTexts:
    cempMemPoolLargestFreeOvrflw.setDescription("This object represents the upper 32-bits of cempMemPoolLargestFree. This object needs to be supported only if the value of cempMemPoolLargestFree exceeds 32-bits, otherwise this object value would be set to 0.")
_CempMemPoolHCLargestFree_Type = CounterBasedGauge64
_CempMemPoolHCLargestFree_Object = MibTableColumn
cempMemPoolHCLargestFree = _CempMemPoolHCLargestFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 22),
    _CempMemPoolHCLargestFree_Type()
)
cempMemPoolHCLargestFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolHCLargestFree.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolHCLargestFree.setUnits("bytes")
if mibBuilder.loadTexts:
    cempMemPoolHCLargestFree.setDescription("Indicates the largest number of contiguous bytes from the memory pool that are currently unused on the physical entity. This object is a 64-bit version of cempMemPoolLargestFree.")
_CempMemPoolLowestFreeOvrflw_Type = Gauge32
_CempMemPoolLowestFreeOvrflw_Object = MibTableColumn
cempMemPoolLowestFreeOvrflw = _CempMemPoolLowestFreeOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 23),
    _CempMemPoolLowestFreeOvrflw_Type()
)
cempMemPoolLowestFreeOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolLowestFreeOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolLowestFreeOvrflw.setUnits("bytes")
if mibBuilder.loadTexts:
    cempMemPoolLowestFreeOvrflw.setDescription("This object represents the upper 32-bits of cempMemPoolLowestFree. This object needs to be supported only if the value of cempMemPoolLowestFree exceeds 32-bits, otherwise this object value would be set to 0.")
_CempMemPoolHCLowestFree_Type = CounterBasedGauge64
_CempMemPoolHCLowestFree_Object = MibTableColumn
cempMemPoolHCLowestFree = _CempMemPoolHCLowestFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 24),
    _CempMemPoolHCLowestFree_Type()
)
cempMemPoolHCLowestFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolHCLowestFree.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolHCLowestFree.setUnits("bytes")
if mibBuilder.loadTexts:
    cempMemPoolHCLowestFree.setDescription("The lowest amount of available memory in the memory pool recorded at any time during the operation of the system. This object is a 64-bit version of cempMemPoolLowestFree.")
_CempMemPoolUsedLowWaterMarkOvrflw_Type = Gauge32
_CempMemPoolUsedLowWaterMarkOvrflw_Object = MibTableColumn
cempMemPoolUsedLowWaterMarkOvrflw = _CempMemPoolUsedLowWaterMarkOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 25),
    _CempMemPoolUsedLowWaterMarkOvrflw_Type()
)
cempMemPoolUsedLowWaterMarkOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolUsedLowWaterMarkOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolUsedLowWaterMarkOvrflw.setUnits("bytes")
if mibBuilder.loadTexts:
    cempMemPoolUsedLowWaterMarkOvrflw.setDescription("This object represents the upper 32-bits of cempMemPoolUsedLowWaterMark. This object needs to be supported only if the value of cempMemPoolUsedLowWaterMark exceeds 32-bits, otherwise this object value would be set to 0.")
_CempMemPoolHCUsedLowWaterMark_Type = CounterBasedGauge64
_CempMemPoolHCUsedLowWaterMark_Object = MibTableColumn
cempMemPoolHCUsedLowWaterMark = _CempMemPoolHCUsedLowWaterMark_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 26),
    _CempMemPoolHCUsedLowWaterMark_Type()
)
cempMemPoolHCUsedLowWaterMark.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolHCUsedLowWaterMark.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolHCUsedLowWaterMark.setUnits("bytes")
if mibBuilder.loadTexts:
    cempMemPoolHCUsedLowWaterMark.setDescription("Indicates the lowest number of bytes from the memory pool that have been used by applications on the physical entity since sysUpTime. This object is a 64-bit version of cempMemPoolUsedLowWaterMark.")
_CempMemPoolSharedOvrflw_Type = Gauge32
_CempMemPoolSharedOvrflw_Object = MibTableColumn
cempMemPoolSharedOvrflw = _CempMemPoolSharedOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 27),
    _CempMemPoolSharedOvrflw_Type()
)
cempMemPoolSharedOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolSharedOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolSharedOvrflw.setUnits("bytes")
if mibBuilder.loadTexts:
    cempMemPoolSharedOvrflw.setDescription("This object represents the upper 32-bits of cempMemPoolShared. This object needs to be supported only if the value of cempMemPoolShared exceeds 32-bits, otherwise this object value would be set to 0.")
_CempMemPoolHCShared_Type = CounterBasedGauge64
_CempMemPoolHCShared_Object = MibTableColumn
cempMemPoolHCShared = _CempMemPoolHCShared_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 1, 1, 28),
    _CempMemPoolHCShared_Type()
)
cempMemPoolHCShared.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemPoolHCShared.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolHCShared.setUnits("bytes")
if mibBuilder.loadTexts:
    cempMemPoolHCShared.setDescription("Indicates the number of bytes from the memory pool that are currently shared on the physical entity. This object is a 64-bit version of cempMemPoolShared.")
_CempMemBufferPoolTable_Object = MibTable
cempMemBufferPoolTable = _CempMemBufferPoolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cempMemBufferPoolTable.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferPoolTable.setDescription("Entries in this table define entities (buffer pools in this case) which are contained in an entity (memory pool) defined by an entry from cempMemPoolTable. -- Basic Pool Architecture -- 1)Pools are classified as being either Static or Dynamic. Static pools make no attempt to increase the number of buffers contained within them if the number of free buffers (cempMemBufferFree) are less than the number of minimum buffers (cempMemBufferMin). With Dynamic pools, the pool attempts to meet the demands of its users. 2)Buffers in a pool are classified as being either Permanent or Temporary. Permanent buffers, as their name suggests, are always in the pool and are never destroyed unless the number of permanent buffers (cempMemBufferPermanent) is changed. Temporary buffers are transient buffers that are created in dynamic pools whenever the free count (cempMemBufferFree) of buffers in the pool drops below the minimum (cempMemBufferMin). 3)Buffers pools are classified as either Public or Private. Public pools are available for all users to allocate buffers from. Private pools are primarily used by interface drivers.")
_CempMemBufferPoolEntry_Object = MibTableRow
cempMemBufferPoolEntry = _CempMemBufferPoolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1)
)
cempMemBufferPoolEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferPoolIndex"),
)
if mibBuilder.loadTexts:
    cempMemBufferPoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferPoolEntry.setDescription("This contains all the memory buffer pool configurations object values. The entPhysicalIndex identifies the entity on which memory buffer pools are present.")
_CempMemBufferPoolIndex_Type = CempMemBufferPoolIndex
_CempMemBufferPoolIndex_Object = MibTableColumn
cempMemBufferPoolIndex = _CempMemBufferPoolIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 1),
    _CempMemBufferPoolIndex_Type()
)
cempMemBufferPoolIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cempMemBufferPoolIndex.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferPoolIndex.setDescription("Within a physical entity, a unique value used to represent each buffer pool.")
_CempMemBufferMemPoolIndex_Type = CempMemPoolIndex
_CempMemBufferMemPoolIndex_Object = MibTableColumn
cempMemBufferMemPoolIndex = _CempMemBufferMemPoolIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 2),
    _CempMemBufferMemPoolIndex_Type()
)
cempMemBufferMemPoolIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferMemPoolIndex.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferMemPoolIndex.setDescription("This index corresponds to the memory pool (with cemMemPoolIndex as index in cempMemPoolTable) from which buffers are allocated.")
_CempMemBufferName_Type = SnmpAdminString
_CempMemBufferName_Object = MibTableColumn
cempMemBufferName = _CempMemBufferName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 3),
    _CempMemBufferName_Type()
)
cempMemBufferName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferName.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferName.setDescription("A textual name assigned to the buffer pool. This object is suitable for output to a human operator, and may also be used to distinguish among the various buffer types. For example: 'Small', 'Big', 'Serial0/1' etc.")
_CempMemBufferDynamic_Type = TruthValue
_CempMemBufferDynamic_Object = MibTableColumn
cempMemBufferDynamic = _CempMemBufferDynamic_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 4),
    _CempMemBufferDynamic_Type()
)
cempMemBufferDynamic.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferDynamic.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferDynamic.setDescription("Boolean poolDynamic; if TRUE, the number of buffers in the pool is adjusted (adding more packet buffers or deleting excesses) dynamically by the background process. If FALSE, the number of buffers in the pool is never adjusted, even if it falls below the minimum, or to zero.")
_CempMemBufferSize_Type = Unsigned32
_CempMemBufferSize_Object = MibTableColumn
cempMemBufferSize = _CempMemBufferSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 5),
    _CempMemBufferSize_Type()
)
cempMemBufferSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cempMemBufferSize.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cempMemBufferSize.setDescription("Indicates the size of buffer element in number of bytes on the physical entity.")
_CempMemBufferMin_Type = Unsigned32
_CempMemBufferMin_Object = MibTableColumn
cempMemBufferMin = _CempMemBufferMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 6),
    _CempMemBufferMin_Type()
)
cempMemBufferMin.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cempMemBufferMin.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferMin.setDescription("Indicates the minimum number of free buffers allowed in the buffer pool or low-water mark (lwm). For example of its usage : If cempMemBufferFree < cempMemBufferMin & pool is dynamic, then signal for growth of particular buffer pool.")
_CempMemBufferMax_Type = Unsigned32
_CempMemBufferMax_Object = MibTableColumn
cempMemBufferMax = _CempMemBufferMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 7),
    _CempMemBufferMax_Type()
)
cempMemBufferMax.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cempMemBufferMax.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferMax.setDescription("Indicates the maximum number of free buffers allowed in the buffer pool or high-water mark (hwm). For example of its usage : If cempMemBufferFree > cempMemBufferMax & pool is dynamic, then signal for trim of particular buffer pool.")
_CempMemBufferPermanent_Type = Unsigned32
_CempMemBufferPermanent_Object = MibTableColumn
cempMemBufferPermanent = _CempMemBufferPermanent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 8),
    _CempMemBufferPermanent_Type()
)
cempMemBufferPermanent.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cempMemBufferPermanent.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferPermanent.setDescription("Indicates the total number of permanent buffers in the pool on the physical entity.")
_CempMemBufferTransient_Type = Unsigned32
_CempMemBufferTransient_Object = MibTableColumn
cempMemBufferTransient = _CempMemBufferTransient_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 9),
    _CempMemBufferTransient_Type()
)
cempMemBufferTransient.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cempMemBufferTransient.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferTransient.setDescription("Indicates the initial number of temporary buffers in the pool on the physical entity. This object instructs the system to create this many number of temporary extra buffers, just after a system restart. A change in this object will be effective only after a system restart.")
_CempMemBufferTotal_Type = Gauge32
_CempMemBufferTotal_Object = MibTableColumn
cempMemBufferTotal = _CempMemBufferTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 10),
    _CempMemBufferTotal_Type()
)
cempMemBufferTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferTotal.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferTotal.setDescription("Indicates the total number of buffers (include allocated and free buffers) in the buffer pool on the physical entity.")
_CempMemBufferFree_Type = Gauge32
_CempMemBufferFree_Object = MibTableColumn
cempMemBufferFree = _CempMemBufferFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 11),
    _CempMemBufferFree_Type()
)
cempMemBufferFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferFree.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferFree.setDescription("Indicates the current number of free buffers in the buffer pool on the physical entity. Note that the cempMemBufferFree is less than or equal to cempMemBufferTotal.")
_CempMemBufferHit_Type = Counter32
_CempMemBufferHit_Object = MibTableColumn
cempMemBufferHit = _CempMemBufferHit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 12),
    _CempMemBufferHit_Type()
)
cempMemBufferHit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferHit.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferHit.setDescription("Indicates the number of buffers successfully allocated from the buffer pool.")
_CempMemBufferMiss_Type = Counter32
_CempMemBufferMiss_Object = MibTableColumn
cempMemBufferMiss = _CempMemBufferMiss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 13),
    _CempMemBufferMiss_Type()
)
cempMemBufferMiss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferMiss.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferMiss.setDescription("Indicates the number of times a buffer has been requested, but no buffers were available in the buffer pool, or when there were fewer than min buffers(cempMemBufferMin) in the buffer pool. Note : For interface pools, a miss is actually a fall back to its corresponding public buffer pool.")
_CempMemBufferFreeHit_Type = Counter32
_CempMemBufferFreeHit_Object = MibTableColumn
cempMemBufferFreeHit = _CempMemBufferFreeHit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 14),
    _CempMemBufferFreeHit_Type()
)
cempMemBufferFreeHit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferFreeHit.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferFreeHit.setDescription("Indicates the number of successful frees/deallocations from the buffer pool.")
_CempMemBufferFreeMiss_Type = Counter32
_CempMemBufferFreeMiss_Object = MibTableColumn
cempMemBufferFreeMiss = _CempMemBufferFreeMiss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 15),
    _CempMemBufferFreeMiss_Type()
)
cempMemBufferFreeMiss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferFreeMiss.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferFreeMiss.setDescription("Indicates the number of unsuccessful attempts to free/deallocate a buffer from the buffer pool. For example, this could be due to ownership errors where the application that did not assign the buffer is trying to free it.")
_CempMemBufferPermChange_Type = Integer32
_CempMemBufferPermChange_Object = MibTableColumn
cempMemBufferPermChange = _CempMemBufferPermChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 16),
    _CempMemBufferPermChange_Type()
)
cempMemBufferPermChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferPermChange.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferPermChange.setDescription("This value is the difference of the desired number of permanent buffer & total number of permanent buffers present in the pool. A positive value of this object tells the number of buffers needed & a negative value of the object tells the extra number of buffers in the pool.")
_CempMemBufferPeak_Type = Counter32
_CempMemBufferPeak_Object = MibTableColumn
cempMemBufferPeak = _CempMemBufferPeak_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 17),
    _CempMemBufferPeak_Type()
)
cempMemBufferPeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferPeak.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferPeak.setDescription("Indicates the peak number of buffers in pool on the physical entity.")
_CempMemBufferPeakTime_Type = TimeStamp
_CempMemBufferPeakTime_Object = MibTableColumn
cempMemBufferPeakTime = _CempMemBufferPeakTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 18),
    _CempMemBufferPeakTime_Type()
)
cempMemBufferPeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferPeakTime.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferPeakTime.setDescription("Indicates the time of most recent change in the peak number of buffers (cempMemBufferPeak object) in the pool.")
_CempMemBufferTrim_Type = Counter32
_CempMemBufferTrim_Object = MibTableColumn
cempMemBufferTrim = _CempMemBufferTrim_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 19),
    _CempMemBufferTrim_Type()
)
cempMemBufferTrim.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferTrim.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferTrim.setDescription("The number of buffers that have been trimmed from the pool when the number of free buffers (cempMemBufferFree) exceeded the number of max allowed buffers(cempMemBufferMax).")
_CempMemBufferGrow_Type = Counter32
_CempMemBufferGrow_Object = MibTableColumn
cempMemBufferGrow = _CempMemBufferGrow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 20),
    _CempMemBufferGrow_Type()
)
cempMemBufferGrow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferGrow.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferGrow.setDescription("The number of buffers that have been created in the pool when the number of free buffers(cempMemBufferFree) was less than minimum(cempMemBufferMix).")
_CempMemBufferFailures_Type = Counter32
_CempMemBufferFailures_Object = MibTableColumn
cempMemBufferFailures = _CempMemBufferFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 21),
    _CempMemBufferFailures_Type()
)
cempMemBufferFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferFailures.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferFailures.setDescription("The number of failures to grant a buffer to a requester due to reasons other than insufficient memory. For example, in systems where there are different execution contexts, it may be too expensive to create new buffers when running in certain contexts. In those cases it may be preferable to fail the request.")
_CempMemBufferNoStorage_Type = Counter32
_CempMemBufferNoStorage_Object = MibTableColumn
cempMemBufferNoStorage = _CempMemBufferNoStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 2, 1, 22),
    _CempMemBufferNoStorage_Type()
)
cempMemBufferNoStorage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferNoStorage.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferNoStorage.setDescription("The number of times the system tried to create new buffers, but could not due to insufficient free memory in the system.")
_CempMemBufferCachePoolTable_Object = MibTable
cempMemBufferCachePoolTable = _CempMemBufferCachePoolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cempMemBufferCachePoolTable.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferCachePoolTable.setDescription("A table that lists the cache buffer pools configured on a managed system. 1)To provide a noticeable performance boost, Cache Pool can be used. A Cache Pool is effectively a lookaside list of free buffers that can be accessed quickly. Cache Pool is tied to Buffer Pool. 2)Cache pools can optionally have a threshold value on the number of cache buffers used in a pool. This can provide flow control management by having a implementation specific approach such as invoking a vector when pool cache rises above the optional threshold set for it on creation.")
_CempMemBufferCachePoolEntry_Object = MibTableRow
cempMemBufferCachePoolEntry = _CempMemBufferCachePoolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 3, 1)
)
cempMemBufferCachePoolEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferPoolIndex"),
)
if mibBuilder.loadTexts:
    cempMemBufferCachePoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferCachePoolEntry.setDescription("Each entry represents one of the cache buffer pools available in the system and it contains the parameters configured for it. Note : cempMemBufferCachePoolTable has a sparse dependency with cempMemBufferPoolTable (i.e all the entires in cempMemBufferPoolTable need not have an entry in cempMemBufferCachePoolTable.")
_CempMemBufferCacheSize_Type = Unsigned32
_CempMemBufferCacheSize_Object = MibTableColumn
cempMemBufferCacheSize = _CempMemBufferCacheSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 3, 1, 1),
    _CempMemBufferCacheSize_Type()
)
cempMemBufferCacheSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferCacheSize.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferCacheSize.setDescription("Indicates the number of buffers in the cache pool on the physical entity.")
_CempMemBufferCacheTotal_Type = Gauge32
_CempMemBufferCacheTotal_Object = MibTableColumn
cempMemBufferCacheTotal = _CempMemBufferCacheTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 3, 1, 2),
    _CempMemBufferCacheTotal_Type()
)
cempMemBufferCacheTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferCacheTotal.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferCacheTotal.setDescription("Indicates the maximum number of free buffers allowed in the cache pool.")
_CempMemBufferCacheUsed_Type = Gauge32
_CempMemBufferCacheUsed_Object = MibTableColumn
cempMemBufferCacheUsed = _CempMemBufferCacheUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 3, 1, 3),
    _CempMemBufferCacheUsed_Type()
)
cempMemBufferCacheUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferCacheUsed.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferCacheUsed.setDescription("Indicates the number of cache buffers from the pool that are currently used on the physical entity. Note that the cempMemBufferCacheUsed is less than or equal to cempMemBufferCacheTotal.")
_CempMemBufferCacheHit_Type = Counter32
_CempMemBufferCacheHit_Object = MibTableColumn
cempMemBufferCacheHit = _CempMemBufferCacheHit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 3, 1, 4),
    _CempMemBufferCacheHit_Type()
)
cempMemBufferCacheHit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferCacheHit.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferCacheHit.setDescription("Indicates the number of buffers successfully allocated from the cache pool.")
_CempMemBufferCacheMiss_Type = Counter32
_CempMemBufferCacheMiss_Object = MibTableColumn
cempMemBufferCacheMiss = _CempMemBufferCacheMiss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 3, 1, 5),
    _CempMemBufferCacheMiss_Type()
)
cempMemBufferCacheMiss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferCacheMiss.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferCacheMiss.setDescription("Indicates the number of times a buffer has been requested, but no buffers were available in the cache pool.")
_CempMemBufferCacheThreshold_Type = Gauge32
_CempMemBufferCacheThreshold_Object = MibTableColumn
cempMemBufferCacheThreshold = _CempMemBufferCacheThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 3, 1, 6),
    _CempMemBufferCacheThreshold_Type()
)
cempMemBufferCacheThreshold.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferCacheThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferCacheThreshold.setDescription("Indicates the threshold limit for number of cache buffers used(cempMemBufferCacheUsed).")
_CempMemBufferCacheThresholdCount_Type = Counter32
_CempMemBufferCacheThresholdCount_Object = MibTableColumn
cempMemBufferCacheThresholdCount = _CempMemBufferCacheThresholdCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 1, 3, 1, 7),
    _CempMemBufferCacheThresholdCount_Type()
)
cempMemBufferCacheThresholdCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cempMemBufferCacheThresholdCount.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferCacheThresholdCount.setDescription("Indicates how many times the number of cache buffers used(cempMemBufferCacheUsed) has crossed the threshold value(cempMemBufferCacheThreshold).")
_CempNotificationConfig_ObjectIdentity = ObjectIdentity
cempNotificationConfig = _CempNotificationConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 2)
)


class _CempMemBufferNotifyEnabled_Type(TruthValue):
    """Custom type cempMemBufferNotifyEnabled based on TruthValue"""
    defaultValue = 2


_CempMemBufferNotifyEnabled_Type.__name__ = "TruthValue"
_CempMemBufferNotifyEnabled_Object = MibScalar
cempMemBufferNotifyEnabled = _CempMemBufferNotifyEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 1, 2, 1),
    _CempMemBufferNotifyEnabled_Type()
)
cempMemBufferNotifyEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cempMemBufferNotifyEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferNotifyEnabled.setDescription("This variable controls generation of the cempMemBufferNotify. When this variable is 'true', generation of cempMemBufferNotify is enabled. When this variable is 'false', generation of cempMemBufferNotify is disabled.")
_CempMIBConformance_ObjectIdentity = ObjectIdentity
cempMIBConformance = _CempMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 3)
)
_CempMIBCompliances_ObjectIdentity = ObjectIdentity
cempMIBCompliances = _CempMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 3, 1)
)
_CempMIBGroups_ObjectIdentity = ObjectIdentity
cempMIBGroups = _CempMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 3, 2)
)

# Managed Objects groups

cempMemPoolGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 3, 2, 1)
)
cempMemPoolGroup.setObjects(
      *(("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolType"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolName"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolValid"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolUsed"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolFree"))
)
if mibBuilder.loadTexts:
    cempMemPoolGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cempMemPoolGroup.setDescription("A collection of objects providing memory pool monitoring.")

cempMemPoolExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 3, 2, 2)
)
cempMemPoolExtGroup.setObjects(
      *(("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolPlatformMemory"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolAlternate"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolLargestFree"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolLowestFree"))
)
if mibBuilder.loadTexts:
    cempMemPoolExtGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cempMemPoolExtGroup.setDescription("A collection of objects providing additional memory pool information. This group is deprecated as new objects cempMemPoolUsedLowWaterMark, cempMemPoolAllocHit, cempMemPoolAllocMiss, cempMemPoolFreeHit, cempMemPool are being added. A new group cempMemPoolExtGroupRev1 is being added in it's place.")

cempMemBufferGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 3, 2, 3)
)
cempMemBufferGroup.setObjects(
      *(("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferMemPoolIndex"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferName"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferDynamic"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferSize"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferMin"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferMax"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferPermanent"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferTransient"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferTotal"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferFree"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferHit"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferMiss"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferFreeHit"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferFreeMiss"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferPermChange"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferPeak"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferPeakTime"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferTrim"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferGrow"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferFailures"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferNoStorage"))
)
if mibBuilder.loadTexts:
    cempMemBufferGroup.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferGroup.setDescription("A collection of objects providing memory buffer pool monitoring.")

cempMemBufferExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 3, 2, 4)
)
cempMemBufferExtGroup.setObjects(
      *(("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferCacheSize"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferCacheTotal"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferCacheUsed"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferCacheHit"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferCacheMiss"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferCacheThreshold"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferCacheThresholdCount"))
)
if mibBuilder.loadTexts:
    cempMemBufferExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferExtGroup.setDescription("A collection of objects providing additional memory buffer pool monitoring.")

cempMemBufferNotifyEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 3, 2, 5)
)
cempMemBufferNotifyEnableGroup.setObjects(
    ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferNotifyEnabled")
)
if mibBuilder.loadTexts:
    cempMemBufferNotifyEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cempMemBufferNotifyEnableGroup.setDescription("A group of objects related to enabling notifications.")

cempMemPoolExtGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 3, 2, 7)
)
cempMemPoolExtGroupRev1.setObjects(
      *(("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolPlatformMemory"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolAlternate"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolLargestFree"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolLowestFree"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolUsedLowWaterMark"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolAllocHit"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolAllocMiss"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolFreeHit"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolFreeMiss"))
)
if mibBuilder.loadTexts:
    cempMemPoolExtGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolExtGroupRev1.setDescription("A group of objects providing additional memory pool information.This group deprecates cempMemPoolExtGroup.")

cempMemPoolGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 3, 2, 8)
)
cempMemPoolGroupRev1.setObjects(
      *(("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolType"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolName"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolValid"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolUsed"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolFree"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolShared"))
)
if mibBuilder.loadTexts:
    cempMemPoolGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolGroupRev1.setDescription("A collection of objects providing memory pool monitoring. This group deprecates cempMemPoolGroup.")

cempMemPoolHCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 3, 2, 9)
)
cempMemPoolHCGroup.setObjects(
      *(("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolHCUsed"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolHCFree"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolHCLargestFree"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolHCLowestFree"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolHCUsedLowWaterMark"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolHCShared"))
)
if mibBuilder.loadTexts:
    cempMemPoolHCGroup.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolHCGroup.setDescription("A collection of High Capacity(HC) objects providing memory pool monitoring.")

cempMemPoolOvrflwGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 3, 2, 10)
)
cempMemPoolOvrflwGroup.setObjects(
      *(("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolUsedOvrflw"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolFreeOvrflw"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolLargestFreeOvrflw"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolLowestFreeOvrflw"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolUsedLowWaterMarkOvrflw"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolSharedOvrflw"))
)
if mibBuilder.loadTexts:
    cempMemPoolOvrflwGroup.setStatus("current")
if mibBuilder.loadTexts:
    cempMemPoolOvrflwGroup.setDescription("A collection of Overflow (Ovrflw) objects providing memory pool monitoring.")


# Notification objects

cempMemBufferNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 0, 1)
)
cempMemBufferNotify.setObjects(
      *(("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferName"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferPeak"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferPeakTime"))
)
if mibBuilder.loadTexts:
    cempMemBufferNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cempMemBufferNotify.setDescription("Whenever cempMemBufferPeak object is updated in the buffer pool, a cempMemBufferNotify notification is sent. The sending of these notifications can be enabled/disabled via the cempMemBufferNotifyEnabled object.")


# Notifications groups

cempMemBufferNotifyGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 3, 2, 6)
)
cempMemBufferNotifyGroup.setObjects(
    ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferNotify")
)
if mibBuilder.loadTexts:
    cempMemBufferNotifyGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cempMemBufferNotifyGroup.setDescription("A group of notifications providing additional memory buffer pool monitoring.")


# Agent capabilities


# Module compliance

cempMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 3, 1, 1)
)
cempMIBCompliance.setObjects(
      *(("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolGroup"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolExtGroup"))
)
if mibBuilder.loadTexts:
    cempMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cempMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Enhanced MemPool MIB.")

cempMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 3, 1, 2)
)
cempMIBComplianceRev1.setObjects(
      *(("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolGroup"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferGroup"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolExtGroupRev1"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferExtGroup"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferNotifyEnableGroup"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferNotifyGroup"))
)
if mibBuilder.loadTexts:
    cempMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cempMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco Enhanced MemPool MIB. This compliance module deprecates cempMIBCompliance.")

cempMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 3, 1, 3)
)
cempMIBComplianceRev2.setObjects(
      *(("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolGroupRev1"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferGroup"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolExtGroupRev1"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferExtGroup"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferNotifyEnableGroup"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferNotifyGroup"))
)
if mibBuilder.loadTexts:
    cempMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cempMIBComplianceRev2.setDescription("The compliance statement for entities which implement the Cisco Enhanced MemPool MIB. This compliance module deprecates cempMIBComplianceRev1.")

cempMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 221, 3, 1, 4)
)
cempMIBComplianceRev3.setObjects(
      *(("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolGroupRev1"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferGroup"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolExtGroupRev1"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferExtGroup"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferNotifyEnableGroup"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemBufferNotifyGroup"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolHCGroup"),
        ("CISCO-ENHANCED-MEMPOOL-MIB", "cempMemPoolOvrflwGroup"))
)
if mibBuilder.loadTexts:
    cempMIBComplianceRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cempMIBComplianceRev3.setDescription("The compliance statement for entities which implement the Cisco Enhanced MemPool MIB. This compliance module deprecates cempMIBComplianceRev2.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENHANCED-MEMPOOL-MIB",
    **{"CempMemPoolIndex": CempMemPoolIndex,
       "CempMemPoolIndexOrNone": CempMemPoolIndexOrNone,
       "CempMemPoolTypes": CempMemPoolTypes,
       "CempMemBufferPoolIndex": CempMemBufferPoolIndex,
       "ciscoEnhancedMemPoolMIB": ciscoEnhancedMemPoolMIB,
       "cempMIBNotifications": cempMIBNotifications,
       "cempMemBufferNotify": cempMemBufferNotify,
       "cempMIBObjects": cempMIBObjects,
       "cempMemPool": cempMemPool,
       "cempMemPoolTable": cempMemPoolTable,
       "cempMemPoolEntry": cempMemPoolEntry,
       "cempMemPoolIndex": cempMemPoolIndex,
       "cempMemPoolType": cempMemPoolType,
       "cempMemPoolName": cempMemPoolName,
       "cempMemPoolPlatformMemory": cempMemPoolPlatformMemory,
       "cempMemPoolAlternate": cempMemPoolAlternate,
       "cempMemPoolValid": cempMemPoolValid,
       "cempMemPoolUsed": cempMemPoolUsed,
       "cempMemPoolFree": cempMemPoolFree,
       "cempMemPoolLargestFree": cempMemPoolLargestFree,
       "cempMemPoolLowestFree": cempMemPoolLowestFree,
       "cempMemPoolUsedLowWaterMark": cempMemPoolUsedLowWaterMark,
       "cempMemPoolAllocHit": cempMemPoolAllocHit,
       "cempMemPoolAllocMiss": cempMemPoolAllocMiss,
       "cempMemPoolFreeHit": cempMemPoolFreeHit,
       "cempMemPoolFreeMiss": cempMemPoolFreeMiss,
       "cempMemPoolShared": cempMemPoolShared,
       "cempMemPoolUsedOvrflw": cempMemPoolUsedOvrflw,
       "cempMemPoolHCUsed": cempMemPoolHCUsed,
       "cempMemPoolFreeOvrflw": cempMemPoolFreeOvrflw,
       "cempMemPoolHCFree": cempMemPoolHCFree,
       "cempMemPoolLargestFreeOvrflw": cempMemPoolLargestFreeOvrflw,
       "cempMemPoolHCLargestFree": cempMemPoolHCLargestFree,
       "cempMemPoolLowestFreeOvrflw": cempMemPoolLowestFreeOvrflw,
       "cempMemPoolHCLowestFree": cempMemPoolHCLowestFree,
       "cempMemPoolUsedLowWaterMarkOvrflw": cempMemPoolUsedLowWaterMarkOvrflw,
       "cempMemPoolHCUsedLowWaterMark": cempMemPoolHCUsedLowWaterMark,
       "cempMemPoolSharedOvrflw": cempMemPoolSharedOvrflw,
       "cempMemPoolHCShared": cempMemPoolHCShared,
       "cempMemBufferPoolTable": cempMemBufferPoolTable,
       "cempMemBufferPoolEntry": cempMemBufferPoolEntry,
       "cempMemBufferPoolIndex": cempMemBufferPoolIndex,
       "cempMemBufferMemPoolIndex": cempMemBufferMemPoolIndex,
       "cempMemBufferName": cempMemBufferName,
       "cempMemBufferDynamic": cempMemBufferDynamic,
       "cempMemBufferSize": cempMemBufferSize,
       "cempMemBufferMin": cempMemBufferMin,
       "cempMemBufferMax": cempMemBufferMax,
       "cempMemBufferPermanent": cempMemBufferPermanent,
       "cempMemBufferTransient": cempMemBufferTransient,
       "cempMemBufferTotal": cempMemBufferTotal,
       "cempMemBufferFree": cempMemBufferFree,
       "cempMemBufferHit": cempMemBufferHit,
       "cempMemBufferMiss": cempMemBufferMiss,
       "cempMemBufferFreeHit": cempMemBufferFreeHit,
       "cempMemBufferFreeMiss": cempMemBufferFreeMiss,
       "cempMemBufferPermChange": cempMemBufferPermChange,
       "cempMemBufferPeak": cempMemBufferPeak,
       "cempMemBufferPeakTime": cempMemBufferPeakTime,
       "cempMemBufferTrim": cempMemBufferTrim,
       "cempMemBufferGrow": cempMemBufferGrow,
       "cempMemBufferFailures": cempMemBufferFailures,
       "cempMemBufferNoStorage": cempMemBufferNoStorage,
       "cempMemBufferCachePoolTable": cempMemBufferCachePoolTable,
       "cempMemBufferCachePoolEntry": cempMemBufferCachePoolEntry,
       "cempMemBufferCacheSize": cempMemBufferCacheSize,
       "cempMemBufferCacheTotal": cempMemBufferCacheTotal,
       "cempMemBufferCacheUsed": cempMemBufferCacheUsed,
       "cempMemBufferCacheHit": cempMemBufferCacheHit,
       "cempMemBufferCacheMiss": cempMemBufferCacheMiss,
       "cempMemBufferCacheThreshold": cempMemBufferCacheThreshold,
       "cempMemBufferCacheThresholdCount": cempMemBufferCacheThresholdCount,
       "cempNotificationConfig": cempNotificationConfig,
       "cempMemBufferNotifyEnabled": cempMemBufferNotifyEnabled,
       "cempMIBConformance": cempMIBConformance,
       "cempMIBCompliances": cempMIBCompliances,
       "cempMIBCompliance": cempMIBCompliance,
       "cempMIBComplianceRev1": cempMIBComplianceRev1,
       "cempMIBComplianceRev2": cempMIBComplianceRev2,
       "cempMIBComplianceRev3": cempMIBComplianceRev3,
       "cempMIBGroups": cempMIBGroups,
       "cempMemPoolGroup": cempMemPoolGroup,
       "cempMemPoolExtGroup": cempMemPoolExtGroup,
       "cempMemBufferGroup": cempMemBufferGroup,
       "cempMemBufferExtGroup": cempMemBufferExtGroup,
       "cempMemBufferNotifyEnableGroup": cempMemBufferNotifyEnableGroup,
       "cempMemBufferNotifyGroup": cempMemBufferNotifyGroup,
       "cempMemPoolExtGroupRev1": cempMemPoolExtGroupRev1,
       "cempMemPoolGroupRev1": cempMemPoolGroupRev1,
       "cempMemPoolHCGroup": cempMemPoolHCGroup,
       "cempMemPoolOvrflwGroup": cempMemPoolOvrflwGroup}
)
