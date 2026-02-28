# SNMP MIB module (CISCO-PROCESS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PROCESS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:58:00 2026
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

(EntPhysicalIndexOrZero,
 Unsigned64) = mibBuilder.importSymbols(
    "CISCO-TC",
    "EntPhysicalIndexOrZero",
    "Unsigned64")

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

(DisplayString,
 PhysAddress,
 RowPointer,
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowPointer",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoProcessMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 109)
)
if mibBuilder.loadTexts:
    ciscoProcessMIB.setRevisions(
        ("2020-04-21 00:00",
         "2018-04-14 00:00",
         "2011-06-23 00:00",
         "2010-05-06 00:00",
         "2009-10-12 00:00",
         "2009-01-23 00:00",
         "2007-03-23 00:00",
         "2003-01-22 00:00",
         "2001-05-18 00:00",
         "1998-04-15 00:00")
    )
if mibBuilder.loadTexts:
    ciscoProcessMIB.setLastUpdated("202004210000Z")
if mibBuilder.loadTexts:
    ciscoProcessMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoProcessMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoProcessMIB.setDescription("The MIB module to describe active system processes. Virtual Machine refers to those OS which can run the code or process of a different executional model OS. Virtual Process assume the executional model of a OS which is different from Native OS. Virtual Processes are also referred as Tasks. Thread is a sequence of instructions to be executed within a program. Thread which adhere to POSIX standard is referred as a POSIX thread.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CPULoadAverage(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    if mibBuilder.loadTexts:
        description = "The average number of processes in the queue waiting for CPU time over the last N minutes, where the N is defined by the object using this TC. This is similar to UNIX/Linux system load average. The calculation may vary by different OS kernels, so refer to the specific system document of your interest. The object value, which uses this TC, reflects the average number of runnable processes with units of hundredths of processes, i.e. a value of 183 indicates the average number of runnable processes over the N minutes is 1.83."


# MIB Managed Objects in the order of their OIDs

_CiscoProcessMIBObjects_ObjectIdentity = ObjectIdentity
ciscoProcessMIBObjects = _CiscoProcessMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1)
)
_CpmCPU_ObjectIdentity = ObjectIdentity
cpmCPU = _CpmCPU_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1)
)
_CpmCPUTotalTable_Object = MibTable
cpmCPUTotalTable = _CpmCPUTotalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cpmCPUTotalTable.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUTotalTable.setDescription("A table of overall CPU statistics.")
_CpmCPUTotalEntry_Object = MibTableRow
cpmCPUTotalEntry = _CpmCPUTotalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1)
)
cpmCPUTotalEntry.setIndexNames(
    (0, "CISCO-PROCESS-MIB", "cpmCPUTotalIndex"),
)
if mibBuilder.loadTexts:
    cpmCPUTotalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUTotalEntry.setDescription("Overall information about the CPU load. Entries in this table come and go as CPUs are added and removed from the system.")


class _CpmCPUTotalIndex_Type(Unsigned32):
    """Custom type cpmCPUTotalIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CpmCPUTotalIndex_Type.__name__ = "Unsigned32"
_CpmCPUTotalIndex_Object = MibTableColumn
cpmCPUTotalIndex = _CpmCPUTotalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 1),
    _CpmCPUTotalIndex_Type()
)
cpmCPUTotalIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpmCPUTotalIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUTotalIndex.setDescription("An index that uniquely represents a CPU (or group of CPUs) whose CPU load information is reported by a row in this table. This index is assigned arbitrarily by the engine and is not saved over reboots.")
_CpmCPUTotalPhysicalIndex_Type = EntPhysicalIndexOrZero
_CpmCPUTotalPhysicalIndex_Object = MibTableColumn
cpmCPUTotalPhysicalIndex = _CpmCPUTotalPhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 2),
    _CpmCPUTotalPhysicalIndex_Type()
)
cpmCPUTotalPhysicalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUTotalPhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUTotalPhysicalIndex.setDescription("The entPhysicalIndex of the physical entity for which the CPU statistics in this entry are maintained. The physical entity can be a CPU chip, a group of CPUs, a CPU card etc. The exact type of this entity is described by its entPhysicalVendorType value. If the CPU statistics in this entry correspond to more than one physical entity (or to no physical entity), or if the entPhysicalTable is not supported on the SNMP agent, the value of this object must be zero.")


class _CpmCPUTotal5sec_Type(Gauge32):
    """Custom type cpmCPUTotal5sec based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CpmCPUTotal5sec_Type.__name__ = "Gauge32"
_CpmCPUTotal5sec_Object = MibTableColumn
cpmCPUTotal5sec = _CpmCPUTotal5sec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 3),
    _CpmCPUTotal5sec_Type()
)
cpmCPUTotal5sec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUTotal5sec.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmCPUTotal5sec.setDescription("The overall CPU busy percentage in the last 5 second period. This object obsoletes the busyPer object from the OLD-CISCO-SYSTEM-MIB. This object is deprecated by cpmCPUTotal5secRev which has the changed range of value (0..100).")


class _CpmCPUTotal1min_Type(Gauge32):
    """Custom type cpmCPUTotal1min based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CpmCPUTotal1min_Type.__name__ = "Gauge32"
_CpmCPUTotal1min_Object = MibTableColumn
cpmCPUTotal1min = _CpmCPUTotal1min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 4),
    _CpmCPUTotal1min_Type()
)
cpmCPUTotal1min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUTotal1min.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmCPUTotal1min.setDescription("The overall CPU busy percentage in the last 1 minute period. This object obsoletes the avgBusy1 object from the OLD-CISCO-SYSTEM-MIB. This object is deprecated by cpmCPUTotal1minRev which has the changed range of value (0..100).")


class _CpmCPUTotal5min_Type(Gauge32):
    """Custom type cpmCPUTotal5min based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CpmCPUTotal5min_Type.__name__ = "Gauge32"
_CpmCPUTotal5min_Object = MibTableColumn
cpmCPUTotal5min = _CpmCPUTotal5min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 5),
    _CpmCPUTotal5min_Type()
)
cpmCPUTotal5min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUTotal5min.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmCPUTotal5min.setDescription("The overall CPU busy percentage in the last 5 minute period. This object deprecates the avgBusy5 object from the OLD-CISCO-SYSTEM-MIB. This object is deprecated by cpmCPUTotal5minRev which has the changed range of value (0..100).")


class _CpmCPUTotal5secRev_Type(Gauge32):
    """Custom type cpmCPUTotal5secRev based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpmCPUTotal5secRev_Type.__name__ = "Gauge32"
_CpmCPUTotal5secRev_Object = MibTableColumn
cpmCPUTotal5secRev = _CpmCPUTotal5secRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 6),
    _CpmCPUTotal5secRev_Type()
)
cpmCPUTotal5secRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUTotal5secRev.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmCPUTotal5secRev.setUnits("percent")
if mibBuilder.loadTexts:
    cpmCPUTotal5secRev.setDescription("The overall CPU busy percentage in the last 5 second period. This object deprecates the object cpmCPUTotal5sec and increases the value range to (0..100). This object is deprecated by cpmCPUTotalMonIntervalValue")


class _CpmCPUTotal1minRev_Type(Gauge32):
    """Custom type cpmCPUTotal1minRev based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpmCPUTotal1minRev_Type.__name__ = "Gauge32"
_CpmCPUTotal1minRev_Object = MibTableColumn
cpmCPUTotal1minRev = _CpmCPUTotal1minRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 7),
    _CpmCPUTotal1minRev_Type()
)
cpmCPUTotal1minRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUTotal1minRev.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUTotal1minRev.setUnits("percent")
if mibBuilder.loadTexts:
    cpmCPUTotal1minRev.setDescription("The overall CPU busy percentage in the last 1 minute period. This object deprecates the object cpmCPUTotal1min and increases the value range to (0..100).")


class _CpmCPUTotal5minRev_Type(Gauge32):
    """Custom type cpmCPUTotal5minRev based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpmCPUTotal5minRev_Type.__name__ = "Gauge32"
_CpmCPUTotal5minRev_Object = MibTableColumn
cpmCPUTotal5minRev = _CpmCPUTotal5minRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 8),
    _CpmCPUTotal5minRev_Type()
)
cpmCPUTotal5minRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUTotal5minRev.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUTotal5minRev.setUnits("percent")
if mibBuilder.loadTexts:
    cpmCPUTotal5minRev.setDescription("The overall CPU busy percentage in the last 5 minute period. This object deprecates the object cpmCPUTotal5min and increases the value range to (0..100).")
_CpmCPUMonInterval_Type = Unsigned32
_CpmCPUMonInterval_Object = MibTableColumn
cpmCPUMonInterval = _CpmCPUMonInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 9),
    _CpmCPUMonInterval_Type()
)
cpmCPUMonInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUMonInterval.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUMonInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cpmCPUMonInterval.setDescription("CPU usage monitoring interval. The value of this object in seconds indicates the how often the CPU utilization is calculated and monitored.")


class _CpmCPUTotalMonIntervalValue_Type(Gauge32):
    """Custom type cpmCPUTotalMonIntervalValue based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpmCPUTotalMonIntervalValue_Type.__name__ = "Gauge32"
_CpmCPUTotalMonIntervalValue_Object = MibTableColumn
cpmCPUTotalMonIntervalValue = _CpmCPUTotalMonIntervalValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 10),
    _CpmCPUTotalMonIntervalValue_Type()
)
cpmCPUTotalMonIntervalValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUTotalMonIntervalValue.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUTotalMonIntervalValue.setUnits("percent")
if mibBuilder.loadTexts:
    cpmCPUTotalMonIntervalValue.setDescription("The overall CPU busy percentage in the last cpmCPUMonInterval period. This object deprecates the object cpmCPUTotal5secRev.")


class _CpmCPUInterruptMonIntervalValue_Type(Gauge32):
    """Custom type cpmCPUInterruptMonIntervalValue based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpmCPUInterruptMonIntervalValue_Type.__name__ = "Gauge32"
_CpmCPUInterruptMonIntervalValue_Object = MibTableColumn
cpmCPUInterruptMonIntervalValue = _CpmCPUInterruptMonIntervalValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 11),
    _CpmCPUInterruptMonIntervalValue_Type()
)
cpmCPUInterruptMonIntervalValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUInterruptMonIntervalValue.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUInterruptMonIntervalValue.setUnits("percent")
if mibBuilder.loadTexts:
    cpmCPUInterruptMonIntervalValue.setDescription("The overall CPU busy percentage in the interrupt context in the last cpmCPUMonInterval period.")
_CpmCPUMemoryUsed_Type = Gauge32
_CpmCPUMemoryUsed_Object = MibTableColumn
cpmCPUMemoryUsed = _CpmCPUMemoryUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 12),
    _CpmCPUMemoryUsed_Type()
)
cpmCPUMemoryUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUMemoryUsed.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUMemoryUsed.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmCPUMemoryUsed.setDescription("The overall CPU wide system memory which is currently under use.")
_CpmCPUMemoryFree_Type = Gauge32
_CpmCPUMemoryFree_Object = MibTableColumn
cpmCPUMemoryFree = _CpmCPUMemoryFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 13),
    _CpmCPUMemoryFree_Type()
)
cpmCPUMemoryFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUMemoryFree.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUMemoryFree.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmCPUMemoryFree.setDescription("The overall CPU wide system memory which is currently free.")
_CpmCPUMemoryKernelReserved_Type = Gauge32
_CpmCPUMemoryKernelReserved_Object = MibTableColumn
cpmCPUMemoryKernelReserved = _CpmCPUMemoryKernelReserved_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 14),
    _CpmCPUMemoryKernelReserved_Type()
)
cpmCPUMemoryKernelReserved.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUMemoryKernelReserved.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUMemoryKernelReserved.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmCPUMemoryKernelReserved.setDescription("The overall CPU wide system memory which is reserved for kernel usage.")
_CpmCPUMemoryLowest_Type = Gauge32
_CpmCPUMemoryLowest_Object = MibTableColumn
cpmCPUMemoryLowest = _CpmCPUMemoryLowest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 15),
    _CpmCPUMemoryLowest_Type()
)
cpmCPUMemoryLowest.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUMemoryLowest.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUMemoryLowest.setUnits("bytes")
if mibBuilder.loadTexts:
    cpmCPUMemoryLowest.setDescription("The lowest free memory that has been recorded since device has booted.")
_CpmCPUMemoryUsedOvrflw_Type = Gauge32
_CpmCPUMemoryUsedOvrflw_Object = MibTableColumn
cpmCPUMemoryUsedOvrflw = _CpmCPUMemoryUsedOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 16),
    _CpmCPUMemoryUsedOvrflw_Type()
)
cpmCPUMemoryUsedOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUMemoryUsedOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUMemoryUsedOvrflw.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmCPUMemoryUsedOvrflw.setDescription("This object represents the upper 32-bit of cpmCPUMemoryUsed. This object needs to be supported only when the value of cpmCPUMemoryUsed exceeds 32-bit, otherwise this object value would be set to 0.")
_CpmCPUMemoryHCUsed_Type = CounterBasedGauge64
_CpmCPUMemoryHCUsed_Object = MibTableColumn
cpmCPUMemoryHCUsed = _CpmCPUMemoryHCUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 17),
    _CpmCPUMemoryHCUsed_Type()
)
cpmCPUMemoryHCUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUMemoryHCUsed.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUMemoryHCUsed.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmCPUMemoryHCUsed.setDescription("The overall CPU wide system memory which is currently under use. This object is a 64-bit version of cpmCPUMemoryUsed.")
_CpmCPUMemoryFreeOvrflw_Type = Gauge32
_CpmCPUMemoryFreeOvrflw_Object = MibTableColumn
cpmCPUMemoryFreeOvrflw = _CpmCPUMemoryFreeOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 18),
    _CpmCPUMemoryFreeOvrflw_Type()
)
cpmCPUMemoryFreeOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUMemoryFreeOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUMemoryFreeOvrflw.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmCPUMemoryFreeOvrflw.setDescription("This object represents the upper 32-bit of cpmCPUMemoryFree. This object needs to be supported only when the value of cpmCPUMemoryFree exceeds 32-bit, otherwise this object value would be set to 0.")
_CpmCPUMemoryHCFree_Type = Counter64
_CpmCPUMemoryHCFree_Object = MibTableColumn
cpmCPUMemoryHCFree = _CpmCPUMemoryHCFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 19),
    _CpmCPUMemoryHCFree_Type()
)
cpmCPUMemoryHCFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUMemoryHCFree.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUMemoryHCFree.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmCPUMemoryHCFree.setDescription("The overall CPU wide system memory which is currently free. This object is a 64-bit version of cpmCPUMemoryFree.")
_CpmCPUMemoryKernelReservedOvrflw_Type = Gauge32
_CpmCPUMemoryKernelReservedOvrflw_Object = MibTableColumn
cpmCPUMemoryKernelReservedOvrflw = _CpmCPUMemoryKernelReservedOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 20),
    _CpmCPUMemoryKernelReservedOvrflw_Type()
)
cpmCPUMemoryKernelReservedOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUMemoryKernelReservedOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUMemoryKernelReservedOvrflw.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmCPUMemoryKernelReservedOvrflw.setDescription("This object represents the upper 32-bit of cpmCPUMemoryKernelReserved. This object needs to be supported only when the value of cpmCPUMemoryKernelReserved exceeds 32-bit, otherwise this object value would be set to 0.")
_CpmCPUMemoryHCKernelReserved_Type = CounterBasedGauge64
_CpmCPUMemoryHCKernelReserved_Object = MibTableColumn
cpmCPUMemoryHCKernelReserved = _CpmCPUMemoryHCKernelReserved_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 21),
    _CpmCPUMemoryHCKernelReserved_Type()
)
cpmCPUMemoryHCKernelReserved.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUMemoryHCKernelReserved.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUMemoryHCKernelReserved.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmCPUMemoryHCKernelReserved.setDescription("The overall CPU wide system memory which is reserved for kernel usage. This object is a 64-bit version of cpmCPUMemoryKernelReserved.")
_CpmCPUMemoryLowestOvrflw_Type = Gauge32
_CpmCPUMemoryLowestOvrflw_Object = MibTableColumn
cpmCPUMemoryLowestOvrflw = _CpmCPUMemoryLowestOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 22),
    _CpmCPUMemoryLowestOvrflw_Type()
)
cpmCPUMemoryLowestOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUMemoryLowestOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUMemoryLowestOvrflw.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmCPUMemoryLowestOvrflw.setDescription("This object represents the upper 32-bit of cpmCPUMemoryLowest. This object needs to be supported only when the value of cpmCPUMemoryLowest exceeds 32-bit, otherwise this object value would be set to 0.")
_CpmCPUMemoryHCLowest_Type = CounterBasedGauge64
_CpmCPUMemoryHCLowest_Object = MibTableColumn
cpmCPUMemoryHCLowest = _CpmCPUMemoryHCLowest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 23),
    _CpmCPUMemoryHCLowest_Type()
)
cpmCPUMemoryHCLowest.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUMemoryHCLowest.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUMemoryHCLowest.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmCPUMemoryHCLowest.setDescription("The lowest free memory that has been recorded since device has booted. This object is a 64-bit version of cpmCPUMemoryLowest.")
_CpmCPULoadAvg1min_Type = CPULoadAverage
_CpmCPULoadAvg1min_Object = MibTableColumn
cpmCPULoadAvg1min = _CpmCPULoadAvg1min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 24),
    _CpmCPULoadAvg1min_Type()
)
cpmCPULoadAvg1min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPULoadAvg1min.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPULoadAvg1min.setUnits("hundredths of processes")
if mibBuilder.loadTexts:
    cpmCPULoadAvg1min.setDescription("The overall CPU load Average in the last 1 minute period")
_CpmCPULoadAvg5min_Type = CPULoadAverage
_CpmCPULoadAvg5min_Object = MibTableColumn
cpmCPULoadAvg5min = _CpmCPULoadAvg5min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 25),
    _CpmCPULoadAvg5min_Type()
)
cpmCPULoadAvg5min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPULoadAvg5min.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPULoadAvg5min.setUnits("hundredths of processes")
if mibBuilder.loadTexts:
    cpmCPULoadAvg5min.setDescription("The overall CPU load Average in the last 5 minutes period")
_CpmCPULoadAvg15min_Type = CPULoadAverage
_CpmCPULoadAvg15min_Object = MibTableColumn
cpmCPULoadAvg15min = _CpmCPULoadAvg15min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 26),
    _CpmCPULoadAvg15min_Type()
)
cpmCPULoadAvg15min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPULoadAvg15min.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPULoadAvg15min.setUnits("hundredths of processes")
if mibBuilder.loadTexts:
    cpmCPULoadAvg15min.setDescription("The overall CPU load Average in the last 15 minutes period")
_CpmCPUMemoryCommitted_Type = Gauge32
_CpmCPUMemoryCommitted_Object = MibTableColumn
cpmCPUMemoryCommitted = _CpmCPUMemoryCommitted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 27),
    _CpmCPUMemoryCommitted_Type()
)
cpmCPUMemoryCommitted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUMemoryCommitted.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUMemoryCommitted.setDescription("The overall CPU wide system memory which is currently Committed.")
_CpmCPUMemoryCommittedOvrflw_Type = Gauge32
_CpmCPUMemoryCommittedOvrflw_Object = MibTableColumn
cpmCPUMemoryCommittedOvrflw = _CpmCPUMemoryCommittedOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 28),
    _CpmCPUMemoryCommittedOvrflw_Type()
)
cpmCPUMemoryCommittedOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUMemoryCommittedOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUMemoryCommittedOvrflw.setDescription("This object represents the upper 32-bit of cpmCPUMemoryCommitted. This object needs to be supported only when the value of cpmCPUMemoryCommitted exceeds 32-bit, otherwise this object value would be set to 0.")
_CpmCPUMemoryHCCommitted_Type = CounterBasedGauge64
_CpmCPUMemoryHCCommitted_Object = MibTableColumn
cpmCPUMemoryHCCommitted = _CpmCPUMemoryHCCommitted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 29),
    _CpmCPUMemoryHCCommitted_Type()
)
cpmCPUMemoryHCCommitted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUMemoryHCCommitted.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUMemoryHCCommitted.setDescription("The overall CPU wide system memory which is currently committed. This object is a 64-bit version of cpmCPUMemoryCommitted")


class _CpmCPUTotal15min_Type(Gauge32):
    """Custom type cpmCPUTotal15min based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CpmCPUTotal15min_Type.__name__ = "Gauge32"
_CpmCPUTotal15min_Object = MibTableColumn
cpmCPUTotal15min = _CpmCPUTotal15min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 30),
    _CpmCPUTotal15min_Type()
)
cpmCPUTotal15min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUTotal15min.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmCPUTotal15min.setDescription("The overall CPU busy percentage in the last 15 minute period. This object deprecates the avgBusy5 object from the OLD-CISCO-SYSTEM-MIB. This object is deprecated by cpmCPUTotal15minRev which has the changed range of value (0..100).")


class _CpmCPUTotal15minRev_Type(Gauge32):
    """Custom type cpmCPUTotal15minRev based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpmCPUTotal15minRev_Type.__name__ = "Gauge32"
_CpmCPUTotal15minRev_Object = MibTableColumn
cpmCPUTotal15minRev = _CpmCPUTotal15minRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 1, 1, 31),
    _CpmCPUTotal15minRev_Type()
)
cpmCPUTotal15minRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUTotal15minRev.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUTotal15minRev.setUnits("percent")
if mibBuilder.loadTexts:
    cpmCPUTotal15minRev.setDescription("The overall CPU busy percentage in the last 15 minute period. This object deprecates the object cpmCPUTotal15min and increases the value range to (0..100).")
_CpmCoreTable_Object = MibTable
cpmCoreTable = _CpmCoreTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cpmCoreTable.setStatus("current")
if mibBuilder.loadTexts:
    cpmCoreTable.setDescription("A table of per-Core statistics.")
_CpmCoreEntry_Object = MibTableRow
cpmCoreEntry = _CpmCoreEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 2, 1)
)
cpmCoreEntry.setIndexNames(
    (0, "CISCO-PROCESS-MIB", "cpmCPUTotalIndex"),
    (0, "CISCO-PROCESS-MIB", "cpmCoreIndex"),
)
if mibBuilder.loadTexts:
    cpmCoreEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpmCoreEntry.setDescription("Overall information about the Core load. Entries in this table could come and go as Cores go online or offline.")


class _CpmCoreIndex_Type(Unsigned32):
    """Custom type cpmCoreIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CpmCoreIndex_Type.__name__ = "Unsigned32"
_CpmCoreIndex_Object = MibTableColumn
cpmCoreIndex = _CpmCoreIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 2, 1, 1),
    _CpmCoreIndex_Type()
)
cpmCoreIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpmCoreIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpmCoreIndex.setDescription("An index that uniquely represents a Core (or group of Cores) whose Core load information is reported by a row in this table. This index is assigned arbitrarily by the engine and is not saved over reboots.")
_CpmCorePhysicalIndex_Type = EntPhysicalIndexOrZero
_CpmCorePhysicalIndex_Object = MibTableColumn
cpmCorePhysicalIndex = _CpmCorePhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 2, 1, 2),
    _CpmCorePhysicalIndex_Type()
)
cpmCorePhysicalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCorePhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpmCorePhysicalIndex.setDescription("The entCorePhysicalIndex of the physical entity for which the Core statistics in this entry are maintained. The physical entity can be a CPU chip, a group of CPUs, a CPU card etc. The exact type of this entity is described by its entPhysicalVendorType value. If the Core statistics in this entry correspond to more than one physical entity (or to no physical entity), or if the entPhysicalTable is not supported on the SNMP agent, the value of this object must be zero.")


class _CpmCore5sec_Type(Gauge32):
    """Custom type cpmCore5sec based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpmCore5sec_Type.__name__ = "Gauge32"
_CpmCore5sec_Object = MibTableColumn
cpmCore5sec = _CpmCore5sec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 2, 1, 3),
    _CpmCore5sec_Type()
)
cpmCore5sec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCore5sec.setStatus("current")
if mibBuilder.loadTexts:
    cpmCore5sec.setDescription("The overall Core busy percentage in the last 5 second period.")


class _CpmCore1min_Type(Gauge32):
    """Custom type cpmCore1min based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpmCore1min_Type.__name__ = "Gauge32"
_CpmCore1min_Object = MibTableColumn
cpmCore1min = _CpmCore1min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 2, 1, 4),
    _CpmCore1min_Type()
)
cpmCore1min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCore1min.setStatus("current")
if mibBuilder.loadTexts:
    cpmCore1min.setDescription("The overall Core busy percentage in the last 1 minute period.")


class _CpmCore5min_Type(Gauge32):
    """Custom type cpmCore5min based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpmCore5min_Type.__name__ = "Gauge32"
_CpmCore5min_Object = MibTableColumn
cpmCore5min = _CpmCore5min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 2, 1, 5),
    _CpmCore5min_Type()
)
cpmCore5min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCore5min.setStatus("current")
if mibBuilder.loadTexts:
    cpmCore5min.setDescription("The overall Core busy percentage in the last 5 minute period.")
_CpmCoreLoadAvg1min_Type = CPULoadAverage
_CpmCoreLoadAvg1min_Object = MibTableColumn
cpmCoreLoadAvg1min = _CpmCoreLoadAvg1min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 2, 1, 6),
    _CpmCoreLoadAvg1min_Type()
)
cpmCoreLoadAvg1min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCoreLoadAvg1min.setStatus("current")
if mibBuilder.loadTexts:
    cpmCoreLoadAvg1min.setUnits("hundredths of processes")
if mibBuilder.loadTexts:
    cpmCoreLoadAvg1min.setDescription("The overall Core load Average in the last 1 minute period")
_CpmCoreLoadAvg5min_Type = CPULoadAverage
_CpmCoreLoadAvg5min_Object = MibTableColumn
cpmCoreLoadAvg5min = _CpmCoreLoadAvg5min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 2, 1, 7),
    _CpmCoreLoadAvg5min_Type()
)
cpmCoreLoadAvg5min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCoreLoadAvg5min.setStatus("current")
if mibBuilder.loadTexts:
    cpmCoreLoadAvg5min.setUnits("hundredths of processes")
if mibBuilder.loadTexts:
    cpmCoreLoadAvg5min.setDescription("The overall Core load Average in the last 5 minutes period")
_CpmCoreLoadAvg15min_Type = CPULoadAverage
_CpmCoreLoadAvg15min_Object = MibTableColumn
cpmCoreLoadAvg15min = _CpmCoreLoadAvg15min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 1, 2, 1, 8),
    _CpmCoreLoadAvg15min_Type()
)
cpmCoreLoadAvg15min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCoreLoadAvg15min.setStatus("current")
if mibBuilder.loadTexts:
    cpmCoreLoadAvg15min.setUnits("hundredths of processes")
if mibBuilder.loadTexts:
    cpmCoreLoadAvg15min.setDescription("The overall Core load Average in the last 15 minutes period")
_CpmProcess_ObjectIdentity = ObjectIdentity
cpmProcess = _CpmProcess_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2)
)
_CpmProcessTable_Object = MibTable
cpmProcessTable = _CpmProcessTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cpmProcessTable.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessTable.setDescription("A table of generic information on all active processes on this device.")
_CpmProcessEntry_Object = MibTableRow
cpmProcessEntry = _CpmProcessEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 1, 1)
)
cpmProcessEntry.setIndexNames(
    (0, "CISCO-PROCESS-MIB", "cpmCPUTotalIndex"),
    (0, "CISCO-PROCESS-MIB", "cpmProcessPID"),
)
if mibBuilder.loadTexts:
    cpmProcessEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessEntry.setDescription("Generic information about an active process on this device. Entries in this table come and go as processes are created and destroyed by the device.")
_CpmProcessPID_Type = Unsigned32
_CpmProcessPID_Object = MibTableColumn
cpmProcessPID = _CpmProcessPID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 1, 1, 1),
    _CpmProcessPID_Type()
)
cpmProcessPID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessPID.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessPID.setDescription("This object contains the process ID. cpmTimeCreated should be checked against the last time it was polled, and if it has changed the PID has been reused and the entire entry should be polled again.")


class _CpmProcessName_Type(DisplayString):
    """Custom type cpmProcessName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CpmProcessName_Type.__name__ = "DisplayString"
_CpmProcessName_Object = MibTableColumn
cpmProcessName = _CpmProcessName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 1, 1, 2),
    _CpmProcessName_Type()
)
cpmProcessName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessName.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessName.setDescription("The name associated with this process. If the name is longer than 32 characters, it will be truncated to the first 31 characters, and a `*' will be appended as the last character to imply this is a truncated process name.")


class _CpmProcessState_Type(Integer32):
    """Custom type cpmProcessState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("down", 0),
          ("running", 1),
          ("started", 2),
          ("waiting", 3),
          ("disabled", 4),
          ("userdisabled", 5),
          ("locked", 6),
          ("other", 7))
    )


_CpmProcessState_Type.__name__ = "Integer32"
_CpmProcessState_Object = MibTableColumn
cpmProcessState = _CpmProcessState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 1, 1, 3),
    _CpmProcessState_Type()
)
cpmProcessState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessState.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessState.setDescription("This object indicates the current state of a process. Running state means that the process is actively consuming CPU. All the other states are just waiting states. The valid states are: other - Any other state apart from the ones listed. down - The process is not operational. running - Actively running on a core. started - The process is just forked. waiting - The ProcessMgr config for this process specifies a delay before the process moves to running. disabled - The process is not enabled in the ProcessMgr configuration. userdisabled - The process is put to disabled state by admin. locked - Implies that if the process exits, it will not be restarted until the lock is released.")
_CpmProcessuSecs_Type = Unsigned32
_CpmProcessuSecs_Object = MibTableColumn
cpmProcessuSecs = _CpmProcessuSecs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 1, 1, 4),
    _CpmProcessuSecs_Type()
)
cpmProcessuSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessuSecs.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmProcessuSecs.setUnits("microseconds")
if mibBuilder.loadTexts:
    cpmProcessuSecs.setDescription("Average elapsed CPU time in microseconds when the process was active. This object is deprecated by cpmProcessAverageUSecs.")
_CpmProcessTimeCreated_Type = TimeStamp
_CpmProcessTimeCreated_Object = MibTableColumn
cpmProcessTimeCreated = _CpmProcessTimeCreated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 1, 1, 5),
    _CpmProcessTimeCreated_Type()
)
cpmProcessTimeCreated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessTimeCreated.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessTimeCreated.setDescription("The time when the process was created. The process ID and the time when the process was created, uniquely identifies a process.")
_CpmProcessAverageUSecs_Type = Unsigned32
_CpmProcessAverageUSecs_Object = MibTableColumn
cpmProcessAverageUSecs = _CpmProcessAverageUSecs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 1, 1, 6),
    _CpmProcessAverageUSecs_Type()
)
cpmProcessAverageUSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessAverageUSecs.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessAverageUSecs.setUnits("microseconds")
if mibBuilder.loadTexts:
    cpmProcessAverageUSecs.setDescription("Average elapsed CPU time in microseconds when the process was active. This object deprecates the object cpmProcessuSecs.")
_CpmProcessExtTable_Object = MibTable
cpmProcessExtTable = _CpmProcessExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cpmProcessExtTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmProcessExtTable.setDescription("This table contains information that may or may not be available on all cisco devices. It contains additional objects for the more general cpmProcessTable. This object is deprecated by cpmProcessExtRevTable.")
_CpmProcessExtEntry_Object = MibTableRow
cpmProcessExtEntry = _CpmProcessExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 2, 1)
)
if mibBuilder.loadTexts:
    cpmProcessExtEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmProcessExtEntry.setDescription("An entry containing additional information for a particular process. This object is deprecated by cpmProcessExtRevEntry.")
_CpmProcExtMemAllocated_Type = Gauge32
_CpmProcExtMemAllocated_Object = MibTableColumn
cpmProcExtMemAllocated = _CpmProcExtMemAllocated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 2, 1, 1),
    _CpmProcExtMemAllocated_Type()
)
cpmProcExtMemAllocated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtMemAllocated.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmProcExtMemAllocated.setUnits("bytes")
if mibBuilder.loadTexts:
    cpmProcExtMemAllocated.setDescription("The sum of all the dynamically allocated memory that this process has received from the system. This includes memory that may have been returned. The sum of freed memory is provided by cpmProcExtMemFreed. This object is deprecated by cpmProcExtMemAllocatedRev.")
_CpmProcExtMemFreed_Type = Gauge32
_CpmProcExtMemFreed_Object = MibTableColumn
cpmProcExtMemFreed = _CpmProcExtMemFreed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 2, 1, 2),
    _CpmProcExtMemFreed_Type()
)
cpmProcExtMemFreed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtMemFreed.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmProcExtMemFreed.setUnits("bytes")
if mibBuilder.loadTexts:
    cpmProcExtMemFreed.setDescription("The sum of all memory that this process has returned to the system. This object is deprecated by cpmProcExtMemFreedRev.")
_CpmProcExtInvoked_Type = Counter32
_CpmProcExtInvoked_Object = MibTableColumn
cpmProcExtInvoked = _CpmProcExtInvoked_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 2, 1, 3),
    _CpmProcExtInvoked_Type()
)
cpmProcExtInvoked.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtInvoked.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmProcExtInvoked.setDescription("The number of times since cpmTimeCreated that the process has been invoked. This object is deprecated by cpmProcExtInvokedRev.")
_CpmProcExtRuntime_Type = Counter32
_CpmProcExtRuntime_Object = MibTableColumn
cpmProcExtRuntime = _CpmProcExtRuntime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 2, 1, 4),
    _CpmProcExtRuntime_Type()
)
cpmProcExtRuntime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtRuntime.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmProcExtRuntime.setUnits("microseconds")
if mibBuilder.loadTexts:
    cpmProcExtRuntime.setDescription("The amount of CPU time the process has used, in microseconds. This object is deprecated by cpmProcExtRuntimeRev.")


class _CpmProcExtUtil5Sec_Type(Gauge32):
    """Custom type cpmProcExtUtil5Sec based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CpmProcExtUtil5Sec_Type.__name__ = "Gauge32"
_CpmProcExtUtil5Sec_Object = MibTableColumn
cpmProcExtUtil5Sec = _CpmProcExtUtil5Sec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 2, 1, 5),
    _CpmProcExtUtil5Sec_Type()
)
cpmProcExtUtil5Sec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtUtil5Sec.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmProcExtUtil5Sec.setDescription("This object provides a general idea of how busy a process caused the processor to be over a 5 second period. It is determined as a weighted decaying average of the current idle time over the longest idle time. Note that this information should be used as an estimate only. This object is deprecated by cpmProcExtUtil5SecRev which has the changed range of value (0..100).")


class _CpmProcExtUtil1Min_Type(Gauge32):
    """Custom type cpmProcExtUtil1Min based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CpmProcExtUtil1Min_Type.__name__ = "Gauge32"
_CpmProcExtUtil1Min_Object = MibTableColumn
cpmProcExtUtil1Min = _CpmProcExtUtil1Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 2, 1, 6),
    _CpmProcExtUtil1Min_Type()
)
cpmProcExtUtil1Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtUtil1Min.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmProcExtUtil1Min.setDescription("This object provides a general idea of how busy a process caused the processor to be over a 1 minute period. It is determined as a weighted decaying average of the current idle time over the longest idle time. Note that this information should be used as an estimate only. This object is deprecated by cpmProcExtUtil1MinRev which has the changed range of value (0..100).")


class _CpmProcExtUtil5Min_Type(Gauge32):
    """Custom type cpmProcExtUtil5Min based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CpmProcExtUtil5Min_Type.__name__ = "Gauge32"
_CpmProcExtUtil5Min_Object = MibTableColumn
cpmProcExtUtil5Min = _CpmProcExtUtil5Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 2, 1, 7),
    _CpmProcExtUtil5Min_Type()
)
cpmProcExtUtil5Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtUtil5Min.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmProcExtUtil5Min.setDescription("This object provides a general idea of how busy a process caused the processor to be over a 5 minute period. It is determined as a weighted decaying average of the current idle time over the longest idle time. Note that this information should be used as an estimate only. This object is deprecated by cpmProcExtUtil5MinRev which has the changed range of value (0..100).")


class _CpmProcExtPriority_Type(Integer32):
    """Custom type cpmProcExtPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("critical", 1),
          ("high", 2),
          ("normal", 3),
          ("low", 4),
          ("notAssigned", 5))
    )


_CpmProcExtPriority_Type.__name__ = "Integer32"
_CpmProcExtPriority_Object = MibTableColumn
cpmProcExtPriority = _CpmProcExtPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 2, 1, 8),
    _CpmProcExtPriority_Type()
)
cpmProcExtPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpmProcExtPriority.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmProcExtPriority.setDescription("The priority level at which the process is running. This object is deprecated by cpmProcExtPriorityRev.")
_CpmProcessExtRevTable_Object = MibTable
cpmProcessExtRevTable = _CpmProcessExtRevTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cpmProcessExtRevTable.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessExtRevTable.setDescription("This table contains information that may or may not be available on all cisco devices. It contains additional objects for the more general cpmProcessTable. This object deprecates cpmProcessExtTable.")
_CpmProcessExtRevEntry_Object = MibTableRow
cpmProcessExtRevEntry = _CpmProcessExtRevEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1)
)
cpmProcessExtRevEntry.setIndexNames(
    (0, "CISCO-PROCESS-MIB", "cpmCPUTotalIndex"),
    (0, "CISCO-PROCESS-MIB", "cpmProcessPID"),
)
if mibBuilder.loadTexts:
    cpmProcessExtRevEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessExtRevEntry.setDescription("An entry containing additional information for a particular process. This object deprecates cpmProcessExtEntry.")
_CpmProcExtMemAllocatedRev_Type = Gauge32
_CpmProcExtMemAllocatedRev_Object = MibTableColumn
cpmProcExtMemAllocatedRev = _CpmProcExtMemAllocatedRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 1),
    _CpmProcExtMemAllocatedRev_Type()
)
cpmProcExtMemAllocatedRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtMemAllocatedRev.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcExtMemAllocatedRev.setUnits("bytes")
if mibBuilder.loadTexts:
    cpmProcExtMemAllocatedRev.setDescription("The sum of all the dynamically allocated memory that this process has received from the system. This includes memory that may have been returned. The sum of freed memory is provided by cpmProcExtMemFreedRev. This object deprecates cpmProcExtMemAllocated.")
_CpmProcExtMemFreedRev_Type = Gauge32
_CpmProcExtMemFreedRev_Object = MibTableColumn
cpmProcExtMemFreedRev = _CpmProcExtMemFreedRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 2),
    _CpmProcExtMemFreedRev_Type()
)
cpmProcExtMemFreedRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtMemFreedRev.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcExtMemFreedRev.setUnits("bytes")
if mibBuilder.loadTexts:
    cpmProcExtMemFreedRev.setDescription("The sum of all memory that this process has returned to the system. This object deprecates cpmProcExtMemFreed.")
_CpmProcExtInvokedRev_Type = Counter32
_CpmProcExtInvokedRev_Object = MibTableColumn
cpmProcExtInvokedRev = _CpmProcExtInvokedRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 3),
    _CpmProcExtInvokedRev_Type()
)
cpmProcExtInvokedRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtInvokedRev.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcExtInvokedRev.setDescription("The number of times since cpmTimeCreated that the process has been invoked. This object deprecates cpmProcExtInvoked.")
_CpmProcExtRuntimeRev_Type = Counter32
_CpmProcExtRuntimeRev_Object = MibTableColumn
cpmProcExtRuntimeRev = _CpmProcExtRuntimeRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 4),
    _CpmProcExtRuntimeRev_Type()
)
cpmProcExtRuntimeRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtRuntimeRev.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcExtRuntimeRev.setUnits("microseconds")
if mibBuilder.loadTexts:
    cpmProcExtRuntimeRev.setDescription("The amount of CPU time the process has used, in microseconds. This object deprecates cpmProcExtRuntime.")


class _CpmProcExtUtil5SecRev_Type(Gauge32):
    """Custom type cpmProcExtUtil5SecRev based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpmProcExtUtil5SecRev_Type.__name__ = "Gauge32"
_CpmProcExtUtil5SecRev_Object = MibTableColumn
cpmProcExtUtil5SecRev = _CpmProcExtUtil5SecRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 5),
    _CpmProcExtUtil5SecRev_Type()
)
cpmProcExtUtil5SecRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtUtil5SecRev.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcExtUtil5SecRev.setUnits("percent")
if mibBuilder.loadTexts:
    cpmProcExtUtil5SecRev.setDescription("This object provides a general idea of how busy a process caused the processor to be over a 5 second period. It is determined as a weighted decaying average of the current idle time over the longest idle time. Note that this information should be used as an estimate only. This object deprecates cpmProcExtUtil5Sec and increases the value range to (0..100).")


class _CpmProcExtUtil1MinRev_Type(Gauge32):
    """Custom type cpmProcExtUtil1MinRev based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpmProcExtUtil1MinRev_Type.__name__ = "Gauge32"
_CpmProcExtUtil1MinRev_Object = MibTableColumn
cpmProcExtUtil1MinRev = _CpmProcExtUtil1MinRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 6),
    _CpmProcExtUtil1MinRev_Type()
)
cpmProcExtUtil1MinRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtUtil1MinRev.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcExtUtil1MinRev.setUnits("percent")
if mibBuilder.loadTexts:
    cpmProcExtUtil1MinRev.setDescription("This object provides a general idea of how busy a process caused the processor to be over a 1 minute period. It is determined as a weighted decaying average of the current idle time over the longest idle time. Note that this information should be used as an estimate only. This object deprecates cpmProcExtUtil1Min and increases the value range to (0..100).")


class _CpmProcExtUtil5MinRev_Type(Gauge32):
    """Custom type cpmProcExtUtil5MinRev based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpmProcExtUtil5MinRev_Type.__name__ = "Gauge32"
_CpmProcExtUtil5MinRev_Object = MibTableColumn
cpmProcExtUtil5MinRev = _CpmProcExtUtil5MinRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 7),
    _CpmProcExtUtil5MinRev_Type()
)
cpmProcExtUtil5MinRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtUtil5MinRev.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcExtUtil5MinRev.setUnits("percent")
if mibBuilder.loadTexts:
    cpmProcExtUtil5MinRev.setDescription("This object provides a general idea of how busy a process caused the processor to be over a 5 minute period. It is determined as a weighted decaying average of the current idle time over the longest idle time. Note that this information should be used as an estimate only. This object deprecates cpmProcExtUtil5Min and increases the value range to (0..100).")


class _CpmProcExtPriorityRev_Type(Integer32):
    """Custom type cpmProcExtPriorityRev based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("critical", 1),
          ("high", 2),
          ("normal", 3),
          ("low", 4),
          ("notAssigned", 5))
    )


_CpmProcExtPriorityRev_Type.__name__ = "Integer32"
_CpmProcExtPriorityRev_Object = MibTableColumn
cpmProcExtPriorityRev = _CpmProcExtPriorityRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 8),
    _CpmProcExtPriorityRev_Type()
)
cpmProcExtPriorityRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtPriorityRev.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcExtPriorityRev.setDescription("The priority level at which the process is running. This object deprecates cpmProcExtPriority.")


class _CpmProcessType_Type(Integer32):
    """Custom type cpmProcessType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("posix", 2),
          ("ios", 3))
    )


_CpmProcessType_Type.__name__ = "Integer32"
_CpmProcessType_Object = MibTableColumn
cpmProcessType = _CpmProcessType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 9),
    _CpmProcessType_Type()
)
cpmProcessType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessType.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessType.setDescription("This indicates the kind of process in context.")
_CpmProcessRespawn_Type = TruthValue
_CpmProcessRespawn_Object = MibTableColumn
cpmProcessRespawn = _CpmProcessRespawn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 10),
    _CpmProcessRespawn_Type()
)
cpmProcessRespawn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessRespawn.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessRespawn.setDescription("This indicates whether respawn of a process is enabled or not. If enabled the process in context repawns after it has crashed/stopped.")
_CpmProcessRespawnCount_Type = Counter32
_CpmProcessRespawnCount_Object = MibTableColumn
cpmProcessRespawnCount = _CpmProcessRespawnCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 11),
    _CpmProcessRespawnCount_Type()
)
cpmProcessRespawnCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessRespawnCount.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessRespawnCount.setDescription("This indicates the number of times the process has respawned/restarted.")
_CpmProcessRespawnAfterLastPatch_Type = Counter32
_CpmProcessRespawnAfterLastPatch_Object = MibTableColumn
cpmProcessRespawnAfterLastPatch = _CpmProcessRespawnAfterLastPatch_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 12),
    _CpmProcessRespawnAfterLastPatch_Type()
)
cpmProcessRespawnAfterLastPatch.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessRespawnAfterLastPatch.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessRespawnAfterLastPatch.setDescription("This indicates the number of times a process has restarted after the last patch is applied. This is to determine the stability of the last patch.")


class _CpmProcessMemoryCore_Type(Integer32):
    """Custom type cpmProcessMemoryCore based on Integer32"""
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("mainmem", 2),
          ("mainmemSharedmem", 3),
          ("mainmemText", 4),
          ("mainmemTextSharedmem", 5),
          ("sharedmem", 6),
          ("sparse", 7),
          ("off", 8))
    )


_CpmProcessMemoryCore_Type.__name__ = "Integer32"
_CpmProcessMemoryCore_Object = MibTableColumn
cpmProcessMemoryCore = _CpmProcessMemoryCore_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 13),
    _CpmProcessMemoryCore_Type()
)
cpmProcessMemoryCore.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessMemoryCore.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessMemoryCore.setDescription("This indicates the part of process memory to be dumped when a process crashes. The process memory is used for debugging purposes to trace the root cause of the crash. sparse - Some operating systems support minimal dump of process core like register info, partial stack, partial memory pages especially for critical process to facilitate faster process restart.")
_CpmProcessLastRestartUser_Type = SnmpAdminString
_CpmProcessLastRestartUser_Object = MibTableColumn
cpmProcessLastRestartUser = _CpmProcessLastRestartUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 14),
    _CpmProcessLastRestartUser_Type()
)
cpmProcessLastRestartUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessLastRestartUser.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessLastRestartUser.setDescription("This indicate the user that has last restarted the process or has taken running coredump of the process.")
_CpmProcessTextSegmentSize_Type = Unsigned32
_CpmProcessTextSegmentSize_Object = MibTableColumn
cpmProcessTextSegmentSize = _CpmProcessTextSegmentSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 15),
    _CpmProcessTextSegmentSize_Type()
)
cpmProcessTextSegmentSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessTextSegmentSize.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessTextSegmentSize.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmProcessTextSegmentSize.setDescription("This indicates the text memory of a process and all its shared objects.")
_CpmProcessDataSegmentSize_Type = Gauge32
_CpmProcessDataSegmentSize_Object = MibTableColumn
cpmProcessDataSegmentSize = _CpmProcessDataSegmentSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 16),
    _CpmProcessDataSegmentSize_Type()
)
cpmProcessDataSegmentSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessDataSegmentSize.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessDataSegmentSize.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmProcessDataSegmentSize.setDescription("This indicates the data segment of a process and all its shared objects.")
_CpmProcessStackSize_Type = Gauge32
_CpmProcessStackSize_Object = MibTableColumn
cpmProcessStackSize = _CpmProcessStackSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 17),
    _CpmProcessStackSize_Type()
)
cpmProcessStackSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessStackSize.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessStackSize.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmProcessStackSize.setDescription("This indicates the amount of stack memory used by the process.")
_CpmProcessDynamicMemorySize_Type = Gauge32
_CpmProcessDynamicMemorySize_Object = MibTableColumn
cpmProcessDynamicMemorySize = _CpmProcessDynamicMemorySize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 18),
    _CpmProcessDynamicMemorySize_Type()
)
cpmProcessDynamicMemorySize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessDynamicMemorySize.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessDynamicMemorySize.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmProcessDynamicMemorySize.setDescription("This indicates the amount of dynamic memory being used by the process.")
_CpmProcExtMemAllocatedRevOvrflw_Type = Gauge32
_CpmProcExtMemAllocatedRevOvrflw_Object = MibTableColumn
cpmProcExtMemAllocatedRevOvrflw = _CpmProcExtMemAllocatedRevOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 19),
    _CpmProcExtMemAllocatedRevOvrflw_Type()
)
cpmProcExtMemAllocatedRevOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtMemAllocatedRevOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcExtMemAllocatedRevOvrflw.setUnits("bytes")
if mibBuilder.loadTexts:
    cpmProcExtMemAllocatedRevOvrflw.setDescription("This object represents the upper 32-bit of cpmProcExtMemAllocatedRev. This object needs to be supported only when the value of cpmProcExtMemAllocatedRev exceeds 32-bit, otherwise this object value would be set to 0.")
_CpmProcExtHCMemAllocatedRev_Type = CounterBasedGauge64
_CpmProcExtHCMemAllocatedRev_Object = MibTableColumn
cpmProcExtHCMemAllocatedRev = _CpmProcExtHCMemAllocatedRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 20),
    _CpmProcExtHCMemAllocatedRev_Type()
)
cpmProcExtHCMemAllocatedRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtHCMemAllocatedRev.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcExtHCMemAllocatedRev.setUnits("bytes")
if mibBuilder.loadTexts:
    cpmProcExtHCMemAllocatedRev.setDescription("The sum of all the dynamically allocated memory that this process has received from the system. This includes memory that may have been returned. This object is a 64-bit version of cpmProcExtMemAllocatedRev.")
_CpmProcExtMemFreedRevOvrflw_Type = Gauge32
_CpmProcExtMemFreedRevOvrflw_Object = MibTableColumn
cpmProcExtMemFreedRevOvrflw = _CpmProcExtMemFreedRevOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 21),
    _CpmProcExtMemFreedRevOvrflw_Type()
)
cpmProcExtMemFreedRevOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtMemFreedRevOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcExtMemFreedRevOvrflw.setUnits("bytes")
if mibBuilder.loadTexts:
    cpmProcExtMemFreedRevOvrflw.setDescription("This object represents the upper 32-bit of cpmProcExtMemFreedRev. This object needs to be supported only when the value of cpmProcExtMemFreedRev exceeds 32-bit,otherwise this object value would be set to 0.")
_CpmProcExtHCMemFreedRev_Type = CounterBasedGauge64
_CpmProcExtHCMemFreedRev_Object = MibTableColumn
cpmProcExtHCMemFreedRev = _CpmProcExtHCMemFreedRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 22),
    _CpmProcExtHCMemFreedRev_Type()
)
cpmProcExtHCMemFreedRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcExtHCMemFreedRev.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcExtHCMemFreedRev.setUnits("bytes")
if mibBuilder.loadTexts:
    cpmProcExtHCMemFreedRev.setDescription("The sum of all memory that this process has returned to the system. This object is a 64-bit version of cpmProcExtMemFreedRev.")
_CpmProcessTextSegmentSizeOvrflw_Type = Unsigned32
_CpmProcessTextSegmentSizeOvrflw_Object = MibTableColumn
cpmProcessTextSegmentSizeOvrflw = _CpmProcessTextSegmentSizeOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 23),
    _CpmProcessTextSegmentSizeOvrflw_Type()
)
cpmProcessTextSegmentSizeOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessTextSegmentSizeOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessTextSegmentSizeOvrflw.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmProcessTextSegmentSizeOvrflw.setDescription("This object represents the upper 32-bit of cpmProcessTextSegmentSize. This object needs to be supported only when the value of cpmProcessTextSegmentSize exceeds 32-bit, otherwise this object value would be set to 0.")
_CpmProcessHCTextSegmentSize_Type = Unsigned64
_CpmProcessHCTextSegmentSize_Object = MibTableColumn
cpmProcessHCTextSegmentSize = _CpmProcessHCTextSegmentSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 24),
    _CpmProcessHCTextSegmentSize_Type()
)
cpmProcessHCTextSegmentSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessHCTextSegmentSize.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessHCTextSegmentSize.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmProcessHCTextSegmentSize.setDescription("This indicates the text memory of a process and all its shared objects. This object is a 64-bit version of cpmProcessTextSegmentSize.")
_CpmProcessDataSegmentSizeOvrflw_Type = Gauge32
_CpmProcessDataSegmentSizeOvrflw_Object = MibTableColumn
cpmProcessDataSegmentSizeOvrflw = _CpmProcessDataSegmentSizeOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 25),
    _CpmProcessDataSegmentSizeOvrflw_Type()
)
cpmProcessDataSegmentSizeOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessDataSegmentSizeOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessDataSegmentSizeOvrflw.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmProcessDataSegmentSizeOvrflw.setDescription("This object represents the upper 32-bit of cpmProcessDataSegmentSize. This object needs to be supported only when the value of cpmProcessDataSegmentSize exceeds 32-bit, otherwise this object value would be set to 0.")
_CpmProcessHCDataSegmentSize_Type = CounterBasedGauge64
_CpmProcessHCDataSegmentSize_Object = MibTableColumn
cpmProcessHCDataSegmentSize = _CpmProcessHCDataSegmentSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 26),
    _CpmProcessHCDataSegmentSize_Type()
)
cpmProcessHCDataSegmentSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessHCDataSegmentSize.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessHCDataSegmentSize.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmProcessHCDataSegmentSize.setDescription("This indicates the data segment of a process and all its shared objects.. This object is a 64-bit version of cpmProcessDataSegmentSize.")
_CpmProcessStackSizeOvrflw_Type = Gauge32
_CpmProcessStackSizeOvrflw_Object = MibTableColumn
cpmProcessStackSizeOvrflw = _CpmProcessStackSizeOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 27),
    _CpmProcessStackSizeOvrflw_Type()
)
cpmProcessStackSizeOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessStackSizeOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessStackSizeOvrflw.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmProcessStackSizeOvrflw.setDescription("This object represents the upper 32-bit of cpmProcessStackSize. This object needs to be supported only when the value of cpmProcessStackSize exceeds 32-bit, otherwise this object value would be set to 0.")
_CpmProcessHCStackSize_Type = CounterBasedGauge64
_CpmProcessHCStackSize_Object = MibTableColumn
cpmProcessHCStackSize = _CpmProcessHCStackSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 28),
    _CpmProcessHCStackSize_Type()
)
cpmProcessHCStackSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessHCStackSize.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessHCStackSize.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmProcessHCStackSize.setDescription("This indicates the amount of stack memory used by the process. This object is a 64-bit version of cpmProcessStackSize.")
_CpmProcessDynamicMemorySizeOvrflw_Type = Gauge32
_CpmProcessDynamicMemorySizeOvrflw_Object = MibTableColumn
cpmProcessDynamicMemorySizeOvrflw = _CpmProcessDynamicMemorySizeOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 29),
    _CpmProcessDynamicMemorySizeOvrflw_Type()
)
cpmProcessDynamicMemorySizeOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessDynamicMemorySizeOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessDynamicMemorySizeOvrflw.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmProcessDynamicMemorySizeOvrflw.setDescription("This object represents the upper 32-bit of cpmProcessDynamicMemorySize. This object needs to be supported only when the value of cpmProcessDynamicMemorySize exceeds 32-bit, otherwise this object value would be set to 0.")
_CpmProcessHCDynamicMemorySize_Type = CounterBasedGauge64
_CpmProcessHCDynamicMemorySize_Object = MibTableColumn
cpmProcessHCDynamicMemorySize = _CpmProcessHCDynamicMemorySize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 3, 1, 30),
    _CpmProcessHCDynamicMemorySize_Type()
)
cpmProcessHCDynamicMemorySize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmProcessHCDynamicMemorySize.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessHCDynamicMemorySize.setUnits("kilo-bytes")
if mibBuilder.loadTexts:
    cpmProcessHCDynamicMemorySize.setDescription("This indicates the amount of dynamic memory being used by the process. This object is a 64-bit version of cpmProcessDynamicMemorySize.")
_CpmCPUThresholdTable_Object = MibTable
cpmCPUThresholdTable = _CpmCPUThresholdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cpmCPUThresholdTable.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUThresholdTable.setDescription("This table contains the information about the thresholding values for CPU , configured by the user.")
_CpmCPUThresholdEntry_Object = MibTableRow
cpmCPUThresholdEntry = _CpmCPUThresholdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 4, 1)
)
cpmCPUThresholdEntry.setIndexNames(
    (0, "CISCO-PROCESS-MIB", "cpmCPUTotalIndex"),
    (0, "CISCO-PROCESS-MIB", "cpmCPUThresholdClass"),
)
if mibBuilder.loadTexts:
    cpmCPUThresholdEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUThresholdEntry.setDescription("An entry containing information about CPU thresholding parameters. cpmCPUTotalIndex identifies the CPU (or group of CPUs) for which this configuration applies.")


class _CpmCPUThresholdClass_Type(Integer32):
    """Custom type cpmCPUThresholdClass based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("total", 1),
          ("interrupt", 2),
          ("process", 3))
    )


_CpmCPUThresholdClass_Type.__name__ = "Integer32"
_CpmCPUThresholdClass_Object = MibTableColumn
cpmCPUThresholdClass = _CpmCPUThresholdClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 4, 1, 1),
    _CpmCPUThresholdClass_Type()
)
cpmCPUThresholdClass.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpmCPUThresholdClass.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUThresholdClass.setDescription("Value of this object indicates the type of utilization, which is monitored. The total(1) indicates the total CPU utilization, interrupt(2) indicates the the CPU utilization in interrupt context and process(3) indicates the CPU utilization in the process level execution context.")


class _CpmCPURisingThresholdValue_Type(Unsigned32):
    """Custom type cpmCPURisingThresholdValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CpmCPURisingThresholdValue_Type.__name__ = "Unsigned32"
_CpmCPURisingThresholdValue_Object = MibTableColumn
cpmCPURisingThresholdValue = _CpmCPURisingThresholdValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 4, 1, 2),
    _CpmCPURisingThresholdValue_Type()
)
cpmCPURisingThresholdValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpmCPURisingThresholdValue.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPURisingThresholdValue.setDescription("The percentage rising threshold value configured by the user. The value indicates, if the percentage CPU utilization is equal to or above this value for cpmCPURisingThresholdPeriod duration then send a cpmCPURisingThreshold notification to the NMS.")


class _CpmCPURisingThresholdPeriod_Type(Unsigned32):
    """Custom type cpmCPURisingThresholdPeriod based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 4294967295),
    )


_CpmCPURisingThresholdPeriod_Type.__name__ = "Unsigned32"
_CpmCPURisingThresholdPeriod_Object = MibTableColumn
cpmCPURisingThresholdPeriod = _CpmCPURisingThresholdPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 4, 1, 3),
    _CpmCPURisingThresholdPeriod_Type()
)
cpmCPURisingThresholdPeriod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpmCPURisingThresholdPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPURisingThresholdPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cpmCPURisingThresholdPeriod.setDescription("This is an observation interval. The value of this object indicates that the CPU utilization should be above cpmCPURisingThresholdValue for this duration to send a cpmCPURisingThreshold notification to the NMS.")


class _CpmCPUFallingThresholdValue_Type(Unsigned32):
    """Custom type cpmCPUFallingThresholdValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CpmCPUFallingThresholdValue_Type.__name__ = "Unsigned32"
_CpmCPUFallingThresholdValue_Object = MibTableColumn
cpmCPUFallingThresholdValue = _CpmCPUFallingThresholdValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 4, 1, 4),
    _CpmCPUFallingThresholdValue_Type()
)
cpmCPUFallingThresholdValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpmCPUFallingThresholdValue.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUFallingThresholdValue.setDescription("The percentage falling threshold value configured by the user. The value indicates, if the percentage CPU utilization is equal to or below this value for cpmCPUFallingThresholdPeriod duration then send a cpmCPUFallingThreshold notification to the NMS.")


class _CpmCPUFallingThresholdPeriod_Type(Unsigned32):
    """Custom type cpmCPUFallingThresholdPeriod based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 4294967295),
    )


_CpmCPUFallingThresholdPeriod_Type.__name__ = "Unsigned32"
_CpmCPUFallingThresholdPeriod_Object = MibTableColumn
cpmCPUFallingThresholdPeriod = _CpmCPUFallingThresholdPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 4, 1, 5),
    _CpmCPUFallingThresholdPeriod_Type()
)
cpmCPUFallingThresholdPeriod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpmCPUFallingThresholdPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUFallingThresholdPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cpmCPUFallingThresholdPeriod.setDescription("This is an observation interval. The value of this object indicates that CPU utilization should be below cpmCPUFallingThresholdValue for this duration to send a cpmCPURisingThreshold notification to the NMS.")
_CpmCPUThresholdEntryStatus_Type = RowStatus
_CpmCPUThresholdEntryStatus_Object = MibTableColumn
cpmCPUThresholdEntryStatus = _CpmCPUThresholdEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 4, 1, 6),
    _CpmCPUThresholdEntryStatus_Type()
)
cpmCPUThresholdEntryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpmCPUThresholdEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUThresholdEntryStatus.setDescription("The status of this table entry.")
_CpmCPUHistory_ObjectIdentity = ObjectIdentity
cpmCPUHistory = _CpmCPUHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 5)
)


class _CpmCPUHistoryThreshold_Type(Unsigned32):
    """Custom type cpmCPUHistoryThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CpmCPUHistoryThreshold_Type.__name__ = "Unsigned32"
_CpmCPUHistoryThreshold_Object = MibScalar
cpmCPUHistoryThreshold = _CpmCPUHistoryThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 5, 1),
    _CpmCPUHistoryThreshold_Type()
)
cpmCPUHistoryThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpmCPUHistoryThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUHistoryThreshold.setDescription("The user configured value of this object gives the minimum percent CPU utilization of a process in the last cpmCPUMonInterval duration required to be a member of history table. When this object is changed the new value will have effect in the next interval.")


class _CpmCPUHistorySize_Type(Unsigned32):
    """Custom type cpmCPUHistorySize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CpmCPUHistorySize_Type.__name__ = "Unsigned32"
_CpmCPUHistorySize_Object = MibScalar
cpmCPUHistorySize = _CpmCPUHistorySize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 5, 2),
    _CpmCPUHistorySize_Type()
)
cpmCPUHistorySize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpmCPUHistorySize.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUHistorySize.setDescription("A value configured by the user which specifies the number of reports in the history table. A report contains set of processes which crossed the cpmCPUHistoryThreshold in the last cpmCPUMonInterval along with the time at which this report is created, total and interrupt CPU utilizations. When this object is changed the new value will have effect in the next interval.")
_CpmCPUHistoryTable_Object = MibTable
cpmCPUHistoryTable = _CpmCPUHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 5, 3)
)
if mibBuilder.loadTexts:
    cpmCPUHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUHistoryTable.setDescription("A list of CPU utilization history entries.")
_CpmCPUHistoryEntry_Object = MibTableRow
cpmCPUHistoryEntry = _CpmCPUHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 5, 3, 1)
)
cpmCPUHistoryEntry.setIndexNames(
    (0, "CISCO-PROCESS-MIB", "cpmCPUTotalIndex"),
    (0, "CISCO-PROCESS-MIB", "cpmCPUHistoryReportId"),
)
if mibBuilder.loadTexts:
    cpmCPUHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUHistoryEntry.setDescription("A historical sample of CPU utilization statistics. cpmCPUTotalIndex identifies the CPU (or group of CPUs) for which this history is collected. When the cpmCPUHistorySize is reached the least recent entry is lost.")
_CpmCPUHistoryReportId_Type = Unsigned32
_CpmCPUHistoryReportId_Object = MibTableColumn
cpmCPUHistoryReportId = _CpmCPUHistoryReportId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 5, 3, 1, 1),
    _CpmCPUHistoryReportId_Type()
)
cpmCPUHistoryReportId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpmCPUHistoryReportId.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUHistoryReportId.setDescription("All the entries which are created at the same time will have same value for this object. When the configured threshold for being a part of History table is reached then the qualified processes become the part of history table. The entries which became the part of history table at one instant will have the same value for this object. When this object reaches the max index value then it will wrap around.")


class _CpmCPUHistoryReportSize_Type(Unsigned32):
    """Custom type cpmCPUHistoryReportSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpmCPUHistoryReportSize_Type.__name__ = "Unsigned32"
_CpmCPUHistoryReportSize_Object = MibTableColumn
cpmCPUHistoryReportSize = _CpmCPUHistoryReportSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 5, 3, 1, 2),
    _CpmCPUHistoryReportSize_Type()
)
cpmCPUHistoryReportSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUHistoryReportSize.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUHistoryReportSize.setDescription("The number of process entries in a report. This object gives information about how many processes became a part of history table at one instant.")


class _CpmCPUHistoryTotalUtil_Type(Gauge32):
    """Custom type cpmCPUHistoryTotalUtil based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpmCPUHistoryTotalUtil_Type.__name__ = "Gauge32"
_CpmCPUHistoryTotalUtil_Object = MibTableColumn
cpmCPUHistoryTotalUtil = _CpmCPUHistoryTotalUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 5, 3, 1, 3),
    _CpmCPUHistoryTotalUtil_Type()
)
cpmCPUHistoryTotalUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUHistoryTotalUtil.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUHistoryTotalUtil.setUnits("percent")
if mibBuilder.loadTexts:
    cpmCPUHistoryTotalUtil.setDescription("Total percentage of CPU utilization at cpmCPUHistoryCreated.")


class _CpmCPUHistoryInterruptUtil_Type(Gauge32):
    """Custom type cpmCPUHistoryInterruptUtil based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpmCPUHistoryInterruptUtil_Type.__name__ = "Gauge32"
_CpmCPUHistoryInterruptUtil_Object = MibTableColumn
cpmCPUHistoryInterruptUtil = _CpmCPUHistoryInterruptUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 5, 3, 1, 4),
    _CpmCPUHistoryInterruptUtil_Type()
)
cpmCPUHistoryInterruptUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUHistoryInterruptUtil.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUHistoryInterruptUtil.setUnits("percent")
if mibBuilder.loadTexts:
    cpmCPUHistoryInterruptUtil.setDescription("Percentage of CPU utilization in the interrupt context at cpmCPUHistoryCreated.")
_CpmCPUHistoryCreatedTime_Type = TimeStamp
_CpmCPUHistoryCreatedTime_Object = MibTableColumn
cpmCPUHistoryCreatedTime = _CpmCPUHistoryCreatedTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 5, 3, 1, 5),
    _CpmCPUHistoryCreatedTime_Type()
)
cpmCPUHistoryCreatedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUHistoryCreatedTime.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUHistoryCreatedTime.setDescription("Time stamp with respect to sysUpTime indicating the time at which this report is created.")
_CpmCPUProcessHistoryTable_Object = MibTable
cpmCPUProcessHistoryTable = _CpmCPUProcessHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 5, 4)
)
if mibBuilder.loadTexts:
    cpmCPUProcessHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUProcessHistoryTable.setDescription("A list of process history entries. This table contains CPU utilization of processes which crossed the cpmCPUHistoryThreshold.")
_CpmCPUProcessHistoryEntry_Object = MibTableRow
cpmCPUProcessHistoryEntry = _CpmCPUProcessHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 5, 4, 1)
)
cpmCPUProcessHistoryEntry.setIndexNames(
    (0, "CISCO-PROCESS-MIB", "cpmCPUTotalIndex"),
    (0, "CISCO-PROCESS-MIB", "cpmCPUHistoryReportId"),
    (0, "CISCO-PROCESS-MIB", "cpmCPUProcessHistoryIndex"),
)
if mibBuilder.loadTexts:
    cpmCPUProcessHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUProcessHistoryEntry.setDescription("A historical sample of process utilization statistics. The entries in this table will have corresponding entires in the cpmCPUHistoryTable. The entries in this table get deleted when the entry associated with this entry in the cpmCPUHistoryTable gets deleted.")


class _CpmCPUProcessHistoryIndex_Type(Unsigned32):
    """Custom type cpmCPUProcessHistoryIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CpmCPUProcessHistoryIndex_Type.__name__ = "Unsigned32"
_CpmCPUProcessHistoryIndex_Object = MibTableColumn
cpmCPUProcessHistoryIndex = _CpmCPUProcessHistoryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 5, 4, 1, 1),
    _CpmCPUProcessHistoryIndex_Type()
)
cpmCPUProcessHistoryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpmCPUProcessHistoryIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUProcessHistoryIndex.setDescription("An index that uniquely identifies an entry in the cmpCPUProcessHistory table among those in the same report. This index is between 1 to N, where N is the cpmCPUHistoryReportSize.")


class _CpmCPUHistoryProcId_Type(Unsigned32):
    """Custom type cpmCPUHistoryProcId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CpmCPUHistoryProcId_Type.__name__ = "Unsigned32"
_CpmCPUHistoryProcId_Object = MibTableColumn
cpmCPUHistoryProcId = _CpmCPUHistoryProcId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 5, 4, 1, 2),
    _CpmCPUHistoryProcId_Type()
)
cpmCPUHistoryProcId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUHistoryProcId.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUHistoryProcId.setDescription("The process Id associated with this entry.")
_CpmCPUHistoryProcName_Type = DisplayString
_CpmCPUHistoryProcName_Object = MibTableColumn
cpmCPUHistoryProcName = _CpmCPUHistoryProcName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 5, 4, 1, 3),
    _CpmCPUHistoryProcName_Type()
)
cpmCPUHistoryProcName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUHistoryProcName.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUHistoryProcName.setDescription("The process name associated with this entry.")
_CpmCPUHistoryProcCreated_Type = TimeStamp
_CpmCPUHistoryProcCreated_Object = MibTableColumn
cpmCPUHistoryProcCreated = _CpmCPUHistoryProcCreated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 5, 4, 1, 4),
    _CpmCPUHistoryProcCreated_Type()
)
cpmCPUHistoryProcCreated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUHistoryProcCreated.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUHistoryProcCreated.setDescription("The time when the process was created. The process ID and the time when the process was created, uniquely identifies a process.")


class _CpmCPUHistoryProcUtil_Type(Gauge32):
    """Custom type cpmCPUHistoryProcUtil based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpmCPUHistoryProcUtil_Type.__name__ = "Gauge32"
_CpmCPUHistoryProcUtil_Object = MibTableColumn
cpmCPUHistoryProcUtil = _CpmCPUHistoryProcUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 2, 5, 4, 1, 5),
    _CpmCPUHistoryProcUtil_Type()
)
cpmCPUHistoryProcUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCPUHistoryProcUtil.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUHistoryProcUtil.setUnits("percent")
if mibBuilder.loadTexts:
    cpmCPUHistoryProcUtil.setDescription("The percentage CPU utilization of a process at cpmCPUHistoryCreatedTime.")
_CpmThread_ObjectIdentity = ObjectIdentity
cpmThread = _CpmThread_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 3)
)
_CpmThreadTable_Object = MibTable
cpmThreadTable = _CpmThreadTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cpmThreadTable.setStatus("current")
if mibBuilder.loadTexts:
    cpmThreadTable.setDescription("This table contains generic information about POSIX threads in the device.")
_CpmThreadEntry_Object = MibTableRow
cpmThreadEntry = _CpmThreadEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 3, 1, 1)
)
cpmThreadEntry.setIndexNames(
    (0, "CISCO-PROCESS-MIB", "cpmCPUTotalIndex"),
    (0, "CISCO-PROCESS-MIB", "cpmProcessPID"),
    (0, "CISCO-PROCESS-MIB", "cpmThreadID"),
)
if mibBuilder.loadTexts:
    cpmThreadEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpmThreadEntry.setDescription("An entry containing the general statistics of a POSIX thread.")
_CpmThreadID_Type = Unsigned32
_CpmThreadID_Object = MibTableColumn
cpmThreadID = _CpmThreadID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 3, 1, 1, 1),
    _CpmThreadID_Type()
)
cpmThreadID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpmThreadID.setStatus("current")
if mibBuilder.loadTexts:
    cpmThreadID.setDescription("This object contains the thread ID. ThreadID is Unique per process.")
_CpmThreadName_Type = SnmpAdminString
_CpmThreadName_Object = MibTableColumn
cpmThreadName = _CpmThreadName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 3, 1, 1, 2),
    _CpmThreadName_Type()
)
cpmThreadName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmThreadName.setStatus("current")
if mibBuilder.loadTexts:
    cpmThreadName.setDescription("This object represents the name of the thread. Thread names need not be unique. Hence statistics should be analyzed against thread ID.")


class _CpmThreadPriority_Type(Unsigned32):
    """Custom type cpmThreadPriority based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 63),
    )


_CpmThreadPriority_Type.__name__ = "Unsigned32"
_CpmThreadPriority_Object = MibTableColumn
cpmThreadPriority = _CpmThreadPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 3, 1, 1, 3),
    _CpmThreadPriority_Type()
)
cpmThreadPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmThreadPriority.setStatus("current")
if mibBuilder.loadTexts:
    cpmThreadPriority.setDescription("This object indicates the priority of a POSIX thread. The higher the number, the higher the priority of the thread over other threads.")


class _CpmThreadState_Type(Integer32):
    """Custom type cpmThreadState based on Integer32"""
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
              14,
              15,
              16,
              17,
              18)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("dead", 2),
          ("running", 3),
          ("ready", 4),
          ("stopped", 5),
          ("send", 6),
          ("receive", 7),
          ("reply", 8),
          ("stack", 9),
          ("waitpage", 10),
          ("sigsuspend", 11),
          ("sigwaitinfo", 12),
          ("nanosleep", 13),
          ("mutex", 14),
          ("condvar", 15),
          ("join", 16),
          ("intr", 17),
          ("sem", 18))
    )


_CpmThreadState_Type.__name__ = "Integer32"
_CpmThreadState_Object = MibTableColumn
cpmThreadState = _CpmThreadState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 3, 1, 1, 4),
    _CpmThreadState_Type()
)
cpmThreadState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmThreadState.setStatus("current")
if mibBuilder.loadTexts:
    cpmThreadState.setDescription("This object indicates the current state of a thread. Running state means that the thread is actively consumig CPU. All the other states are just waiting states. The valid states are: other - Any other state apart from the listed ones. dead - Kernel is waiting to release the thread's resources. running - Actively running on a CPU. ready - Not running on a CPU, but is ready to run (one or more higher or equal priority threads are running). stopped - Suspended (SIGSTOP signal). send - Waiting for a server to receive a message. receive - Waiting for a client to send a message. reply - Waiting for a server to reply to a message. stack - Waiting for more stack to be allocated. waitpage - Waiting for process manager to resolve a fault on a page. sigsuspend - Suspended for a signal. sigwaitinfo - Waiting for a signal. nanosleep - Sleeping for a period of time. mutex - Waiting to acquire a mutex condvar - Waiting for a condition variable to be signalled. join - Waiting for the completion of another thread. intr - Waiting for an interrupt. sem - Waiting to acquire a semaphore.")
_CpmThreadBlockingProcess_Type = RowPointer
_CpmThreadBlockingProcess_Object = MibTableColumn
cpmThreadBlockingProcess = _CpmThreadBlockingProcess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 3, 1, 1, 5),
    _CpmThreadBlockingProcess_Type()
)
cpmThreadBlockingProcess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmThreadBlockingProcess.setStatus("current")
if mibBuilder.loadTexts:
    cpmThreadBlockingProcess.setDescription("This object identifies the process on which the current thread is blocked on. This points to the cpmProcessTable of the process on which the thread in context is blocked. This is valid only to threads which are either in send/reply states. For the rest of the threads it is returned as 0.0")
_CpmThreadCpuUtilization_Type = Gauge32
_CpmThreadCpuUtilization_Object = MibTableColumn
cpmThreadCpuUtilization = _CpmThreadCpuUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 3, 1, 1, 6),
    _CpmThreadCpuUtilization_Type()
)
cpmThreadCpuUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmThreadCpuUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cpmThreadCpuUtilization.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cpmThreadCpuUtilization.setDescription("This object provides a general idea on how busy the thread in context caused the processor to be.")
_CpmThreadStackSize_Type = Gauge32
_CpmThreadStackSize_Object = MibTableColumn
cpmThreadStackSize = _CpmThreadStackSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 3, 1, 1, 7),
    _CpmThreadStackSize_Type()
)
cpmThreadStackSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmThreadStackSize.setStatus("current")
if mibBuilder.loadTexts:
    cpmThreadStackSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cpmThreadStackSize.setDescription("This object indicates the stack size allocated to the thread in context.")
_CpmThreadStackSizeOvrflw_Type = Gauge32
_CpmThreadStackSizeOvrflw_Object = MibTableColumn
cpmThreadStackSizeOvrflw = _CpmThreadStackSizeOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 3, 1, 1, 8),
    _CpmThreadStackSizeOvrflw_Type()
)
cpmThreadStackSizeOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmThreadStackSizeOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cpmThreadStackSizeOvrflw.setUnits("bytes")
if mibBuilder.loadTexts:
    cpmThreadStackSizeOvrflw.setDescription("This object represents the upper 32-bit of cpmThreadStackSize. This object needs to be supported only when the value of cpmThreadStackSize exceeds 32-bit, otherwise this object value would be set to 0.")
_CpmThreadHCStackSize_Type = CounterBasedGauge64
_CpmThreadHCStackSize_Object = MibTableColumn
cpmThreadHCStackSize = _CpmThreadHCStackSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 3, 1, 1, 9),
    _CpmThreadHCStackSize_Type()
)
cpmThreadHCStackSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmThreadHCStackSize.setStatus("current")
if mibBuilder.loadTexts:
    cpmThreadHCStackSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cpmThreadHCStackSize.setDescription("This object indicates the stack size allocated to the thread in context. This object is a 64-bit version of cpmThreadStackSize.")
_CpmVirtualProcess_ObjectIdentity = ObjectIdentity
cpmVirtualProcess = _CpmVirtualProcess_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 4)
)
_CpmVirtualProcessTable_Object = MibTable
cpmVirtualProcessTable = _CpmVirtualProcessTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cpmVirtualProcessTable.setStatus("current")
if mibBuilder.loadTexts:
    cpmVirtualProcessTable.setDescription("This table contains information about virtual processes in a virtual machine.")
_CpmVirtualProcessEntry_Object = MibTableRow
cpmVirtualProcessEntry = _CpmVirtualProcessEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 4, 1, 1)
)
cpmVirtualProcessEntry.setIndexNames(
    (0, "CISCO-PROCESS-MIB", "cpmCPUTotalIndex"),
    (0, "CISCO-PROCESS-MIB", "cpmProcessPID"),
    (0, "CISCO-PROCESS-MIB", "cpmVirtualProcessID"),
)
if mibBuilder.loadTexts:
    cpmVirtualProcessEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpmVirtualProcessEntry.setDescription("An entry containing the general statistics of a virtual process in a virtual machine.")
_CpmVirtualProcessID_Type = Unsigned32
_CpmVirtualProcessID_Object = MibTableColumn
cpmVirtualProcessID = _CpmVirtualProcessID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 4, 1, 1, 1),
    _CpmVirtualProcessID_Type()
)
cpmVirtualProcessID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpmVirtualProcessID.setStatus("current")
if mibBuilder.loadTexts:
    cpmVirtualProcessID.setDescription("This object indicates the process ID of a virtual process. PID is unique only inside one address space. Virtual process PID should be considered along with Parent process cpmProcessPID.")


class _CpmVirtualProcessName_Type(SnmpAdminString):
    """Custom type cpmVirtualProcessName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CpmVirtualProcessName_Type.__name__ = "SnmpAdminString"
_CpmVirtualProcessName_Object = MibTableColumn
cpmVirtualProcessName = _CpmVirtualProcessName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 4, 1, 1, 2),
    _CpmVirtualProcessName_Type()
)
cpmVirtualProcessName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmVirtualProcessName.setStatus("current")
if mibBuilder.loadTexts:
    cpmVirtualProcessName.setDescription("This object indicates the name of a virtual process. If the name is longer than 32 characters, it will be truncated to the first 31 characters, and a `*' will be appended as the last character to imply this is a truncated process name.")


class _CpmVirtualProcessUtil5Sec_Type(Gauge32):
    """Custom type cpmVirtualProcessUtil5Sec based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpmVirtualProcessUtil5Sec_Type.__name__ = "Gauge32"
_CpmVirtualProcessUtil5Sec_Object = MibTableColumn
cpmVirtualProcessUtil5Sec = _CpmVirtualProcessUtil5Sec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 4, 1, 1, 3),
    _CpmVirtualProcessUtil5Sec_Type()
)
cpmVirtualProcessUtil5Sec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmVirtualProcessUtil5Sec.setStatus("current")
if mibBuilder.loadTexts:
    cpmVirtualProcessUtil5Sec.setUnits("percent")
if mibBuilder.loadTexts:
    cpmVirtualProcessUtil5Sec.setDescription("This indicates an estimated CPU utilization by a virtual process over the last 5 seconds.")


class _CpmVirtualProcessUtil1Min_Type(Gauge32):
    """Custom type cpmVirtualProcessUtil1Min based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpmVirtualProcessUtil1Min_Type.__name__ = "Gauge32"
_CpmVirtualProcessUtil1Min_Object = MibTableColumn
cpmVirtualProcessUtil1Min = _CpmVirtualProcessUtil1Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 4, 1, 1, 4),
    _CpmVirtualProcessUtil1Min_Type()
)
cpmVirtualProcessUtil1Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmVirtualProcessUtil1Min.setStatus("current")
if mibBuilder.loadTexts:
    cpmVirtualProcessUtil1Min.setUnits("percent")
if mibBuilder.loadTexts:
    cpmVirtualProcessUtil1Min.setDescription("This indicates an estimated CPU utilization by a virtual process over the last one minute.")


class _CpmVirtualProcessUtil5Min_Type(Gauge32):
    """Custom type cpmVirtualProcessUtil5Min based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CpmVirtualProcessUtil5Min_Type.__name__ = "Gauge32"
_CpmVirtualProcessUtil5Min_Object = MibTableColumn
cpmVirtualProcessUtil5Min = _CpmVirtualProcessUtil5Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 4, 1, 1, 5),
    _CpmVirtualProcessUtil5Min_Type()
)
cpmVirtualProcessUtil5Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmVirtualProcessUtil5Min.setStatus("current")
if mibBuilder.loadTexts:
    cpmVirtualProcessUtil5Min.setUnits("percent")
if mibBuilder.loadTexts:
    cpmVirtualProcessUtil5Min.setDescription("This indicates an estimated CPU utilization by a virtual process over the last 5 minutes.")
_CpmVirtualProcessMemAllocated_Type = Gauge32
_CpmVirtualProcessMemAllocated_Object = MibTableColumn
cpmVirtualProcessMemAllocated = _CpmVirtualProcessMemAllocated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 4, 1, 1, 6),
    _CpmVirtualProcessMemAllocated_Type()
)
cpmVirtualProcessMemAllocated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmVirtualProcessMemAllocated.setStatus("current")
if mibBuilder.loadTexts:
    cpmVirtualProcessMemAllocated.setUnits("bytes")
if mibBuilder.loadTexts:
    cpmVirtualProcessMemAllocated.setDescription("This object indicates the memory allocated by the virtual process inside the address space of a process running on Native OS.")
_CpmVirtualProcessMemFreed_Type = Gauge32
_CpmVirtualProcessMemFreed_Object = MibTableColumn
cpmVirtualProcessMemFreed = _CpmVirtualProcessMemFreed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 4, 1, 1, 7),
    _CpmVirtualProcessMemFreed_Type()
)
cpmVirtualProcessMemFreed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmVirtualProcessMemFreed.setStatus("current")
if mibBuilder.loadTexts:
    cpmVirtualProcessMemFreed.setUnits("bytes")
if mibBuilder.loadTexts:
    cpmVirtualProcessMemFreed.setDescription("This object indicates the memory freed by the virtual process inside the address space of a process running on Native OS.")
_CpmVirtualProcessInvokeCount_Type = Counter32
_CpmVirtualProcessInvokeCount_Object = MibTableColumn
cpmVirtualProcessInvokeCount = _CpmVirtualProcessInvokeCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 4, 1, 1, 8),
    _CpmVirtualProcessInvokeCount_Type()
)
cpmVirtualProcessInvokeCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmVirtualProcessInvokeCount.setStatus("current")
if mibBuilder.loadTexts:
    cpmVirtualProcessInvokeCount.setDescription("The number of times a virtual process is invoked.")
_CpmVirtualProcessRuntime_Type = Counter32
_CpmVirtualProcessRuntime_Object = MibTableColumn
cpmVirtualProcessRuntime = _CpmVirtualProcessRuntime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 4, 1, 1, 9),
    _CpmVirtualProcessRuntime_Type()
)
cpmVirtualProcessRuntime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmVirtualProcessRuntime.setStatus("current")
if mibBuilder.loadTexts:
    cpmVirtualProcessRuntime.setUnits("microseconds")
if mibBuilder.loadTexts:
    cpmVirtualProcessRuntime.setDescription("The amount of CPU time a virtual process has used in microseconds.")
_CpmVirtualProcessMemAllocatedOvrflw_Type = Gauge32
_CpmVirtualProcessMemAllocatedOvrflw_Object = MibTableColumn
cpmVirtualProcessMemAllocatedOvrflw = _CpmVirtualProcessMemAllocatedOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 4, 1, 1, 10),
    _CpmVirtualProcessMemAllocatedOvrflw_Type()
)
cpmVirtualProcessMemAllocatedOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmVirtualProcessMemAllocatedOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cpmVirtualProcessMemAllocatedOvrflw.setUnits("bytes")
if mibBuilder.loadTexts:
    cpmVirtualProcessMemAllocatedOvrflw.setDescription("This object represents the upper 32-bit of cpmVirtualProcessMemAllocated. This object needs to be supported only when the value of cpmVirtualProcessMemAllocated exceeds 32-bit, otherwise this object value would be set to 0.")
_CpmVirtualProcessHCMemAllocated_Type = CounterBasedGauge64
_CpmVirtualProcessHCMemAllocated_Object = MibTableColumn
cpmVirtualProcessHCMemAllocated = _CpmVirtualProcessHCMemAllocated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 4, 1, 1, 11),
    _CpmVirtualProcessHCMemAllocated_Type()
)
cpmVirtualProcessHCMemAllocated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmVirtualProcessHCMemAllocated.setStatus("current")
if mibBuilder.loadTexts:
    cpmVirtualProcessHCMemAllocated.setUnits("bytes")
if mibBuilder.loadTexts:
    cpmVirtualProcessHCMemAllocated.setDescription("This object indicates the memory allocated by the virtual process inside the address space of a process running on Native OS. This object is a 64-bit version of cpmVirtualProcessMemAllocated.")
_CpmVirtualProcessMemFreedOvrflw_Type = Gauge32
_CpmVirtualProcessMemFreedOvrflw_Object = MibTableColumn
cpmVirtualProcessMemFreedOvrflw = _CpmVirtualProcessMemFreedOvrflw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 4, 1, 1, 12),
    _CpmVirtualProcessMemFreedOvrflw_Type()
)
cpmVirtualProcessMemFreedOvrflw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmVirtualProcessMemFreedOvrflw.setStatus("current")
if mibBuilder.loadTexts:
    cpmVirtualProcessMemFreedOvrflw.setUnits("bytes")
if mibBuilder.loadTexts:
    cpmVirtualProcessMemFreedOvrflw.setDescription("This object represents the upper 32-bit of cpmVirtualProcessMemFreed. This object needs to be supported only when the value of cpmVirtualProcessMemFreed exceeds 32-bit, otherwise this object value would be set to 0.")
_CpmVirtualProcessHCMemFreed_Type = CounterBasedGauge64
_CpmVirtualProcessHCMemFreed_Object = MibTableColumn
cpmVirtualProcessHCMemFreed = _CpmVirtualProcessHCMemFreed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 1, 4, 1, 1, 13),
    _CpmVirtualProcessHCMemFreed_Type()
)
cpmVirtualProcessHCMemFreed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmVirtualProcessHCMemFreed.setStatus("current")
if mibBuilder.loadTexts:
    cpmVirtualProcessHCMemFreed.setUnits("bytes")
if mibBuilder.loadTexts:
    cpmVirtualProcessHCMemFreed.setDescription("This object indicates the memory freed by the virtual process inside the address space of a process running on Native OS.This object is a 64-bit version of cpmVirtualProcessMemAllocated.")
_CiscoProcessMIBNotifPrefix_ObjectIdentity = ObjectIdentity
ciscoProcessMIBNotifPrefix = _CiscoProcessMIBNotifPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 2)
)
_CiscoProcessMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoProcessMIBNotifs = _CiscoProcessMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 2, 0)
)
_CiscoProcessMIBConformance_ObjectIdentity = ObjectIdentity
ciscoProcessMIBConformance = _CiscoProcessMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3)
)
_CpmCompliances_ObjectIdentity = ObjectIdentity
cpmCompliances = _CpmCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 1)
)
_CpmGroups_ObjectIdentity = ObjectIdentity
cpmGroups = _CpmGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2)
)
cpmProcessEntry.registerAugmentions(
    ("CISCO-PROCESS-MIB",
     "cpmProcessExtEntry")
)
cpmProcessExtEntry.setIndexNames(*cpmProcessEntry.getIndexNames())

# Managed Objects groups

cpmCPUTotalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 1)
)
cpmCPUTotalGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPUTotalPhysicalIndex"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotal5sec"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotal1min"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotal5min"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotal15min"))
)
if mibBuilder.loadTexts:
    cpmCPUTotalGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmCPUTotalGroup.setDescription("A collection of objects providing CPU load monitoring information. This group is mandatory for all cisco devices. This group is deprecated since the objects cpmCPUTotal5sec, cpmCPUTotal1min and cpmCPUTotal5min are deprecated. A new object cpmCPUTotalGroupRev is added in place of it.")

cpmProcessGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 2)
)
cpmProcessGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmProcessPID"),
        ("CISCO-PROCESS-MIB", "cpmProcessName"),
        ("CISCO-PROCESS-MIB", "cpmProcessuSecs"),
        ("CISCO-PROCESS-MIB", "cpmProcessTimeCreated"))
)
if mibBuilder.loadTexts:
    cpmProcessGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmProcessGroup.setDescription("A collection of objects providing common process monitoring information. This group is mandatory for all cisco devices. This object is deprecated by cpmProcessGroupRev.")

cpmProcessExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 3)
)
cpmProcessExtGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmProcExtMemAllocated"),
        ("CISCO-PROCESS-MIB", "cpmProcExtMemFreed"),
        ("CISCO-PROCESS-MIB", "cpmProcExtInvoked"),
        ("CISCO-PROCESS-MIB", "cpmProcExtRuntime"),
        ("CISCO-PROCESS-MIB", "cpmProcExtUtil5Sec"),
        ("CISCO-PROCESS-MIB", "cpmProcExtUtil1Min"),
        ("CISCO-PROCESS-MIB", "cpmProcExtUtil5Min"),
        ("CISCO-PROCESS-MIB", "cpmProcExtPriority"))
)
if mibBuilder.loadTexts:
    cpmProcessExtGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmProcessExtGroup.setDescription("A collection of objects providing additional and more detailed process monitoring information. This group is mandatory for all cisco devices that have the internal capability to keep this information. This group is deprecated and new group cpmProcessExtGroupRev is added.")

cpmCPUTotalGroupRev = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 4)
)
cpmCPUTotalGroupRev.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPUTotalPhysicalIndex"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotal5secRev"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotal1minRev"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotal5minRev"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotal15minRev"))
)
if mibBuilder.loadTexts:
    cpmCPUTotalGroupRev.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpmCPUTotalGroupRev.setDescription("A collection of objects providing CPU load monitoring information. This group is mandatory for all cisco devices. This group deprecates cpmCPUTotalGroup. This group is deprecated since the object cpmCPUTotal5secRev is deprecated. A new object cpmCPUTotalGroupRev1 is added in place of it.")

cpmProcessExtGroupRev = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 5)
)
cpmProcessExtGroupRev.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmProcExtMemAllocatedRev"),
        ("CISCO-PROCESS-MIB", "cpmProcExtMemFreedRev"),
        ("CISCO-PROCESS-MIB", "cpmProcExtInvokedRev"),
        ("CISCO-PROCESS-MIB", "cpmProcExtRuntimeRev"),
        ("CISCO-PROCESS-MIB", "cpmProcExtUtil5SecRev"),
        ("CISCO-PROCESS-MIB", "cpmProcExtUtil1MinRev"),
        ("CISCO-PROCESS-MIB", "cpmProcExtUtil5MinRev"),
        ("CISCO-PROCESS-MIB", "cpmProcExtPriorityRev"))
)
if mibBuilder.loadTexts:
    cpmProcessExtGroupRev.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessExtGroupRev.setDescription("A collection of objects providing additional and more detailed process monitoring information. This group is mandatory for all cisco devices that have the internal capability to keep this information. This group is formed after deprecating cpmProcessExtGroup. cpmProcExtMemAllocatedRev, cpmProcExtMemFreedRev, cpmProcExtInvokedRev, cpmProcExtRuntimeRev, cpmProcExtUtil5SecRev, cpmProcExtUtil1MinRev and cpmProcExtUtil5MinRev are the new objects added.")

cpmProcessGroupRev = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 6)
)
cpmProcessGroupRev.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmProcessPID"),
        ("CISCO-PROCESS-MIB", "cpmProcessName"),
        ("CISCO-PROCESS-MIB", "cpmProcessAverageUSecs"),
        ("CISCO-PROCESS-MIB", "cpmProcessTimeCreated"))
)
if mibBuilder.loadTexts:
    cpmProcessGroupRev.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessGroupRev.setDescription("A collection of objects providing common process monitoring information. This group is mandatory for all cisco devices. This object deprecates cpmProcessGroup.")

cpmCPUTotalGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 7)
)
cpmCPUTotalGroupRev1.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPUTotalPhysicalIndex"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotal1minRev"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotal5minRev"),
        ("CISCO-PROCESS-MIB", "cpmCPUMonInterval"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotalMonIntervalValue"),
        ("CISCO-PROCESS-MIB", "cpmCPUInterruptMonIntervalValue"))
)
if mibBuilder.loadTexts:
    cpmCPUTotalGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUTotalGroupRev1.setDescription("A collection of objects providing CPU load monitoring information. This group is mandatory for all cisco devices. This group deprecates cpmCPUTotalGroupRev.")

cpmCPUThresholdGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 8)
)
cpmCPUThresholdGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPURisingThresholdValue"),
        ("CISCO-PROCESS-MIB", "cpmCPURisingThresholdPeriod"),
        ("CISCO-PROCESS-MIB", "cpmCPUFallingThresholdValue"),
        ("CISCO-PROCESS-MIB", "cpmCPUFallingThresholdPeriod"),
        ("CISCO-PROCESS-MIB", "cpmCPUThresholdEntryStatus"))
)
if mibBuilder.loadTexts:
    cpmCPUThresholdGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUThresholdGroup.setDescription("A collection of objects used for configuration of thresholding.")

cpmCPUHistoryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 9)
)
cpmCPUHistoryGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPUHistorySize"),
        ("CISCO-PROCESS-MIB", "cpmCPUHistoryThreshold"),
        ("CISCO-PROCESS-MIB", "cpmCPUHistoryTotalUtil"),
        ("CISCO-PROCESS-MIB", "cpmCPUHistoryInterruptUtil"),
        ("CISCO-PROCESS-MIB", "cpmCPUHistoryCreatedTime"),
        ("CISCO-PROCESS-MIB", "cpmCPUHistoryReportSize"),
        ("CISCO-PROCESS-MIB", "cpmCPUHistoryProcId"),
        ("CISCO-PROCESS-MIB", "cpmCPUHistoryProcName"),
        ("CISCO-PROCESS-MIB", "cpmCPUHistoryProcCreated"),
        ("CISCO-PROCESS-MIB", "cpmCPUHistoryProcUtil"))
)
if mibBuilder.loadTexts:
    cpmCPUHistoryGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUHistoryGroup.setDescription("A collection of objects providing information about CPU utilization history.")

cpmCPUPosixMemoryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 11)
)
cpmCPUPosixMemoryGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPUMemoryUsed"),
        ("CISCO-PROCESS-MIB", "cpmCPUMemoryFree"),
        ("CISCO-PROCESS-MIB", "cpmCPUMemoryKernelReserved"),
        ("CISCO-PROCESS-MIB", "cpmCPUMemoryLowest"))
)
if mibBuilder.loadTexts:
    cpmCPUPosixMemoryGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUPosixMemoryGroup.setDescription("A collection of common objects providing CPU wide System memory information running POSIX compliant OS.")

cpmPosixProcessGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 12)
)
cpmPosixProcessGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmProcessType"),
        ("CISCO-PROCESS-MIB", "cpmProcessRespawn"),
        ("CISCO-PROCESS-MIB", "cpmProcessRespawnCount"),
        ("CISCO-PROCESS-MIB", "cpmProcessRespawnAfterLastPatch"),
        ("CISCO-PROCESS-MIB", "cpmProcessMemoryCore"),
        ("CISCO-PROCESS-MIB", "cpmProcessLastRestartUser"),
        ("CISCO-PROCESS-MIB", "cpmProcessTextSegmentSize"),
        ("CISCO-PROCESS-MIB", "cpmProcessDataSegmentSize"),
        ("CISCO-PROCESS-MIB", "cpmProcessStackSize"),
        ("CISCO-PROCESS-MIB", "cpmProcessDynamicMemorySize"))
)
if mibBuilder.loadTexts:
    cpmPosixProcessGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmPosixProcessGroup.setDescription("A collection of common objects providing Process information on devices running POSIX compliant OS.")

cpmThreadGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 13)
)
cpmThreadGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmThreadName"),
        ("CISCO-PROCESS-MIB", "cpmThreadPriority"),
        ("CISCO-PROCESS-MIB", "cpmThreadState"),
        ("CISCO-PROCESS-MIB", "cpmThreadBlockingProcess"),
        ("CISCO-PROCESS-MIB", "cpmThreadCpuUtilization"),
        ("CISCO-PROCESS-MIB", "cpmThreadStackSize"))
)
if mibBuilder.loadTexts:
    cpmThreadGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmThreadGroup.setDescription("A collection of objects providing thread information information on devices running POSIX compliant OS.")

cpmVirtualProcessGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 14)
)
cpmVirtualProcessGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmVirtualProcessName"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessUtil5Sec"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessUtil1Min"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessUtil5Min"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessMemAllocated"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessMemFreed"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessInvokeCount"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessRuntime"))
)
if mibBuilder.loadTexts:
    cpmVirtualProcessGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmVirtualProcessGroup.setDescription("A collection of objects providing virtual process information on devices that can run virtual machines.")

cpmCPUTotalOverflowGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 15)
)
cpmCPUTotalOverflowGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPUMemoryUsedOvrflw"),
        ("CISCO-PROCESS-MIB", "cpmCPUMemoryFreeOvrflw"),
        ("CISCO-PROCESS-MIB", "cpmCPUMemoryKernelReservedOvrflw"),
        ("CISCO-PROCESS-MIB", "cpmCPUMemoryLowestOvrflw"))
)
if mibBuilder.loadTexts:
    cpmCPUTotalOverflowGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUTotalOverflowGroup.setDescription("A collection of Overflow (Ovrflw) objects providing CPU load monitoring information.")

cpmCPUTotalHCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 16)
)
cpmCPUTotalHCGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPUMemoryHCUsed"),
        ("CISCO-PROCESS-MIB", "cpmCPUMemoryHCFree"),
        ("CISCO-PROCESS-MIB", "cpmCPUMemoryHCKernelReserved"),
        ("CISCO-PROCESS-MIB", "cpmCPUMemoryHCLowest"))
)
if mibBuilder.loadTexts:
    cpmCPUTotalHCGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUTotalHCGroup.setDescription("A collection of High Capacity (HC) objects providing CPU load monitoring information.")

cpmProcessExtRevOverflowGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 17)
)
cpmProcessExtRevOverflowGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmProcExtMemAllocatedRevOvrflw"),
        ("CISCO-PROCESS-MIB", "cpmProcExtMemFreedRevOvrflw"),
        ("CISCO-PROCESS-MIB", "cpmProcessTextSegmentSizeOvrflw"),
        ("CISCO-PROCESS-MIB", "cpmProcessDataSegmentSizeOvrflw"),
        ("CISCO-PROCESS-MIB", "cpmProcessStackSizeOvrflw"),
        ("CISCO-PROCESS-MIB", "cpmProcessDynamicMemorySizeOvrflw"))
)
if mibBuilder.loadTexts:
    cpmProcessExtRevOverflowGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessExtRevOverflowGroup.setDescription("A collection of Overflow objects providing additional and more detailed process monitoring information.")

cpmProcessExtRevHCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 18)
)
cpmProcessExtRevHCGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmProcExtHCMemAllocatedRev"),
        ("CISCO-PROCESS-MIB", "cpmProcExtHCMemFreedRev"),
        ("CISCO-PROCESS-MIB", "cpmProcessHCTextSegmentSize"),
        ("CISCO-PROCESS-MIB", "cpmProcessHCDataSegmentSize"),
        ("CISCO-PROCESS-MIB", "cpmProcessHCStackSize"),
        ("CISCO-PROCESS-MIB", "cpmProcessHCDynamicMemorySize"))
)
if mibBuilder.loadTexts:
    cpmProcessExtRevHCGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmProcessExtRevHCGroup.setDescription("A collection of High Capacity objects providing additional and more detailed process monitoring information.")

cpmThreadOverflowGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 19)
)
cpmThreadOverflowGroup.setObjects(
    ("CISCO-PROCESS-MIB", "cpmThreadStackSizeOvrflw")
)
if mibBuilder.loadTexts:
    cpmThreadOverflowGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmThreadOverflowGroup.setDescription("A collection of Overflow objects providing thread information on devices running POSIX compliant OS.")

cpmThreadHCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 20)
)
cpmThreadHCGroup.setObjects(
    ("CISCO-PROCESS-MIB", "cpmThreadHCStackSize")
)
if mibBuilder.loadTexts:
    cpmThreadHCGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmThreadHCGroup.setDescription("A collection of High Capacity objects providing thread information on devices running POSIX compliant OS.")

cpmVirtualProcessOverflowGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 21)
)
cpmVirtualProcessOverflowGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmVirtualProcessMemAllocatedOvrflw"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessMemFreedOvrflw"))
)
if mibBuilder.loadTexts:
    cpmVirtualProcessOverflowGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmVirtualProcessOverflowGroup.setDescription("A collection of Overflow objects providing virtual process information on devices that can run virtual machines.")

cpmVirtualProcessHCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 22)
)
cpmVirtualProcessHCGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmVirtualProcessHCMemAllocated"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessHCMemFreed"))
)
if mibBuilder.loadTexts:
    cpmVirtualProcessHCGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmVirtualProcessHCGroup.setDescription("A collection of High Capacity objects providing virtual process information on devices that can run virtual machines.")

cpmCPULoadAvgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 23)
)
cpmCPULoadAvgGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPULoadAvg1min"),
        ("CISCO-PROCESS-MIB", "cpmCPULoadAvg5min"),
        ("CISCO-PROCESS-MIB", "cpmCPULoadAvg15min"))
)
if mibBuilder.loadTexts:
    cpmCPULoadAvgGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPULoadAvgGroup.setDescription("A collection of objects providing CPU load average information")

cpmCPUTotalMemoryCommitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 24)
)
cpmCPUTotalMemoryCommitGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPUMemoryCommitted"),
        ("CISCO-PROCESS-MIB", "cpmCPUMemoryCommittedOvrflw"),
        ("CISCO-PROCESS-MIB", "cpmCPUMemoryHCCommitted"))
)
if mibBuilder.loadTexts:
    cpmCPUTotalMemoryCommitGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmCPUTotalMemoryCommitGroup.setDescription("A collection of objects providing CPU system Committed memory information.")

cpmCoreGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 25)
)
cpmCoreGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCorePhysicalIndex"),
        ("CISCO-PROCESS-MIB", "cpmCore5sec"),
        ("CISCO-PROCESS-MIB", "cpmCore1min"),
        ("CISCO-PROCESS-MIB", "cpmCore5min"),
        ("CISCO-PROCESS-MIB", "cpmCoreLoadAvg1min"),
        ("CISCO-PROCESS-MIB", "cpmCoreLoadAvg5min"),
        ("CISCO-PROCESS-MIB", "cpmCoreLoadAvg15min"))
)
if mibBuilder.loadTexts:
    cpmCoreGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmCoreGroup.setDescription("A collection of objects providing per-Core CPU utilization.")


# Notification objects

cpmCPURisingThreshold = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 2, 0, 1)
)
cpmCPURisingThreshold.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPURisingThresholdValue"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotalMonIntervalValue"),
        ("CISCO-PROCESS-MIB", "cpmCPUInterruptMonIntervalValue"),
        ("CISCO-PROCESS-MIB", "cpmProcExtUtil5SecRev"),
        ("CISCO-PROCESS-MIB", "cpmProcessTimeCreated"))
)
if mibBuilder.loadTexts:
    cpmCPURisingThreshold.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpmCPURisingThreshold.setDescription("A cpmCPURisingThreshold notification is sent when configured rising CPU utilization threshold (cpmCPURisingThresholdValue) is reached and CPU utilization remained above the threshold for configured interval(cpmCPURisingThresholdPeriod) and such a notification is requested. The cpmProcExtUtil5SecRev and cpmProcessTimeCreated objects can be repeated multiple times in a notification indicating the top users of CPU.")

cpmCPUFallingThreshold = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 2, 0, 2)
)
cpmCPUFallingThreshold.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPUFallingThresholdValue"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotalMonIntervalValue"),
        ("CISCO-PROCESS-MIB", "cpmCPUInterruptMonIntervalValue"))
)
if mibBuilder.loadTexts:
    cpmCPUFallingThreshold.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpmCPUFallingThreshold.setDescription("A cpmCPUFallingThresholdTrap is sent when the configured falling threshold (cpmCPURisingThresholdValue) is reached and CPU utilization remained under threshold for configured interval (cpmCPUFallingThresholdPeriod) and such a notification is requested.")

cpmProcessStateTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 2, 0, 3)
)
cpmProcessStateTrap.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmProcessPID"),
        ("CISCO-PROCESS-MIB", "cpmProcessName"),
        ("CISCO-PROCESS-MIB", "cpmProcessState"))
)
if mibBuilder.loadTexts:
    cpmProcessStateTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpmProcessStateTrap.setDescription("A cpmProcessStateTrap is sent when a critical process of interest has seen a state change for whatever reason and such a notification is requested. This trap is not applicable to all processes running on the system, but for the critical ones pre-determined by the system software. A PID=0 in this trap implies that a PID wasn't available when this notification was generated.")


# Notifications groups

cpmCPUThresholdNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 2, 10)
)
cpmCPUThresholdNotificationGroup.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPURisingThreshold"),
        ("CISCO-PROCESS-MIB", "cpmCPUFallingThreshold"))
)
if mibBuilder.loadTexts:
    cpmCPUThresholdNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpmCPUThresholdNotificationGroup.setDescription("A group of notifications.")


# Agent capabilities


# Module compliance

cProcessMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 1, 1)
)
cProcessMIBCompliance.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPUTotalGroup"),
        ("CISCO-PROCESS-MIB", "cpmProcessGroup"),
        ("CISCO-PROCESS-MIB", "cpmProcessExtGroup"))
)
if mibBuilder.loadTexts:
    cProcessMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cProcessMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Process MIB. This is deprecated and new compliance cProcessMIBComplianceRev is added.")

cProcessMIBComplianceRev = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 1, 2)
)
cProcessMIBComplianceRev.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPUTotalGroupRev"),
        ("CISCO-PROCESS-MIB", "cpmProcessGroupRev"),
        ("CISCO-PROCESS-MIB", "cpmProcessExtGroupRev"))
)
if mibBuilder.loadTexts:
    cProcessMIBComplianceRev.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cProcessMIBComplianceRev.setDescription("The compliance statement for entities which implement the Cisco Process MIB. This compliance module deprecates cProcessMIBCompliance.")

cProcessMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 1, 3)
)
cProcessMIBComplianceRev1.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPUThresholdGroup"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotalGroupRev1"),
        ("CISCO-PROCESS-MIB", "cpmCPUHistoryGroup"),
        ("CISCO-PROCESS-MIB", "cpmCPUThresholdNotificationGroup"))
)
if mibBuilder.loadTexts:
    cProcessMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cProcessMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco Process MIB. This compliance module deprecates cProcessMIBComplianceRev.")

cProcessMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 1, 4)
)
cProcessMIBComplianceRev2.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPUTotalGroupRev1"),
        ("CISCO-PROCESS-MIB", "cpmCPUHistoryGroup"),
        ("CISCO-PROCESS-MIB", "cpmCPUThresholdNotificationGroup"),
        ("CISCO-PROCESS-MIB", "cpmProcessExtGroupRev"),
        ("CISCO-PROCESS-MIB", "cpmCPUThresholdGroup"),
        ("CISCO-PROCESS-MIB", "cpmProcessGroupRev"),
        ("CISCO-PROCESS-MIB", "cpmCPUPosixMemoryGroup"),
        ("CISCO-PROCESS-MIB", "cpmPosixProcessGroup"),
        ("CISCO-PROCESS-MIB", "cpmThreadGroup"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessGroup"))
)
if mibBuilder.loadTexts:
    cProcessMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cProcessMIBComplianceRev2.setDescription("The compliance statement for entities which implement the Cisco Process MIB. This compliance module deprecates cProcessMIBComplianceRev1.")

cProcessMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 1, 5)
)
cProcessMIBComplianceRev3.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPUTotalGroupRev1"),
        ("CISCO-PROCESS-MIB", "cpmCPUHistoryGroup"),
        ("CISCO-PROCESS-MIB", "cpmCPUThresholdNotificationGroup"),
        ("CISCO-PROCESS-MIB", "cpmProcessExtGroupRev"),
        ("CISCO-PROCESS-MIB", "cpmCPUThresholdGroup"),
        ("CISCO-PROCESS-MIB", "cpmProcessGroupRev"),
        ("CISCO-PROCESS-MIB", "cpmCPUPosixMemoryGroup"),
        ("CISCO-PROCESS-MIB", "cpmPosixProcessGroup"),
        ("CISCO-PROCESS-MIB", "cpmThreadGroup"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessGroup"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotalOverflowGroup"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotalHCGroup"),
        ("CISCO-PROCESS-MIB", "cpmProcessExtRevOverflowGroup"),
        ("CISCO-PROCESS-MIB", "cpmProcessExtRevHCGroup"),
        ("CISCO-PROCESS-MIB", "cpmThreadOverflowGroup"),
        ("CISCO-PROCESS-MIB", "cpmThreadHCGroup"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessOverflowGroup"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessHCGroup"))
)
if mibBuilder.loadTexts:
    cProcessMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cProcessMIBComplianceRev3.setDescription("The compliance statement for entities which implement the Cisco Process MIB. This compliance module deprecates cProcessMIBComplianceRev2.")

cProcessMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 1, 6)
)
cProcessMIBComplianceRev4.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPUTotalGroupRev1"),
        ("CISCO-PROCESS-MIB", "cpmCPUHistoryGroup"),
        ("CISCO-PROCESS-MIB", "cpmCPUThresholdNotificationGroup"),
        ("CISCO-PROCESS-MIB", "cpmProcessExtGroupRev"),
        ("CISCO-PROCESS-MIB", "cpmCPUThresholdGroup"),
        ("CISCO-PROCESS-MIB", "cpmProcessGroupRev"),
        ("CISCO-PROCESS-MIB", "cpmCPUPosixMemoryGroup"),
        ("CISCO-PROCESS-MIB", "cpmPosixProcessGroup"),
        ("CISCO-PROCESS-MIB", "cpmThreadGroup"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessGroup"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotalOverflowGroup"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotalHCGroup"),
        ("CISCO-PROCESS-MIB", "cpmProcessExtRevOverflowGroup"),
        ("CISCO-PROCESS-MIB", "cpmProcessExtRevHCGroup"),
        ("CISCO-PROCESS-MIB", "cpmThreadOverflowGroup"),
        ("CISCO-PROCESS-MIB", "cpmThreadHCGroup"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessOverflowGroup"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessHCGroup"),
        ("CISCO-PROCESS-MIB", "cpmCPULoadAvgGroup"))
)
if mibBuilder.loadTexts:
    cProcessMIBComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cProcessMIBComplianceRev4.setDescription("The compliance statement for entities which implement the Cisco Process MIB. This compliance module deprecates cProcessMIBComplianceRev3.")

cProcessMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 109, 3, 1, 7)
)
cProcessMIBComplianceRev5.setObjects(
      *(("CISCO-PROCESS-MIB", "cpmCPUTotalGroupRev1"),
        ("CISCO-PROCESS-MIB", "cpmCoreGroup"),
        ("CISCO-PROCESS-MIB", "cpmCPUHistoryGroup"),
        ("CISCO-PROCESS-MIB", "cpmCPUThresholdNotificationGroup"),
        ("CISCO-PROCESS-MIB", "cpmProcessExtGroupRev"),
        ("CISCO-PROCESS-MIB", "cpmCPUThresholdGroup"),
        ("CISCO-PROCESS-MIB", "cpmProcessGroupRev"),
        ("CISCO-PROCESS-MIB", "cpmCPUPosixMemoryGroup"),
        ("CISCO-PROCESS-MIB", "cpmPosixProcessGroup"),
        ("CISCO-PROCESS-MIB", "cpmThreadGroup"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessGroup"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotalOverflowGroup"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotalHCGroup"),
        ("CISCO-PROCESS-MIB", "cpmProcessExtRevOverflowGroup"),
        ("CISCO-PROCESS-MIB", "cpmProcessExtRevHCGroup"),
        ("CISCO-PROCESS-MIB", "cpmThreadOverflowGroup"),
        ("CISCO-PROCESS-MIB", "cpmThreadHCGroup"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessOverflowGroup"),
        ("CISCO-PROCESS-MIB", "cpmVirtualProcessHCGroup"),
        ("CISCO-PROCESS-MIB", "cpmCPULoadAvgGroup"),
        ("CISCO-PROCESS-MIB", "cpmCPUTotalMemoryCommitGroup"))
)
if mibBuilder.loadTexts:
    cProcessMIBComplianceRev5.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cProcessMIBComplianceRev5.setDescription("The compliance statement for entities which implement the Cisco Process MIB. This compliance module deprecates cProcessMIBComplianceRev4")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PROCESS-MIB",
    **{"CPULoadAverage": CPULoadAverage,
       "ciscoProcessMIB": ciscoProcessMIB,
       "ciscoProcessMIBObjects": ciscoProcessMIBObjects,
       "cpmCPU": cpmCPU,
       "cpmCPUTotalTable": cpmCPUTotalTable,
       "cpmCPUTotalEntry": cpmCPUTotalEntry,
       "cpmCPUTotalIndex": cpmCPUTotalIndex,
       "cpmCPUTotalPhysicalIndex": cpmCPUTotalPhysicalIndex,
       "cpmCPUTotal5sec": cpmCPUTotal5sec,
       "cpmCPUTotal1min": cpmCPUTotal1min,
       "cpmCPUTotal5min": cpmCPUTotal5min,
       "cpmCPUTotal5secRev": cpmCPUTotal5secRev,
       "cpmCPUTotal1minRev": cpmCPUTotal1minRev,
       "cpmCPUTotal5minRev": cpmCPUTotal5minRev,
       "cpmCPUMonInterval": cpmCPUMonInterval,
       "cpmCPUTotalMonIntervalValue": cpmCPUTotalMonIntervalValue,
       "cpmCPUInterruptMonIntervalValue": cpmCPUInterruptMonIntervalValue,
       "cpmCPUMemoryUsed": cpmCPUMemoryUsed,
       "cpmCPUMemoryFree": cpmCPUMemoryFree,
       "cpmCPUMemoryKernelReserved": cpmCPUMemoryKernelReserved,
       "cpmCPUMemoryLowest": cpmCPUMemoryLowest,
       "cpmCPUMemoryUsedOvrflw": cpmCPUMemoryUsedOvrflw,
       "cpmCPUMemoryHCUsed": cpmCPUMemoryHCUsed,
       "cpmCPUMemoryFreeOvrflw": cpmCPUMemoryFreeOvrflw,
       "cpmCPUMemoryHCFree": cpmCPUMemoryHCFree,
       "cpmCPUMemoryKernelReservedOvrflw": cpmCPUMemoryKernelReservedOvrflw,
       "cpmCPUMemoryHCKernelReserved": cpmCPUMemoryHCKernelReserved,
       "cpmCPUMemoryLowestOvrflw": cpmCPUMemoryLowestOvrflw,
       "cpmCPUMemoryHCLowest": cpmCPUMemoryHCLowest,
       "cpmCPULoadAvg1min": cpmCPULoadAvg1min,
       "cpmCPULoadAvg5min": cpmCPULoadAvg5min,
       "cpmCPULoadAvg15min": cpmCPULoadAvg15min,
       "cpmCPUMemoryCommitted": cpmCPUMemoryCommitted,
       "cpmCPUMemoryCommittedOvrflw": cpmCPUMemoryCommittedOvrflw,
       "cpmCPUMemoryHCCommitted": cpmCPUMemoryHCCommitted,
       "cpmCPUTotal15min": cpmCPUTotal15min,
       "cpmCPUTotal15minRev": cpmCPUTotal15minRev,
       "cpmCoreTable": cpmCoreTable,
       "cpmCoreEntry": cpmCoreEntry,
       "cpmCoreIndex": cpmCoreIndex,
       "cpmCorePhysicalIndex": cpmCorePhysicalIndex,
       "cpmCore5sec": cpmCore5sec,
       "cpmCore1min": cpmCore1min,
       "cpmCore5min": cpmCore5min,
       "cpmCoreLoadAvg1min": cpmCoreLoadAvg1min,
       "cpmCoreLoadAvg5min": cpmCoreLoadAvg5min,
       "cpmCoreLoadAvg15min": cpmCoreLoadAvg15min,
       "cpmProcess": cpmProcess,
       "cpmProcessTable": cpmProcessTable,
       "cpmProcessEntry": cpmProcessEntry,
       "cpmProcessPID": cpmProcessPID,
       "cpmProcessName": cpmProcessName,
       "cpmProcessState": cpmProcessState,
       "cpmProcessuSecs": cpmProcessuSecs,
       "cpmProcessTimeCreated": cpmProcessTimeCreated,
       "cpmProcessAverageUSecs": cpmProcessAverageUSecs,
       "cpmProcessExtTable": cpmProcessExtTable,
       "cpmProcessExtEntry": cpmProcessExtEntry,
       "cpmProcExtMemAllocated": cpmProcExtMemAllocated,
       "cpmProcExtMemFreed": cpmProcExtMemFreed,
       "cpmProcExtInvoked": cpmProcExtInvoked,
       "cpmProcExtRuntime": cpmProcExtRuntime,
       "cpmProcExtUtil5Sec": cpmProcExtUtil5Sec,
       "cpmProcExtUtil1Min": cpmProcExtUtil1Min,
       "cpmProcExtUtil5Min": cpmProcExtUtil5Min,
       "cpmProcExtPriority": cpmProcExtPriority,
       "cpmProcessExtRevTable": cpmProcessExtRevTable,
       "cpmProcessExtRevEntry": cpmProcessExtRevEntry,
       "cpmProcExtMemAllocatedRev": cpmProcExtMemAllocatedRev,
       "cpmProcExtMemFreedRev": cpmProcExtMemFreedRev,
       "cpmProcExtInvokedRev": cpmProcExtInvokedRev,
       "cpmProcExtRuntimeRev": cpmProcExtRuntimeRev,
       "cpmProcExtUtil5SecRev": cpmProcExtUtil5SecRev,
       "cpmProcExtUtil1MinRev": cpmProcExtUtil1MinRev,
       "cpmProcExtUtil5MinRev": cpmProcExtUtil5MinRev,
       "cpmProcExtPriorityRev": cpmProcExtPriorityRev,
       "cpmProcessType": cpmProcessType,
       "cpmProcessRespawn": cpmProcessRespawn,
       "cpmProcessRespawnCount": cpmProcessRespawnCount,
       "cpmProcessRespawnAfterLastPatch": cpmProcessRespawnAfterLastPatch,
       "cpmProcessMemoryCore": cpmProcessMemoryCore,
       "cpmProcessLastRestartUser": cpmProcessLastRestartUser,
       "cpmProcessTextSegmentSize": cpmProcessTextSegmentSize,
       "cpmProcessDataSegmentSize": cpmProcessDataSegmentSize,
       "cpmProcessStackSize": cpmProcessStackSize,
       "cpmProcessDynamicMemorySize": cpmProcessDynamicMemorySize,
       "cpmProcExtMemAllocatedRevOvrflw": cpmProcExtMemAllocatedRevOvrflw,
       "cpmProcExtHCMemAllocatedRev": cpmProcExtHCMemAllocatedRev,
       "cpmProcExtMemFreedRevOvrflw": cpmProcExtMemFreedRevOvrflw,
       "cpmProcExtHCMemFreedRev": cpmProcExtHCMemFreedRev,
       "cpmProcessTextSegmentSizeOvrflw": cpmProcessTextSegmentSizeOvrflw,
       "cpmProcessHCTextSegmentSize": cpmProcessHCTextSegmentSize,
       "cpmProcessDataSegmentSizeOvrflw": cpmProcessDataSegmentSizeOvrflw,
       "cpmProcessHCDataSegmentSize": cpmProcessHCDataSegmentSize,
       "cpmProcessStackSizeOvrflw": cpmProcessStackSizeOvrflw,
       "cpmProcessHCStackSize": cpmProcessHCStackSize,
       "cpmProcessDynamicMemorySizeOvrflw": cpmProcessDynamicMemorySizeOvrflw,
       "cpmProcessHCDynamicMemorySize": cpmProcessHCDynamicMemorySize,
       "cpmCPUThresholdTable": cpmCPUThresholdTable,
       "cpmCPUThresholdEntry": cpmCPUThresholdEntry,
       "cpmCPUThresholdClass": cpmCPUThresholdClass,
       "cpmCPURisingThresholdValue": cpmCPURisingThresholdValue,
       "cpmCPURisingThresholdPeriod": cpmCPURisingThresholdPeriod,
       "cpmCPUFallingThresholdValue": cpmCPUFallingThresholdValue,
       "cpmCPUFallingThresholdPeriod": cpmCPUFallingThresholdPeriod,
       "cpmCPUThresholdEntryStatus": cpmCPUThresholdEntryStatus,
       "cpmCPUHistory": cpmCPUHistory,
       "cpmCPUHistoryThreshold": cpmCPUHistoryThreshold,
       "cpmCPUHistorySize": cpmCPUHistorySize,
       "cpmCPUHistoryTable": cpmCPUHistoryTable,
       "cpmCPUHistoryEntry": cpmCPUHistoryEntry,
       "cpmCPUHistoryReportId": cpmCPUHistoryReportId,
       "cpmCPUHistoryReportSize": cpmCPUHistoryReportSize,
       "cpmCPUHistoryTotalUtil": cpmCPUHistoryTotalUtil,
       "cpmCPUHistoryInterruptUtil": cpmCPUHistoryInterruptUtil,
       "cpmCPUHistoryCreatedTime": cpmCPUHistoryCreatedTime,
       "cpmCPUProcessHistoryTable": cpmCPUProcessHistoryTable,
       "cpmCPUProcessHistoryEntry": cpmCPUProcessHistoryEntry,
       "cpmCPUProcessHistoryIndex": cpmCPUProcessHistoryIndex,
       "cpmCPUHistoryProcId": cpmCPUHistoryProcId,
       "cpmCPUHistoryProcName": cpmCPUHistoryProcName,
       "cpmCPUHistoryProcCreated": cpmCPUHistoryProcCreated,
       "cpmCPUHistoryProcUtil": cpmCPUHistoryProcUtil,
       "cpmThread": cpmThread,
       "cpmThreadTable": cpmThreadTable,
       "cpmThreadEntry": cpmThreadEntry,
       "cpmThreadID": cpmThreadID,
       "cpmThreadName": cpmThreadName,
       "cpmThreadPriority": cpmThreadPriority,
       "cpmThreadState": cpmThreadState,
       "cpmThreadBlockingProcess": cpmThreadBlockingProcess,
       "cpmThreadCpuUtilization": cpmThreadCpuUtilization,
       "cpmThreadStackSize": cpmThreadStackSize,
       "cpmThreadStackSizeOvrflw": cpmThreadStackSizeOvrflw,
       "cpmThreadHCStackSize": cpmThreadHCStackSize,
       "cpmVirtualProcess": cpmVirtualProcess,
       "cpmVirtualProcessTable": cpmVirtualProcessTable,
       "cpmVirtualProcessEntry": cpmVirtualProcessEntry,
       "cpmVirtualProcessID": cpmVirtualProcessID,
       "cpmVirtualProcessName": cpmVirtualProcessName,
       "cpmVirtualProcessUtil5Sec": cpmVirtualProcessUtil5Sec,
       "cpmVirtualProcessUtil1Min": cpmVirtualProcessUtil1Min,
       "cpmVirtualProcessUtil5Min": cpmVirtualProcessUtil5Min,
       "cpmVirtualProcessMemAllocated": cpmVirtualProcessMemAllocated,
       "cpmVirtualProcessMemFreed": cpmVirtualProcessMemFreed,
       "cpmVirtualProcessInvokeCount": cpmVirtualProcessInvokeCount,
       "cpmVirtualProcessRuntime": cpmVirtualProcessRuntime,
       "cpmVirtualProcessMemAllocatedOvrflw": cpmVirtualProcessMemAllocatedOvrflw,
       "cpmVirtualProcessHCMemAllocated": cpmVirtualProcessHCMemAllocated,
       "cpmVirtualProcessMemFreedOvrflw": cpmVirtualProcessMemFreedOvrflw,
       "cpmVirtualProcessHCMemFreed": cpmVirtualProcessHCMemFreed,
       "ciscoProcessMIBNotifPrefix": ciscoProcessMIBNotifPrefix,
       "ciscoProcessMIBNotifs": ciscoProcessMIBNotifs,
       "cpmCPURisingThreshold": cpmCPURisingThreshold,
       "cpmCPUFallingThreshold": cpmCPUFallingThreshold,
       "cpmProcessStateTrap": cpmProcessStateTrap,
       "ciscoProcessMIBConformance": ciscoProcessMIBConformance,
       "cpmCompliances": cpmCompliances,
       "cProcessMIBCompliance": cProcessMIBCompliance,
       "cProcessMIBComplianceRev": cProcessMIBComplianceRev,
       "cProcessMIBComplianceRev1": cProcessMIBComplianceRev1,
       "cProcessMIBComplianceRev2": cProcessMIBComplianceRev2,
       "cProcessMIBComplianceRev3": cProcessMIBComplianceRev3,
       "cProcessMIBComplianceRev4": cProcessMIBComplianceRev4,
       "cProcessMIBComplianceRev5": cProcessMIBComplianceRev5,
       "cpmGroups": cpmGroups,
       "cpmCPUTotalGroup": cpmCPUTotalGroup,
       "cpmProcessGroup": cpmProcessGroup,
       "cpmProcessExtGroup": cpmProcessExtGroup,
       "cpmCPUTotalGroupRev": cpmCPUTotalGroupRev,
       "cpmProcessExtGroupRev": cpmProcessExtGroupRev,
       "cpmProcessGroupRev": cpmProcessGroupRev,
       "cpmCPUTotalGroupRev1": cpmCPUTotalGroupRev1,
       "cpmCPUThresholdGroup": cpmCPUThresholdGroup,
       "cpmCPUHistoryGroup": cpmCPUHistoryGroup,
       "cpmCPUThresholdNotificationGroup": cpmCPUThresholdNotificationGroup,
       "cpmCPUPosixMemoryGroup": cpmCPUPosixMemoryGroup,
       "cpmPosixProcessGroup": cpmPosixProcessGroup,
       "cpmThreadGroup": cpmThreadGroup,
       "cpmVirtualProcessGroup": cpmVirtualProcessGroup,
       "cpmCPUTotalOverflowGroup": cpmCPUTotalOverflowGroup,
       "cpmCPUTotalHCGroup": cpmCPUTotalHCGroup,
       "cpmProcessExtRevOverflowGroup": cpmProcessExtRevOverflowGroup,
       "cpmProcessExtRevHCGroup": cpmProcessExtRevHCGroup,
       "cpmThreadOverflowGroup": cpmThreadOverflowGroup,
       "cpmThreadHCGroup": cpmThreadHCGroup,
       "cpmVirtualProcessOverflowGroup": cpmVirtualProcessOverflowGroup,
       "cpmVirtualProcessHCGroup": cpmVirtualProcessHCGroup,
       "cpmCPULoadAvgGroup": cpmCPULoadAvgGroup,
       "cpmCPUTotalMemoryCommitGroup": cpmCPUTotalMemoryCommitGroup,
       "cpmCoreGroup": cpmCoreGroup}
)
