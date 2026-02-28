# SNMP MIB module (CISCO-CHANNEL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CHANNEL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:51 2026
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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

channel = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 20)
)
if mibBuilder.loadTexts:
    channel.setRevisions(
        ("1998-01-06 00:00",
         "1998-08-14 00:00",
         "1997-03-26 00:00",
         "1996-06-13 00:00",
         "1995-09-25 00:00",
         "1994-11-17 00:00")
    )
if mibBuilder.loadTexts:
    channel.setLastUpdated("9703260000Z")
if mibBuilder.loadTexts:
    channel.setOrganization("cisco IBM engineering Working Group")
if mibBuilder.loadTexts:
    channel.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: tac@cisco.com")
if mibBuilder.loadTexts:
    channel.setDescription("This is the MIB module for objects used to manage the Cisco Mainframe Channel Connection (CMCC) cards.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CipCard_ObjectIdentity = ObjectIdentity
cipCard = _CipCard_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1)
)
_CipCardTable_Object = MibTable
cipCardTable = _CipCardTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 1)
)
if mibBuilder.loadTexts:
    cipCardTable.setStatus("current")
if mibBuilder.loadTexts:
    cipCardTable.setDescription("This table contains a list of values for the CMCC card which can be accessed to determine the general state of the CMCC. This table extends CardTable in the cisco.mib")
_CipCardEntry_Object = MibTableRow
cipCardEntry = _CipCardEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 1, 1)
)
cipCardEntry.setIndexNames(
    (0, "CISCO-CHANNEL-MIB", "cipCardEntryIndex"),
)
if mibBuilder.loadTexts:
    cipCardEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipCardEntry.setDescription("A list of values for a CMCC Card. This extends cardTableEntry in the cisco.mib")


class _CipCardEntryIndex_Type(Integer32):
    """Custom type cipCardEntryIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CipCardEntryIndex_Type.__name__ = "Integer32"
_CipCardEntryIndex_Object = MibTableColumn
cipCardEntryIndex = _CipCardEntryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 1, 1, 1),
    _CipCardEntryIndex_Type()
)
cipCardEntryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipCardEntryIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipCardEntryIndex.setDescription("Index into cardTable (not physical chassis slot number, matches cisco chassis MIB cardindex).")


class _CipCardEntryName_Type(DisplayString):
    """Custom type cipCardEntryName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CipCardEntryName_Type.__name__ = "DisplayString"
_CipCardEntryName_Object = MibTableColumn
cipCardEntryName = _CipCardEntryName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 1, 1, 2),
    _CipCardEntryName_Type()
)
cipCardEntryName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipCardEntryName.setStatus("current")
if mibBuilder.loadTexts:
    cipCardEntryName.setDescription("The configured name for the CMCC.")
_CipCardEntryTotalMemory_Type = Integer32
_CipCardEntryTotalMemory_Object = MibTableColumn
cipCardEntryTotalMemory = _CipCardEntryTotalMemory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 1, 1, 3),
    _CipCardEntryTotalMemory_Type()
)
cipCardEntryTotalMemory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardEntryTotalMemory.setStatus("current")
if mibBuilder.loadTexts:
    cipCardEntryTotalMemory.setUnits("kilo bytes")
if mibBuilder.loadTexts:
    cipCardEntryTotalMemory.setDescription("Total memory on the card.")
_CipCardEntryFreeMemory_Type = Integer32
_CipCardEntryFreeMemory_Object = MibTableColumn
cipCardEntryFreeMemory = _CipCardEntryFreeMemory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 1, 1, 4),
    _CipCardEntryFreeMemory_Type()
)
cipCardEntryFreeMemory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardEntryFreeMemory.setStatus("current")
if mibBuilder.loadTexts:
    cipCardEntryFreeMemory.setUnits("kilo bytes")
if mibBuilder.loadTexts:
    cipCardEntryFreeMemory.setDescription("Total free memory on the card, that is the amount of memory not in use.")


class _CipCardEntryCpuUtilization_Type(Integer32):
    """Custom type cipCardEntryCpuUtilization based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CipCardEntryCpuUtilization_Type.__name__ = "Integer32"
_CipCardEntryCpuUtilization_Object = MibTableColumn
cipCardEntryCpuUtilization = _CipCardEntryCpuUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 1, 1, 5),
    _CipCardEntryCpuUtilization_Type()
)
cipCardEntryCpuUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardEntryCpuUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cipCardEntryCpuUtilization.setDescription("The average, over the last minute, of the percentage of time that this processor was running. This includes time spent on non-productive polling and time used by routine maintenance tasks. This value is not a measure of the processor's ability to handle more work, which is represented by the cipCardEntryCpuLoad information. The ability to handle more work could also be affected by DMA and channel load, represented by the cipCardEntryDmaLoad and cipCardDtrBrd- ChannelAdapterLoad statistics.")
_CipCardEntryTimeSinceLastReset_Type = Counter32
_CipCardEntryTimeSinceLastReset_Object = MibTableColumn
cipCardEntryTimeSinceLastReset = _CipCardEntryTimeSinceLastReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 1, 1, 6),
    _CipCardEntryTimeSinceLastReset_Type()
)
cipCardEntryTimeSinceLastReset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardEntryTimeSinceLastReset.setStatus("current")
if mibBuilder.loadTexts:
    cipCardEntryTimeSinceLastReset.setUnits("seconds")
if mibBuilder.loadTexts:
    cipCardEntryTimeSinceLastReset.setDescription("The amount of time the CMCC card has been running.")
_CipCardEntryMajorSwRevisionNr_Type = Integer32
_CipCardEntryMajorSwRevisionNr_Object = MibTableColumn
cipCardEntryMajorSwRevisionNr = _CipCardEntryMajorSwRevisionNr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 1, 1, 7),
    _CipCardEntryMajorSwRevisionNr_Type()
)
cipCardEntryMajorSwRevisionNr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardEntryMajorSwRevisionNr.setStatus("current")
if mibBuilder.loadTexts:
    cipCardEntryMajorSwRevisionNr.setDescription("The major software revision number for the software loaded on the CMCC card.")
_CipCardEntryMinorSwRevisionNr_Type = Integer32
_CipCardEntryMinorSwRevisionNr_Object = MibTableColumn
cipCardEntryMinorSwRevisionNr = _CipCardEntryMinorSwRevisionNr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 1, 1, 8),
    _CipCardEntryMinorSwRevisionNr_Type()
)
cipCardEntryMinorSwRevisionNr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardEntryMinorSwRevisionNr.setStatus("current")
if mibBuilder.loadTexts:
    cipCardEntryMinorSwRevisionNr.setDescription("The minor software revision number for the software loaded on the CMCC card.")
_CipCardEntryMajorHwRevisionNr_Type = Integer32
_CipCardEntryMajorHwRevisionNr_Object = MibTableColumn
cipCardEntryMajorHwRevisionNr = _CipCardEntryMajorHwRevisionNr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 1, 1, 9),
    _CipCardEntryMajorHwRevisionNr_Type()
)
cipCardEntryMajorHwRevisionNr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardEntryMajorHwRevisionNr.setStatus("current")
if mibBuilder.loadTexts:
    cipCardEntryMajorHwRevisionNr.setDescription("The major hardware revision number for the software loaded on the CMCC card.")
_CipCardEntryMinorHwRevisionNr_Type = Integer32
_CipCardEntryMinorHwRevisionNr_Object = MibTableColumn
cipCardEntryMinorHwRevisionNr = _CipCardEntryMinorHwRevisionNr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 1, 1, 10),
    _CipCardEntryMinorHwRevisionNr_Type()
)
cipCardEntryMinorHwRevisionNr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardEntryMinorHwRevisionNr.setStatus("current")
if mibBuilder.loadTexts:
    cipCardEntryMinorHwRevisionNr.setDescription("The minor hardware revision number for the software loaded on the CMCC card.")


class _CipCardEntryCpuLoad1m_Type(Integer32):
    """Custom type cipCardEntryCpuLoad1m based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CipCardEntryCpuLoad1m_Type.__name__ = "Integer32"
_CipCardEntryCpuLoad1m_Object = MibTableColumn
cipCardEntryCpuLoad1m = _CipCardEntryCpuLoad1m_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 1, 1, 11),
    _CipCardEntryCpuLoad1m_Type()
)
cipCardEntryCpuLoad1m.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardEntryCpuLoad1m.setStatus("current")
if mibBuilder.loadTexts:
    cipCardEntryCpuLoad1m.setUnits("percent")
if mibBuilder.loadTexts:
    cipCardEntryCpuLoad1m.setDescription("The average, over the last minute, of the percentage of time that this processor was utilized to transfer data. It does not include idle time or time used by routine maintenance tasks.")


class _CipCardEntryCpuLoad5m_Type(Integer32):
    """Custom type cipCardEntryCpuLoad5m based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CipCardEntryCpuLoad5m_Type.__name__ = "Integer32"
_CipCardEntryCpuLoad5m_Object = MibTableColumn
cipCardEntryCpuLoad5m = _CipCardEntryCpuLoad5m_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 1, 1, 12),
    _CipCardEntryCpuLoad5m_Type()
)
cipCardEntryCpuLoad5m.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardEntryCpuLoad5m.setStatus("current")
if mibBuilder.loadTexts:
    cipCardEntryCpuLoad5m.setUnits("percent")
if mibBuilder.loadTexts:
    cipCardEntryCpuLoad5m.setDescription("The average, over the last 5 minutes, of the percentage of time that this processor was utilized to transfer data. It does not include idle time or time used by routine maintenance tasks.")


class _CipCardEntryCpuLoad60m_Type(Integer32):
    """Custom type cipCardEntryCpuLoad60m based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CipCardEntryCpuLoad60m_Type.__name__ = "Integer32"
_CipCardEntryCpuLoad60m_Object = MibTableColumn
cipCardEntryCpuLoad60m = _CipCardEntryCpuLoad60m_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 1, 1, 13),
    _CipCardEntryCpuLoad60m_Type()
)
cipCardEntryCpuLoad60m.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardEntryCpuLoad60m.setStatus("current")
if mibBuilder.loadTexts:
    cipCardEntryCpuLoad60m.setUnits("percent")
if mibBuilder.loadTexts:
    cipCardEntryCpuLoad60m.setDescription("The average, over the last 60 minutes, of the percentage of time that this processor was utilized to transfer data. It does not include idle time or time used by routine maintenance tasks.")


class _CipCardEntryDmaLoad1m_Type(Integer32):
    """Custom type cipCardEntryDmaLoad1m based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CipCardEntryDmaLoad1m_Type.__name__ = "Integer32"
_CipCardEntryDmaLoad1m_Object = MibTableColumn
cipCardEntryDmaLoad1m = _CipCardEntryDmaLoad1m_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 1, 1, 14),
    _CipCardEntryDmaLoad1m_Type()
)
cipCardEntryDmaLoad1m.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardEntryDmaLoad1m.setStatus("current")
if mibBuilder.loadTexts:
    cipCardEntryDmaLoad1m.setUnits("percent")
if mibBuilder.loadTexts:
    cipCardEntryDmaLoad1m.setDescription("The average, over the last minute, of the percentage of time the DMA controller was being used to transfer data between the CMCC card and the route processor.")


class _CipCardEntryDmaLoad5m_Type(Integer32):
    """Custom type cipCardEntryDmaLoad5m based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CipCardEntryDmaLoad5m_Type.__name__ = "Integer32"
_CipCardEntryDmaLoad5m_Object = MibTableColumn
cipCardEntryDmaLoad5m = _CipCardEntryDmaLoad5m_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 1, 1, 15),
    _CipCardEntryDmaLoad5m_Type()
)
cipCardEntryDmaLoad5m.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardEntryDmaLoad5m.setStatus("current")
if mibBuilder.loadTexts:
    cipCardEntryDmaLoad5m.setUnits("percent")
if mibBuilder.loadTexts:
    cipCardEntryDmaLoad5m.setDescription("The average, over the last 5 minutes, of the percentage of time the DMA controller was being used to transfer data between the CMCC card and the route processor.")


class _CipCardEntryDmaLoad60m_Type(Integer32):
    """Custom type cipCardEntryDmaLoad60m based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CipCardEntryDmaLoad60m_Type.__name__ = "Integer32"
_CipCardEntryDmaLoad60m_Object = MibTableColumn
cipCardEntryDmaLoad60m = _CipCardEntryDmaLoad60m_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 1, 1, 16),
    _CipCardEntryDmaLoad60m_Type()
)
cipCardEntryDmaLoad60m.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardEntryDmaLoad60m.setStatus("current")
if mibBuilder.loadTexts:
    cipCardEntryDmaLoad60m.setUnits("percent")
if mibBuilder.loadTexts:
    cipCardEntryDmaLoad60m.setDescription("The average, over the last 60 minutes, of the percentage of time the DMA controller was being used to transfer data between the CMCC card and the route processor.")
_CipCardDaughterBoardTable_Object = MibTable
cipCardDaughterBoardTable = _CipCardDaughterBoardTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2)
)
if mibBuilder.loadTexts:
    cipCardDaughterBoardTable.setStatus("current")
if mibBuilder.loadTexts:
    cipCardDaughterBoardTable.setDescription("This table contains a list of objects pertaining to the daughter board on the CMCC card.")
_CipCardDaughterBoardEntry_Object = MibTableRow
cipCardDaughterBoardEntry = _CipCardDaughterBoardEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2, 1)
)
cipCardDaughterBoardEntry.setIndexNames(
    (0, "CISCO-CHANNEL-MIB", "cipCardEntryIndex"),
    (0, "CISCO-CHANNEL-MIB", "cipCardDtrBrdIndex"),
)
if mibBuilder.loadTexts:
    cipCardDaughterBoardEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipCardDaughterBoardEntry.setDescription("A list of daughter board values.")


class _CipCardDtrBrdIndex_Type(Integer32):
    """Custom type cipCardDtrBrdIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CipCardDtrBrdIndex_Type.__name__ = "Integer32"
_CipCardDtrBrdIndex_Object = MibTableColumn
cipCardDtrBrdIndex = _CipCardDtrBrdIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2, 1, 1),
    _CipCardDtrBrdIndex_Type()
)
cipCardDtrBrdIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipCardDtrBrdIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipCardDtrBrdIndex.setDescription("This indicates which daughter board is is being referenced for a particular CMCC card.")


class _CipCardDtrBrdType_Type(Integer32):
    """Custom type cipCardDtrBrdType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("escon", 1),
          ("busAndTag", 2))
    )


_CipCardDtrBrdType_Type.__name__ = "Integer32"
_CipCardDtrBrdType_Object = MibTableColumn
cipCardDtrBrdType = _CipCardDtrBrdType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2, 1, 2),
    _CipCardDtrBrdType_Type()
)
cipCardDtrBrdType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardDtrBrdType.setStatus("current")
if mibBuilder.loadTexts:
    cipCardDtrBrdType.setDescription("This indicates the channel path interface type.")
_CipCardDtrBrdStatus_Type = TruthValue
_CipCardDtrBrdStatus_Object = MibTableColumn
cipCardDtrBrdStatus = _CipCardDtrBrdStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2, 1, 3),
    _CipCardDtrBrdStatus_Type()
)
cipCardDtrBrdStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardDtrBrdStatus.setStatus("current")
if mibBuilder.loadTexts:
    cipCardDtrBrdStatus.setDescription("cipCardDtrBrdStatus is true when the microcode for the daughter board has been successfully loaded and is executing, false otherwise.")
_CipCardDtrBrdSignal_Type = TruthValue
_CipCardDtrBrdSignal_Object = MibTableColumn
cipCardDtrBrdSignal = _CipCardDtrBrdSignal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2, 1, 4),
    _CipCardDtrBrdSignal_Type()
)
cipCardDtrBrdSignal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardDtrBrdSignal.setStatus("current")
if mibBuilder.loadTexts:
    cipCardDtrBrdSignal.setDescription("For ESCON, cipCardDtrBrdSignal is true when light has been seen on the fiber and synchronization has been established, false otherwise. For the Parallel Channel Adapter (PCA) which provides the Bus and Tag connection, cipCardDtrBrdSignal is true when Operational out has been sensed, false otherwise.")
_CipCardDtrBrdOnline_Type = TruthValue
_CipCardDtrBrdOnline_Object = MibTableColumn
cipCardDtrBrdOnline = _CipCardDtrBrdOnline_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2, 1, 5),
    _CipCardDtrBrdOnline_Type()
)
cipCardDtrBrdOnline.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardDtrBrdOnline.setStatus("current")
if mibBuilder.loadTexts:
    cipCardDtrBrdOnline.setDescription("For ESCON, cipCardDtrBrdOnline is true when a path has been established with at least one channel, false otherwise. For PCA, cipCardDtrBrdOnline is true when the PCA is online to the channel. It will respond to at least one device address")
_ImplicitIncidents_Type = Counter32
_ImplicitIncidents_Object = MibTableColumn
implicitIncidents = _ImplicitIncidents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2, 1, 6),
    _ImplicitIncidents_Type()
)
implicitIncidents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    implicitIncidents.setStatus("current")
if mibBuilder.loadTexts:
    implicitIncidents.setDescription("This counts the number of times the ESCON Processor recovers from an internal error.")
_CodeViolationErrors_Type = Counter32
_CodeViolationErrors_Object = MibTableColumn
codeViolationErrors = _CodeViolationErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2, 1, 7),
    _CodeViolationErrors_Type()
)
codeViolationErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    codeViolationErrors.setStatus("current")
if mibBuilder.loadTexts:
    codeViolationErrors.setDescription("The number of recognized code-violation errors. A trap is issued when this number exceeds the bit error rate threshold for ESCON. The bit error rate threshold is set at 15 error burst within a 5 minute period. An error burst is the time period of 1.5 seconds plus or minus 0.05 seconds during which one or more code violations errors occur.")
_LinkFailureSignalOrSyncLoss_Type = Counter32
_LinkFailureSignalOrSyncLoss_Object = MibTableColumn
linkFailureSignalOrSyncLoss = _LinkFailureSignalOrSyncLoss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2, 1, 8),
    _LinkFailureSignalOrSyncLoss_Type()
)
linkFailureSignalOrSyncLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkFailureSignalOrSyncLoss.setStatus("current")
if mibBuilder.loadTexts:
    linkFailureSignalOrSyncLoss.setDescription("The number of link failures recognized as a result of a loss of signal or loss of synchronization that persisted longer than the link interval duration, the link interval duration is one second with a tolerance of +1.5 seconds and -0 seconds.")
_LinkFailureNOSs_Type = Counter32
_LinkFailureNOSs_Object = MibTableColumn
linkFailureNOSs = _LinkFailureNOSs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2, 1, 9),
    _LinkFailureNOSs_Type()
)
linkFailureNOSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkFailureNOSs.setStatus("current")
if mibBuilder.loadTexts:
    linkFailureNOSs.setDescription("The number of link failures recognized as a result of the not-operational sequence (NOS).")
_LinkFailureSequenceTimeouts_Type = Counter32
_LinkFailureSequenceTimeouts_Object = MibTableColumn
linkFailureSequenceTimeouts = _LinkFailureSequenceTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2, 1, 10),
    _LinkFailureSequenceTimeouts_Type()
)
linkFailureSequenceTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkFailureSequenceTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    linkFailureSequenceTimeouts.setDescription("The number of link failures recognized as a result of a connection recovery timeout or response timeout occurring while in transmit OLS state.")
_LinkFailureInvalidSequences_Type = Counter32
_LinkFailureInvalidSequences_Object = MibTableColumn
linkFailureInvalidSequences = _LinkFailureInvalidSequences_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2, 1, 11),
    _LinkFailureInvalidSequences_Type()
)
linkFailureInvalidSequences.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkFailureInvalidSequences.setStatus("current")
if mibBuilder.loadTexts:
    linkFailureInvalidSequences.setDescription("The number of link failures recognized as a result of an invalid sequence for Link-Level-Facility State. Either a UD or UDR sequence was recognized while in wait-for-offline-sequence state.")


class _LinkIncidentTrapCause_Type(Integer32):
    """Custom type linkIncidentTrapCause based on Integer32"""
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
        *(("liOther", 1),
          ("liStatus", 2),
          ("liImplicitIncidents", 3),
          ("liBERthreshold", 4),
          ("liSignalOrSyncLoss", 5),
          ("liNotOperationalSequence", 6),
          ("liSequenceTimeouts", 7),
          ("liInvalidSequences", 8))
    )


_LinkIncidentTrapCause_Type.__name__ = "Integer32"
_LinkIncidentTrapCause_Object = MibTableColumn
linkIncidentTrapCause = _LinkIncidentTrapCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2, 1, 12),
    _LinkIncidentTrapCause_Type()
)
linkIncidentTrapCause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkIncidentTrapCause.setStatus("current")
if mibBuilder.loadTexts:
    linkIncidentTrapCause.setDescription("This indicates the reason for the last link failure. liStatus indicates that the daughter board status has changed. liImplicitIncident indicates that a condition which may cause the recognition of a link incident in the attached node has been recognized. liBERthreshold indicates that the code violation error rate exceeded the threshold. liSignalOrSyncLoss indicates a loss of signal or loss of synchronization that persisted longer than the link interval duration. liNotOperationalSequence indicates the recognition of not-operational sequence, usually due to the operator taking the channel offline. liSequenceTimeout indicates a connection recovery timeout or response timeout occurring while in transmit OLS state. linvalidSequence indicates a UD or UDR sequence was recognized while in wait-for-offline-sequence state. ")
_CipCardDtrBrdLastStat_Type = TimeTicks
_CipCardDtrBrdLastStat_Object = MibTableColumn
cipCardDtrBrdLastStat = _CipCardDtrBrdLastStat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2, 1, 13),
    _CipCardDtrBrdLastStat_Type()
)
cipCardDtrBrdLastStat.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardDtrBrdLastStat.setStatus("current")
if mibBuilder.loadTexts:
    cipCardDtrBrdLastStat.setDescription("This object indicates how old the statistics are.")
_CipCardDtrBrdNextStat_Type = TimeTicks
_CipCardDtrBrdNextStat_Object = MibTableColumn
cipCardDtrBrdNextStat = _CipCardDtrBrdNextStat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2, 1, 14),
    _CipCardDtrBrdNextStat_Type()
)
cipCardDtrBrdNextStat.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardDtrBrdNextStat.setStatus("current")
if mibBuilder.loadTexts:
    cipCardDtrBrdNextStat.setDescription("This object indicates when statistics will next be read.")


class _CipCardDtrBrdChannelLoad1m_Type(Integer32):
    """Custom type cipCardDtrBrdChannelLoad1m based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CipCardDtrBrdChannelLoad1m_Type.__name__ = "Integer32"
_CipCardDtrBrdChannelLoad1m_Object = MibTableColumn
cipCardDtrBrdChannelLoad1m = _CipCardDtrBrdChannelLoad1m_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2, 1, 15),
    _CipCardDtrBrdChannelLoad1m_Type()
)
cipCardDtrBrdChannelLoad1m.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardDtrBrdChannelLoad1m.setStatus("current")
if mibBuilder.loadTexts:
    cipCardDtrBrdChannelLoad1m.setUnits("percent")
if mibBuilder.loadTexts:
    cipCardDtrBrdChannelLoad1m.setDescription("The average, over the last minute, of the percentage of time the channel adapter was busy communicating to a host.")


class _CipCardDtrBrdChannelLoad5m_Type(Integer32):
    """Custom type cipCardDtrBrdChannelLoad5m based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CipCardDtrBrdChannelLoad5m_Type.__name__ = "Integer32"
_CipCardDtrBrdChannelLoad5m_Object = MibTableColumn
cipCardDtrBrdChannelLoad5m = _CipCardDtrBrdChannelLoad5m_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2, 1, 16),
    _CipCardDtrBrdChannelLoad5m_Type()
)
cipCardDtrBrdChannelLoad5m.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardDtrBrdChannelLoad5m.setStatus("current")
if mibBuilder.loadTexts:
    cipCardDtrBrdChannelLoad5m.setUnits("percent")
if mibBuilder.loadTexts:
    cipCardDtrBrdChannelLoad5m.setDescription("The average, over the last 5 minutes, of the percentage of time the channel adapter was busy communicating to a host.")


class _CipCardDtrBrdChannelLoad60m_Type(Integer32):
    """Custom type cipCardDtrBrdChannelLoad60m based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CipCardDtrBrdChannelLoad60m_Type.__name__ = "Integer32"
_CipCardDtrBrdChannelLoad60m_Object = MibTableColumn
cipCardDtrBrdChannelLoad60m = _CipCardDtrBrdChannelLoad60m_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 2, 1, 17),
    _CipCardDtrBrdChannelLoad60m_Type()
)
cipCardDtrBrdChannelLoad60m.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardDtrBrdChannelLoad60m.setStatus("current")
if mibBuilder.loadTexts:
    cipCardDtrBrdChannelLoad60m.setUnits("percent")
if mibBuilder.loadTexts:
    cipCardDtrBrdChannelLoad60m.setDescription("The average, over the last 60 minutes, of the percentage of time the channel adapter was busy communicating to a host.")
_CipCardSubChannelTable_Object = MibTable
cipCardSubChannelTable = _CipCardSubChannelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3)
)
if mibBuilder.loadTexts:
    cipCardSubChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelTable.setDescription("This table contains a list of objects pertaining to each host connection.")
_CipCardSubChannelEntry_Object = MibTableRow
cipCardSubChannelEntry = _CipCardSubChannelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1)
)
cipCardSubChannelEntry.setIndexNames(
    (0, "CISCO-CHANNEL-MIB", "cipCardEntryIndex"),
    (0, "CISCO-CHANNEL-MIB", "cipCardDtrBrdIndex"),
    (0, "CISCO-CHANNEL-MIB", "cipCardSubChannelIndex"),
)
if mibBuilder.loadTexts:
    cipCardSubChannelEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelEntry.setDescription("A list of host connection statistics.")


class _CipCardSubChannelIndex_Type(Integer32):
    """Custom type cipCardSubChannelIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CipCardSubChannelIndex_Type.__name__ = "Integer32"
_CipCardSubChannelIndex_Object = MibTableColumn
cipCardSubChannelIndex = _CipCardSubChannelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1, 1),
    _CipCardSubChannelIndex_Type()
)
cipCardSubChannelIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardSubChannelIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelIndex.setDescription("This indicates which subchannel is being referenced for a particular daughter board on a CMCC card. This value is constructed as follows: path * 256 + device Path and device are the values in CipCardClawConfigTable.")
_CipCardSubChannelConnections_Type = Counter32
_CipCardSubChannelConnections_Object = MibTableColumn
cipCardSubChannelConnections = _CipCardSubChannelConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1, 2),
    _CipCardSubChannelConnections_Type()
)
cipCardSubChannelConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardSubChannelConnections.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelConnections.setDescription("Number of times a device was connected to the subchannel. For some devices, this correlates with the number of start subchannels.")
_CipCardSubChannelCancels_Type = Counter32
_CipCardSubChannelCancels_Object = MibTableColumn
cipCardSubChannelCancels = _CipCardSubChannelCancels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1, 3),
    _CipCardSubChannelCancels_Type()
)
cipCardSubChannelCancels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardSubChannelCancels.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelCancels.setDescription("Number of halt subchannels.")
_CipCardSubChannelSelectiveResets_Type = Counter32
_CipCardSubChannelSelectiveResets_Object = MibTableColumn
cipCardSubChannelSelectiveResets = _CipCardSubChannelSelectiveResets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1, 4),
    _CipCardSubChannelSelectiveResets_Type()
)
cipCardSubChannelSelectiveResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardSubChannelSelectiveResets.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelSelectiveResets.setDescription("Number of selective resets.")
_CipCardSubChannelSystemResets_Type = Counter32
_CipCardSubChannelSystemResets_Object = MibTableColumn
cipCardSubChannelSystemResets = _CipCardSubChannelSystemResets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1, 5),
    _CipCardSubChannelSystemResets_Type()
)
cipCardSubChannelSystemResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardSubChannelSystemResets.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelSystemResets.setDescription("Number of system resets.")
_CipCardSubChannelDeviceErrors_Type = Counter32
_CipCardSubChannelDeviceErrors_Object = MibTableColumn
cipCardSubChannelDeviceErrors = _CipCardSubChannelDeviceErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1, 6),
    _CipCardSubChannelDeviceErrors_Type()
)
cipCardSubChannelDeviceErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardSubChannelDeviceErrors.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelDeviceErrors.setDescription("Number of device level errors.")
_CipCardSubChannelWriteBlocksDropped_Type = Counter32
_CipCardSubChannelWriteBlocksDropped_Object = MibTableColumn
cipCardSubChannelWriteBlocksDropped = _CipCardSubChannelWriteBlocksDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1, 7),
    _CipCardSubChannelWriteBlocksDropped_Type()
)
cipCardSubChannelWriteBlocksDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardSubChannelWriteBlocksDropped.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelWriteBlocksDropped.setDescription("Number of times a block was received by the channel and a router buffer was not available so the block was discarded.")


class _CipCardSubChannelLastSenseData_Type(OctetString):
    """Custom type cipCardSubChannelLastSenseData based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_CipCardSubChannelLastSenseData_Type.__name__ = "OctetString"
_CipCardSubChannelLastSenseData_Object = MibTableColumn
cipCardSubChannelLastSenseData = _CipCardSubChannelLastSenseData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1, 8),
    _CipCardSubChannelLastSenseData_Type()
)
cipCardSubChannelLastSenseData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardSubChannelLastSenseData.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelLastSenseData.setDescription("This is the last sense data sent to the channel by this device.")
_CipCardSubChannelLastSenseDataTime_Type = TimeStamp
_CipCardSubChannelLastSenseDataTime_Object = MibTableColumn
cipCardSubChannelLastSenseDataTime = _CipCardSubChannelLastSenseDataTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1, 9),
    _CipCardSubChannelLastSenseDataTime_Type()
)
cipCardSubChannelLastSenseDataTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardSubChannelLastSenseDataTime.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelLastSenseDataTime.setDescription("This indicates the time when the last sense data was sent to the channel by this device.")
_CipCardSubChannelCuBusies_Type = Counter32
_CipCardSubChannelCuBusies_Object = MibTableColumn
cipCardSubChannelCuBusies = _CipCardSubChannelCuBusies_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1, 10),
    _CipCardSubChannelCuBusies_Type()
)
cipCardSubChannelCuBusies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardSubChannelCuBusies.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelCuBusies.setDescription("This is the number of control unit busies sent to the channel when this device was requested.")
_CipCardSubChannelCmdRetries_Type = Counter32
_CipCardSubChannelCmdRetries_Object = MibTableColumn
cipCardSubChannelCmdRetries = _CipCardSubChannelCmdRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1, 11),
    _CipCardSubChannelCmdRetries_Type()
)
cipCardSubChannelCmdRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardSubChannelCmdRetries.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelCmdRetries.setDescription("Number of times the subchannel went into command retry state. The sum of this value and cipCardSubChannelConnections gives the number of start subchannels.")
_CipCardSubChannelResetEvent_Type = TruthValue
_CipCardSubChannelResetEvent_Object = MibTableColumn
cipCardSubChannelResetEvent = _CipCardSubChannelResetEvent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1, 12),
    _CipCardSubChannelResetEvent_Type()
)
cipCardSubChannelResetEvent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardSubChannelResetEvent.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelResetEvent.setDescription("A state that a device gets into after a system reset and is cleared by a resetting event unit check.")
_CipCardSubChannelShortBusy_Type = TruthValue
_CipCardSubChannelShortBusy_Object = MibTableColumn
cipCardSubChannelShortBusy = _CipCardSubChannelShortBusy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1, 13),
    _CipCardSubChannelShortBusy_Type()
)
cipCardSubChannelShortBusy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardSubChannelShortBusy.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelShortBusy.setDescription("A transient state that a device can get into during processing of various resets.")
_CipCardSubChannelCMDRetry_Type = TruthValue
_CipCardSubChannelCMDRetry_Object = MibTableColumn
cipCardSubChannelCMDRetry = _CipCardSubChannelCMDRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1, 14),
    _CipCardSubChannelCMDRetry_Type()
)
cipCardSubChannelCMDRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardSubChannelCMDRetry.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelCMDRetry.setDescription("A state that a device can get into if the mainframe tries to write data to the CMCC when the CMCC has no buffers for it or if the mainframe performs a read operation and the CMCC doesn't have any data to send.")
_CipCardSubChannelBufferWait_Type = TruthValue
_CipCardSubChannelBufferWait_Object = MibTableColumn
cipCardSubChannelBufferWait = _CipCardSubChannelBufferWait_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1, 15),
    _CipCardSubChannelBufferWait_Type()
)
cipCardSubChannelBufferWait.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardSubChannelBufferWait.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelBufferWait.setDescription("A state that a device can get into when the mainframe tries to write data to the CMCC and the CMCC has no buffers for all of the write operation.")
_CipCardSubChannelStatPending_Type = TruthValue
_CipCardSubChannelStatPending_Object = MibTableColumn
cipCardSubChannelStatPending = _CipCardSubChannelStatPending_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1, 16),
    _CipCardSubChannelStatPending_Type()
)
cipCardSubChannelStatPending.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardSubChannelStatPending.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelStatPending.setDescription("Indicates that the CMCC has status to present for a particular device. The indication is cleared when the mainframe excepts the status.")
_CipCardSubChannelSuspend_Type = TruthValue
_CipCardSubChannelSuspend_Object = MibTableColumn
cipCardSubChannelSuspend = _CipCardSubChannelSuspend_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1, 17),
    _CipCardSubChannelSuspend_Type()
)
cipCardSubChannelSuspend.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardSubChannelSuspend.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelSuspend.setDescription("Indicates that the device task has decided to suspend data transfer for a particular device.")
_CipCardSubChannelFBLWait_Type = TruthValue
_CipCardSubChannelFBLWait_Object = MibTableColumn
cipCardSubChannelFBLWait = _CipCardSubChannelFBLWait_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 3, 1, 18),
    _CipCardSubChannelFBLWait_Type()
)
cipCardSubChannelFBLWait.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardSubChannelFBLWait.setStatus("current")
if mibBuilder.loadTexts:
    cipCardSubChannelFBLWait.setDescription("A state that a device can get into when the mainframe tries to write data to the CMCC and the CMCC has no buffers for all of the write operation.")
_CipCardClaw_ObjectIdentity = ObjectIdentity
cipCardClaw = _CipCardClaw_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4)
)
_CipCardClawTable_Object = MibTable
cipCardClawTable = _CipCardClawTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cipCardClawTable.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawTable.setDescription("This table contains status and other information not covered in the following tables for the Common Link Access to Workstation (CLAW) protocol.")
_CipCardClawEntry_Object = MibTableRow
cipCardClawEntry = _CipCardClawEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 1, 1)
)
cipCardClawEntry.setIndexNames(
    (0, "CISCO-CHANNEL-MIB", "cipCardEntryIndex"),
    (0, "CISCO-CHANNEL-MIB", "cipCardDtrBrdIndex"),
    (0, "CISCO-CHANNEL-MIB", "cipCardSubChannelIndex"),
    (0, "CISCO-CHANNEL-MIB", "cipCardClawIndex"),
)
if mibBuilder.loadTexts:
    cipCardClawEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawEntry.setDescription("A list of CLAW values.")


class _CipCardClawIndex_Type(Integer32):
    """Custom type cipCardClawIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CipCardClawIndex_Type.__name__ = "Integer32"
_CipCardClawIndex_Object = MibTableColumn
cipCardClawIndex = _CipCardClawIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 1, 1, 1),
    _CipCardClawIndex_Type()
)
cipCardClawIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardClawIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawIndex.setDescription("This indicates which CLAW link is being referenced for a particular subchannel on a daughter board on a CMCC card.")
_CipCardClawConnected_Type = TruthValue
_CipCardClawConnected_Object = MibTableColumn
cipCardClawConnected = _CipCardClawConnected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 1, 1, 2),
    _CipCardClawConnected_Type()
)
cipCardClawConnected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardClawConnected.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawConnected.setDescription("Indicates CLAW connection status.")
_CipCardClawConfigTable_Object = MibTable
cipCardClawConfigTable = _CipCardClawConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cipCardClawConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawConfigTable.setDescription("This table contains configuration information for the Common Link Access to Workstation (CLAW) protocol.")
_CipCardClawConfigEntry_Object = MibTableRow
cipCardClawConfigEntry = _CipCardClawConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 2, 1)
)
cipCardClawConfigEntry.setIndexNames(
    (0, "CISCO-CHANNEL-MIB", "cipCardEntryIndex"),
    (0, "CISCO-CHANNEL-MIB", "cipCardDtrBrdIndex"),
    (0, "CISCO-CHANNEL-MIB", "cipCardSubChannelIndex"),
    (0, "CISCO-CHANNEL-MIB", "cipCardClawIndex"),
)
if mibBuilder.loadTexts:
    cipCardClawConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawConfigEntry.setDescription("A list of CLAW configuration values.")


class _CipCardClawConfigPath_Type(OctetString):
    """Custom type cipCardClawConfigPath based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_CipCardClawConfigPath_Type.__name__ = "OctetString"
_CipCardClawConfigPath_Object = MibTableColumn
cipCardClawConfigPath = _CipCardClawConfigPath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 2, 1, 1),
    _CipCardClawConfigPath_Type()
)
cipCardClawConfigPath.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardClawConfigPath.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawConfigPath.setDescription("Hex path identifier for the escon director switch port containing the fiber from the channel on the host to which this CMCC CLAW task connects. This is a concatenation of the switch port number, the channel logical address (used by the host to associate an logical partition (LPAR) with the control unit), and the control unit logical address (address of a logical control unit used by the host to associate a group of physical devices). For a directly connected channel, the switch port number is usually 01.")


class _CipCardClawConfigDevice_Type(OctetString):
    """Custom type cipCardClawConfigDevice based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_CipCardClawConfigDevice_Type.__name__ = "OctetString"
_CipCardClawConfigDevice_Object = MibTableColumn
cipCardClawConfigDevice = _CipCardClawConfigDevice_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 2, 1, 2),
    _CipCardClawConfigDevice_Type()
)
cipCardClawConfigDevice.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardClawConfigDevice.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawConfigDevice.setDescription("Two digit hex device address for the device the SNA host will use to communicate with the CLAW task on the CMCC card. The address must be even.")
_CipCardClawConfigIpAddr_Type = IpAddress
_CipCardClawConfigIpAddr_Object = MibTableColumn
cipCardClawConfigIpAddr = _CipCardClawConfigIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 2, 1, 3),
    _CipCardClawConfigIpAddr_Type()
)
cipCardClawConfigIpAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardClawConfigIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawConfigIpAddr.setDescription("IP address of the host application for the CMCC CLAW task as specified in the HOME statement of the PROFILE TCPIP.")


class _CipCardClawConfigHostName_Type(DisplayString):
    """Custom type cipCardClawConfigHostName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 10),
    )


_CipCardClawConfigHostName_Type.__name__ = "DisplayString"
_CipCardClawConfigHostName_Object = MibTableColumn
cipCardClawConfigHostName = _CipCardClawConfigHostName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 2, 1, 4),
    _CipCardClawConfigHostName_Type()
)
cipCardClawConfigHostName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardClawConfigHostName.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawConfigHostName.setDescription("CLAW host name for this CLAW device.")


class _CipCardClawConfigRouterName_Type(DisplayString):
    """Custom type cipCardClawConfigRouterName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 10),
    )


_CipCardClawConfigRouterName_Type.__name__ = "DisplayString"
_CipCardClawConfigRouterName_Object = MibTableColumn
cipCardClawConfigRouterName = _CipCardClawConfigRouterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 2, 1, 5),
    _CipCardClawConfigRouterName_Type()
)
cipCardClawConfigRouterName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardClawConfigRouterName.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawConfigRouterName.setDescription("CLAW router name for this CLAW device.")


class _CipCardClawConfigHostAppl_Type(DisplayString):
    """Custom type cipCardClawConfigHostAppl based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 10),
    )


_CipCardClawConfigHostAppl_Type.__name__ = "DisplayString"
_CipCardClawConfigHostAppl_Object = MibTableColumn
cipCardClawConfigHostAppl = _CipCardClawConfigHostAppl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 2, 1, 6),
    _CipCardClawConfigHostAppl_Type()
)
cipCardClawConfigHostAppl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardClawConfigHostAppl.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawConfigHostAppl.setDescription("CLAW host application name for this CLAW connection.")


class _CipCardClawConfigRouterAppl_Type(DisplayString):
    """Custom type cipCardClawConfigRouterAppl based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 10),
    )


_CipCardClawConfigRouterAppl_Type.__name__ = "DisplayString"
_CipCardClawConfigRouterAppl_Object = MibTableColumn
cipCardClawConfigRouterAppl = _CipCardClawConfigRouterAppl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 2, 1, 7),
    _CipCardClawConfigRouterAppl_Type()
)
cipCardClawConfigRouterAppl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardClawConfigRouterAppl.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawConfigRouterAppl.setDescription("CLAW router application name for this CLAW connection.")
_CipCardClawConfigBroadcastEnable_Type = TruthValue
_CipCardClawConfigBroadcastEnable_Object = MibTableColumn
cipCardClawConfigBroadcastEnable = _CipCardClawConfigBroadcastEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 2, 1, 8),
    _CipCardClawConfigBroadcastEnable_Type()
)
cipCardClawConfigBroadcastEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardClawConfigBroadcastEnable.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawConfigBroadcastEnable.setDescription("Control processing of broadcast frames for the path/device. Enable turns broadcast processing on.")
_CipCardClawConfigRowStatus_Type = RowStatus
_CipCardClawConfigRowStatus_Object = MibTableColumn
cipCardClawConfigRowStatus = _CipCardClawConfigRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 2, 1, 9),
    _CipCardClawConfigRowStatus_Type()
)
cipCardClawConfigRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardClawConfigRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawConfigRowStatus.setDescription("This object is used by a management station to create or delete the row entry in cipCardClawConfigTable following the RowStatus textual convention.")
_CipCardClawDataXferStatsTable_Object = MibTable
cipCardClawDataXferStatsTable = _CipCardClawDataXferStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 3)
)
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsTable.setDescription("This table contains a list of objects pertaining to data transfer statistics per CLAW Logical Link.")
_CipCardClawDataXferStatsEntry_Object = MibTableRow
cipCardClawDataXferStatsEntry = _CipCardClawDataXferStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 3, 1)
)
cipCardClawDataXferStatsEntry.setIndexNames(
    (0, "CISCO-CHANNEL-MIB", "cipCardEntryIndex"),
    (0, "CISCO-CHANNEL-MIB", "cipCardDtrBrdIndex"),
    (0, "CISCO-CHANNEL-MIB", "cipCardSubChannelIndex"),
    (0, "CISCO-CHANNEL-MIB", "cipCardClawIndex"),
)
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsEntry.setDescription("A list of daughter board statistics.")
_CipCardClawDataXferStatsBlocksRead_Type = Counter32
_CipCardClawDataXferStatsBlocksRead_Object = MibTableColumn
cipCardClawDataXferStatsBlocksRead = _CipCardClawDataXferStatsBlocksRead_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 3, 1, 1),
    _CipCardClawDataXferStatsBlocksRead_Type()
)
cipCardClawDataXferStatsBlocksRead.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsBlocksRead.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsBlocksRead.setDescription("Number of successful read data transfer channel command words (CCWs) from the channel perspective.")
_CipCardClawDataXferStatsBlocksWritten_Type = Counter32
_CipCardClawDataXferStatsBlocksWritten_Object = MibTableColumn
cipCardClawDataXferStatsBlocksWritten = _CipCardClawDataXferStatsBlocksWritten_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 3, 1, 2),
    _CipCardClawDataXferStatsBlocksWritten_Type()
)
cipCardClawDataXferStatsBlocksWritten.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsBlocksWritten.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsBlocksWritten.setDescription("Number of successful write data transfer CCWs from the channel perspective.")
_CipCardClawDataXferStatsBytesRead_Type = Counter32
_CipCardClawDataXferStatsBytesRead_Object = MibTableColumn
cipCardClawDataXferStatsBytesRead = _CipCardClawDataXferStatsBytesRead_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 3, 1, 3),
    _CipCardClawDataXferStatsBytesRead_Type()
)
cipCardClawDataXferStatsBytesRead.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsBytesRead.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsBytesRead.setDescription("Number of bytes successfully read from the channel perspective.")
_CipCardClawDataXferStatsHCBytesRead_Type = Counter64
_CipCardClawDataXferStatsHCBytesRead_Object = MibTableColumn
cipCardClawDataXferStatsHCBytesRead = _CipCardClawDataXferStatsHCBytesRead_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 3, 1, 4),
    _CipCardClawDataXferStatsHCBytesRead_Type()
)
cipCardClawDataXferStatsHCBytesRead.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsHCBytesRead.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsHCBytesRead.setDescription("Number of bytes successfully read from the channel perspective. This is the 64-bit (High Capacity) version of clawDataXferStatsBytesRead.")
_CipCardClawDataXferStatsBytesWritten_Type = Counter32
_CipCardClawDataXferStatsBytesWritten_Object = MibTableColumn
cipCardClawDataXferStatsBytesWritten = _CipCardClawDataXferStatsBytesWritten_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 3, 1, 5),
    _CipCardClawDataXferStatsBytesWritten_Type()
)
cipCardClawDataXferStatsBytesWritten.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsBytesWritten.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsBytesWritten.setDescription("Number of bytes successfully written from the channel perspective.")
_CipCardClawDataXferStatsHCBytesWritten_Type = Counter64
_CipCardClawDataXferStatsHCBytesWritten_Object = MibTableColumn
cipCardClawDataXferStatsHCBytesWritten = _CipCardClawDataXferStatsHCBytesWritten_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 3, 1, 6),
    _CipCardClawDataXferStatsHCBytesWritten_Type()
)
cipCardClawDataXferStatsHCBytesWritten.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsHCBytesWritten.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsHCBytesWritten.setDescription("Number of bytes successfully written from the channel perspective. This is the 64-bit version version of clawDataXferStatsBytesWritten.")
_CipCardClawDataXferStatsReadBlocksDropped_Type = Counter32
_CipCardClawDataXferStatsReadBlocksDropped_Object = MibTableColumn
cipCardClawDataXferStatsReadBlocksDropped = _CipCardClawDataXferStatsReadBlocksDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 3, 1, 7),
    _CipCardClawDataXferStatsReadBlocksDropped_Type()
)
cipCardClawDataXferStatsReadBlocksDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsReadBlocksDropped.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsReadBlocksDropped.setDescription("Number of read blocks dropped.")
_CipCardClawDataXferStatsWriteBlocksDropped_Type = Counter32
_CipCardClawDataXferStatsWriteBlocksDropped_Object = MibTableColumn
cipCardClawDataXferStatsWriteBlocksDropped = _CipCardClawDataXferStatsWriteBlocksDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 3, 1, 8),
    _CipCardClawDataXferStatsWriteBlocksDropped_Type()
)
cipCardClawDataXferStatsWriteBlocksDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsWriteBlocksDropped.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsWriteBlocksDropped.setDescription("Number of write blocks dropped.")
_CipCardClawDataXferStatsBufferGetRetryCount_Type = Counter32
_CipCardClawDataXferStatsBufferGetRetryCount_Object = MibTableColumn
cipCardClawDataXferStatsBufferGetRetryCount = _CipCardClawDataXferStatsBufferGetRetryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 4, 3, 1, 9),
    _CipCardClawDataXferStatsBufferGetRetryCount_Type()
)
cipCardClawDataXferStatsBufferGetRetryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsBufferGetRetryCount.setStatus("current")
if mibBuilder.loadTexts:
    cipCardClawDataXferStatsBufferGetRetryCount.setDescription("Number of times a buffer was requested and none were available.")
_CipCardTraps_ObjectIdentity = ObjectIdentity
cipCardTraps = _CipCardTraps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 5)
)
_CipCardApplicationTable_Object = MibTable
cipCardApplicationTable = _CipCardApplicationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 6)
)
if mibBuilder.loadTexts:
    cipCardApplicationTable.setStatus("current")
if mibBuilder.loadTexts:
    cipCardApplicationTable.setDescription("This table contains information on the applications loaded on the CMCC card.")
_CipCardApplicationEntry_Object = MibTableRow
cipCardApplicationEntry = _CipCardApplicationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 6, 1)
)
cipCardApplicationEntry.setIndexNames(
    (0, "CISCO-CHANNEL-MIB", "cipCardEntryIndex"),
    (0, "CISCO-CHANNEL-MIB", "cipCardApplicationNameIndex"),
)
if mibBuilder.loadTexts:
    cipCardApplicationEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipCardApplicationEntry.setDescription("A list of application information.")


class _CipCardApplicationNameIndex_Type(DisplayString):
    """Custom type cipCardApplicationNameIndex based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(32, 32),
    )
    fixed_length = 32


_CipCardApplicationNameIndex_Type.__name__ = "DisplayString"
_CipCardApplicationNameIndex_Object = MibTableColumn
cipCardApplicationNameIndex = _CipCardApplicationNameIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 6, 1, 1),
    _CipCardApplicationNameIndex_Type()
)
cipCardApplicationNameIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipCardApplicationNameIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipCardApplicationNameIndex.setDescription("The application name.")
_CipCardApplicationRevision_Type = Integer32
_CipCardApplicationRevision_Object = MibTableColumn
cipCardApplicationRevision = _CipCardApplicationRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 6, 1, 2),
    _CipCardApplicationRevision_Type()
)
cipCardApplicationRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardApplicationRevision.setStatus("current")
if mibBuilder.loadTexts:
    cipCardApplicationRevision.setDescription("The application's software revision number.")


class _CipCardApplicationCompileInfo_Type(DisplayString):
    """Custom type cipCardApplicationCompileInfo based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CipCardApplicationCompileInfo_Type.__name__ = "DisplayString"
_CipCardApplicationCompileInfo_Object = MibTableColumn
cipCardApplicationCompileInfo = _CipCardApplicationCompileInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 6, 1, 3),
    _CipCardApplicationCompileInfo_Type()
)
cipCardApplicationCompileInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipCardApplicationCompileInfo.setStatus("current")
if mibBuilder.loadTexts:
    cipCardApplicationCompileInfo.setDescription("The application's compilation information (date and user-id)")
_CiscoChannelMibConformance_ObjectIdentity = ObjectIdentity
ciscoChannelMibConformance = _CiscoChannelMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 2)
)
_CiscoChannelMibCompliances_ObjectIdentity = ObjectIdentity
ciscoChannelMibCompliances = _CiscoChannelMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 2, 1)
)
_CiscoChannelMibGroups_ObjectIdentity = ObjectIdentity
ciscoChannelMibGroups = _CiscoChannelMibGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 2, 2)
)

# Managed Objects groups

ciscoChannelGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 2, 2, 1)
)
ciscoChannelGroup.setObjects(
      *(("CISCO-CHANNEL-MIB", "cipCardEntryName"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryTotalMemory"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryFreeMemory"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryCpuUtilization"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryTimeSinceLastReset"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryMajorSwRevisionNr"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryMinorSwRevisionNr"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryMajorHwRevisionNr"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryMinorHwRevisionNr"),
        ("CISCO-CHANNEL-MIB", "cipCardApplicationRevision"),
        ("CISCO-CHANNEL-MIB", "cipCardApplicationCompileInfo"),
        ("CISCO-CHANNEL-MIB", "cipCardDtrBrdType"),
        ("CISCO-CHANNEL-MIB", "cipCardDtrBrdStatus"),
        ("CISCO-CHANNEL-MIB", "cipCardDtrBrdSignal"),
        ("CISCO-CHANNEL-MIB", "cipCardDtrBrdOnline"),
        ("CISCO-CHANNEL-MIB", "implicitIncidents"),
        ("CISCO-CHANNEL-MIB", "codeViolationErrors"),
        ("CISCO-CHANNEL-MIB", "linkFailureSignalOrSyncLoss"),
        ("CISCO-CHANNEL-MIB", "linkFailureNOSs"),
        ("CISCO-CHANNEL-MIB", "linkFailureSequenceTimeouts"),
        ("CISCO-CHANNEL-MIB", "linkFailureInvalidSequences"),
        ("CISCO-CHANNEL-MIB", "linkIncidentTrapCause"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelIndex"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelConnections"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelCancels"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelSelectiveResets"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelSystemResets"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelDeviceErrors"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelWriteBlocksDropped"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelLastSenseData"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelLastSenseDataTime"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelCuBusies"),
        ("CISCO-CHANNEL-MIB", "cipCardClawIndex"),
        ("CISCO-CHANNEL-MIB", "cipCardClawConnected"),
        ("CISCO-CHANNEL-MIB", "cipCardClawConfigPath"),
        ("CISCO-CHANNEL-MIB", "cipCardClawConfigDevice"),
        ("CISCO-CHANNEL-MIB", "cipCardClawConfigIpAddr"),
        ("CISCO-CHANNEL-MIB", "cipCardClawConfigHostName"),
        ("CISCO-CHANNEL-MIB", "cipCardClawConfigRouterName"),
        ("CISCO-CHANNEL-MIB", "cipCardClawConfigHostAppl"),
        ("CISCO-CHANNEL-MIB", "cipCardClawConfigRouterAppl"),
        ("CISCO-CHANNEL-MIB", "cipCardClawDataXferStatsBlocksRead"),
        ("CISCO-CHANNEL-MIB", "cipCardClawDataXferStatsBlocksWritten"),
        ("CISCO-CHANNEL-MIB", "cipCardClawDataXferStatsBytesRead"),
        ("CISCO-CHANNEL-MIB", "cipCardClawDataXferStatsHCBytesRead"),
        ("CISCO-CHANNEL-MIB", "cipCardClawDataXferStatsBytesWritten"),
        ("CISCO-CHANNEL-MIB", "cipCardClawDataXferStatsHCBytesWritten"),
        ("CISCO-CHANNEL-MIB", "cipCardClawDataXferStatsReadBlocksDropped"),
        ("CISCO-CHANNEL-MIB", "cipCardClawDataXferStatsWriteBlocksDropped"),
        ("CISCO-CHANNEL-MIB", "cipCardClawDataXferStatsBufferGetRetryCount"))
)
if mibBuilder.loadTexts:
    ciscoChannelGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoChannelGroup.setDescription("A collection of objects providing configuration capability.")

ciscoChannelGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 2, 2, 2)
)
ciscoChannelGroupRev1.setObjects(
      *(("CISCO-CHANNEL-MIB", "cipCardEntryName"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryTotalMemory"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryFreeMemory"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryCpuUtilization"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryTimeSinceLastReset"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryMajorSwRevisionNr"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryMinorSwRevisionNr"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryMajorHwRevisionNr"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryMinorHwRevisionNr"),
        ("CISCO-CHANNEL-MIB", "cipCardApplicationRevision"),
        ("CISCO-CHANNEL-MIB", "cipCardApplicationCompileInfo"),
        ("CISCO-CHANNEL-MIB", "cipCardDtrBrdType"),
        ("CISCO-CHANNEL-MIB", "cipCardDtrBrdStatus"),
        ("CISCO-CHANNEL-MIB", "cipCardDtrBrdSignal"),
        ("CISCO-CHANNEL-MIB", "cipCardDtrBrdOnline"),
        ("CISCO-CHANNEL-MIB", "implicitIncidents"),
        ("CISCO-CHANNEL-MIB", "codeViolationErrors"),
        ("CISCO-CHANNEL-MIB", "linkFailureSignalOrSyncLoss"),
        ("CISCO-CHANNEL-MIB", "linkFailureNOSs"),
        ("CISCO-CHANNEL-MIB", "linkFailureSequenceTimeouts"),
        ("CISCO-CHANNEL-MIB", "linkFailureInvalidSequences"),
        ("CISCO-CHANNEL-MIB", "linkIncidentTrapCause"),
        ("CISCO-CHANNEL-MIB", "cipCardDtrBrdLastStat"),
        ("CISCO-CHANNEL-MIB", "cipCardDtrBrdNextStat"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelIndex"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelConnections"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelCancels"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelSelectiveResets"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelSystemResets"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelDeviceErrors"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelWriteBlocksDropped"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelLastSenseData"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelLastSenseDataTime"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelCuBusies"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelCmdRetries"),
        ("CISCO-CHANNEL-MIB", "cipCardClawIndex"),
        ("CISCO-CHANNEL-MIB", "cipCardClawConnected"),
        ("CISCO-CHANNEL-MIB", "cipCardClawConfigPath"),
        ("CISCO-CHANNEL-MIB", "cipCardClawConfigDevice"),
        ("CISCO-CHANNEL-MIB", "cipCardClawConfigIpAddr"),
        ("CISCO-CHANNEL-MIB", "cipCardClawConfigHostName"),
        ("CISCO-CHANNEL-MIB", "cipCardClawConfigRouterName"),
        ("CISCO-CHANNEL-MIB", "cipCardClawConfigHostAppl"),
        ("CISCO-CHANNEL-MIB", "cipCardClawConfigRouterAppl"),
        ("CISCO-CHANNEL-MIB", "cipCardClawDataXferStatsBlocksRead"),
        ("CISCO-CHANNEL-MIB", "cipCardClawDataXferStatsBlocksWritten"),
        ("CISCO-CHANNEL-MIB", "cipCardClawDataXferStatsBytesRead"),
        ("CISCO-CHANNEL-MIB", "cipCardClawDataXferStatsHCBytesRead"),
        ("CISCO-CHANNEL-MIB", "cipCardClawDataXferStatsBytesWritten"),
        ("CISCO-CHANNEL-MIB", "cipCardClawDataXferStatsHCBytesWritten"),
        ("CISCO-CHANNEL-MIB", "cipCardClawDataXferStatsReadBlocksDropped"),
        ("CISCO-CHANNEL-MIB", "cipCardClawDataXferStatsWriteBlocksDropped"),
        ("CISCO-CHANNEL-MIB", "cipCardClawDataXferStatsBufferGetRetryCount"))
)
if mibBuilder.loadTexts:
    ciscoChannelGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoChannelGroupRev1.setDescription("A collection of objects providing configuration capability.")

ciscoChannelGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 2, 2, 3)
)
ciscoChannelGroupRev2.setObjects(
      *(("CISCO-CHANNEL-MIB", "cipCardEntryCpuLoad1m"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryCpuLoad5m"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryCpuLoad60m"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryDmaLoad1m"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryDmaLoad5m"),
        ("CISCO-CHANNEL-MIB", "cipCardEntryDmaLoad60m"),
        ("CISCO-CHANNEL-MIB", "cipCardDtrBrdChannelLoad1m"),
        ("CISCO-CHANNEL-MIB", "cipCardDtrBrdChannelLoad5m"),
        ("CISCO-CHANNEL-MIB", "cipCardDtrBrdChannelLoad60m"),
        ("CISCO-CHANNEL-MIB", "cipCardClawConfigBroadcastEnable"),
        ("CISCO-CHANNEL-MIB", "cipCardClawConfigRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoChannelGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoChannelGroupRev2.setDescription("A collection of objects providing configuration capability.")

ciscoChannelGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 2, 2, 4)
)
ciscoChannelGroupRev3.setObjects(
      *(("CISCO-CHANNEL-MIB", "cipCardSubChannelResetEvent"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelShortBusy"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelCMDRetry"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelBufferWait"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelStatPending"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelSuspend"),
        ("CISCO-CHANNEL-MIB", "cipCardSubChannelFBLWait"))
)
if mibBuilder.loadTexts:
    ciscoChannelGroupRev3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoChannelGroupRev3.setDescription("A collection of Subchannel device status objects.")


# Notification objects

cipCardLinkFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 5, 1)
)
cipCardLinkFailure.setObjects(
      *(("CISCO-CHANNEL-MIB", "cipCardDtrBrdIndex"),
        ("CISCO-CHANNEL-MIB", "cipCardDtrBrdStatus"),
        ("CISCO-CHANNEL-MIB", "cipCardDtrBrdSignal"),
        ("CISCO-CHANNEL-MIB", "linkIncidentTrapCause"),
        ("CISCO-CHANNEL-MIB", "implicitIncidents"),
        ("CISCO-CHANNEL-MIB", "codeViolationErrors"),
        ("CISCO-CHANNEL-MIB", "linkFailureSignalOrSyncLoss"),
        ("CISCO-CHANNEL-MIB", "linkFailureNOSs"),
        ("CISCO-CHANNEL-MIB", "linkFailureSequenceTimeouts"),
        ("CISCO-CHANNEL-MIB", "linkFailureInvalidSequences"))
)
if mibBuilder.loadTexts:
    cipCardLinkFailure.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cipCardLinkFailure.setDescription("This trap indicates that a significant link event has been recognized resulting in the degradation of the interface line quality. (This trap was deactivated 6/97, below trap is now sent on link failures)")

cipCardDtrBrdLinkFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 1, 5, 2)
)
cipCardDtrBrdLinkFailure.setObjects(
      *(("CISCO-CHANNEL-MIB", "cipCardDtrBrdStatus"),
        ("CISCO-CHANNEL-MIB", "cipCardDtrBrdSignal"),
        ("CISCO-CHANNEL-MIB", "linkIncidentTrapCause"))
)
if mibBuilder.loadTexts:
    cipCardDtrBrdLinkFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipCardDtrBrdLinkFailure.setDescription("This trap indicates that a significant link event has been recognized resulting in the degradation of the interface line quality.")


# Notifications groups


# Agent capabilities


# Module compliance

ciscoChannelMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 2, 1, 1)
)
ciscoChannelMibCompliance.setObjects(
    ("CISCO-CHANNEL-MIB", "ciscoChannelGroup")
)
if mibBuilder.loadTexts:
    ciscoChannelMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoChannelMibCompliance.setDescription("The compliance statement for the TcpIP Offload feature.")

ciscoChannelMibComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 2, 1, 2)
)
ciscoChannelMibComplianceRev1.setObjects(
    ("CISCO-CHANNEL-MIB", "ciscoChannelGroupRev1")
)
if mibBuilder.loadTexts:
    ciscoChannelMibComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoChannelMibComplianceRev1.setDescription("The compliance statement for the TcpIP Offload feature.")

ciscoChannelMibComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 20, 2, 1, 3)
)
ciscoChannelMibComplianceRev2.setObjects(
      *(("CISCO-CHANNEL-MIB", "ciscoChannelGroupRev1"),
        ("CISCO-CHANNEL-MIB", "ciscoChannelGroupRev2"))
)
if mibBuilder.loadTexts:
    ciscoChannelMibComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoChannelMibComplianceRev2.setDescription("The compliance statement for the TcpIP Offload & CSNA features.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CHANNEL-MIB",
    **{"channel": channel,
       "cipCard": cipCard,
       "cipCardTable": cipCardTable,
       "cipCardEntry": cipCardEntry,
       "cipCardEntryIndex": cipCardEntryIndex,
       "cipCardEntryName": cipCardEntryName,
       "cipCardEntryTotalMemory": cipCardEntryTotalMemory,
       "cipCardEntryFreeMemory": cipCardEntryFreeMemory,
       "cipCardEntryCpuUtilization": cipCardEntryCpuUtilization,
       "cipCardEntryTimeSinceLastReset": cipCardEntryTimeSinceLastReset,
       "cipCardEntryMajorSwRevisionNr": cipCardEntryMajorSwRevisionNr,
       "cipCardEntryMinorSwRevisionNr": cipCardEntryMinorSwRevisionNr,
       "cipCardEntryMajorHwRevisionNr": cipCardEntryMajorHwRevisionNr,
       "cipCardEntryMinorHwRevisionNr": cipCardEntryMinorHwRevisionNr,
       "cipCardEntryCpuLoad1m": cipCardEntryCpuLoad1m,
       "cipCardEntryCpuLoad5m": cipCardEntryCpuLoad5m,
       "cipCardEntryCpuLoad60m": cipCardEntryCpuLoad60m,
       "cipCardEntryDmaLoad1m": cipCardEntryDmaLoad1m,
       "cipCardEntryDmaLoad5m": cipCardEntryDmaLoad5m,
       "cipCardEntryDmaLoad60m": cipCardEntryDmaLoad60m,
       "cipCardDaughterBoardTable": cipCardDaughterBoardTable,
       "cipCardDaughterBoardEntry": cipCardDaughterBoardEntry,
       "cipCardDtrBrdIndex": cipCardDtrBrdIndex,
       "cipCardDtrBrdType": cipCardDtrBrdType,
       "cipCardDtrBrdStatus": cipCardDtrBrdStatus,
       "cipCardDtrBrdSignal": cipCardDtrBrdSignal,
       "cipCardDtrBrdOnline": cipCardDtrBrdOnline,
       "implicitIncidents": implicitIncidents,
       "codeViolationErrors": codeViolationErrors,
       "linkFailureSignalOrSyncLoss": linkFailureSignalOrSyncLoss,
       "linkFailureNOSs": linkFailureNOSs,
       "linkFailureSequenceTimeouts": linkFailureSequenceTimeouts,
       "linkFailureInvalidSequences": linkFailureInvalidSequences,
       "linkIncidentTrapCause": linkIncidentTrapCause,
       "cipCardDtrBrdLastStat": cipCardDtrBrdLastStat,
       "cipCardDtrBrdNextStat": cipCardDtrBrdNextStat,
       "cipCardDtrBrdChannelLoad1m": cipCardDtrBrdChannelLoad1m,
       "cipCardDtrBrdChannelLoad5m": cipCardDtrBrdChannelLoad5m,
       "cipCardDtrBrdChannelLoad60m": cipCardDtrBrdChannelLoad60m,
       "cipCardSubChannelTable": cipCardSubChannelTable,
       "cipCardSubChannelEntry": cipCardSubChannelEntry,
       "cipCardSubChannelIndex": cipCardSubChannelIndex,
       "cipCardSubChannelConnections": cipCardSubChannelConnections,
       "cipCardSubChannelCancels": cipCardSubChannelCancels,
       "cipCardSubChannelSelectiveResets": cipCardSubChannelSelectiveResets,
       "cipCardSubChannelSystemResets": cipCardSubChannelSystemResets,
       "cipCardSubChannelDeviceErrors": cipCardSubChannelDeviceErrors,
       "cipCardSubChannelWriteBlocksDropped": cipCardSubChannelWriteBlocksDropped,
       "cipCardSubChannelLastSenseData": cipCardSubChannelLastSenseData,
       "cipCardSubChannelLastSenseDataTime": cipCardSubChannelLastSenseDataTime,
       "cipCardSubChannelCuBusies": cipCardSubChannelCuBusies,
       "cipCardSubChannelCmdRetries": cipCardSubChannelCmdRetries,
       "cipCardSubChannelResetEvent": cipCardSubChannelResetEvent,
       "cipCardSubChannelShortBusy": cipCardSubChannelShortBusy,
       "cipCardSubChannelCMDRetry": cipCardSubChannelCMDRetry,
       "cipCardSubChannelBufferWait": cipCardSubChannelBufferWait,
       "cipCardSubChannelStatPending": cipCardSubChannelStatPending,
       "cipCardSubChannelSuspend": cipCardSubChannelSuspend,
       "cipCardSubChannelFBLWait": cipCardSubChannelFBLWait,
       "cipCardClaw": cipCardClaw,
       "cipCardClawTable": cipCardClawTable,
       "cipCardClawEntry": cipCardClawEntry,
       "cipCardClawIndex": cipCardClawIndex,
       "cipCardClawConnected": cipCardClawConnected,
       "cipCardClawConfigTable": cipCardClawConfigTable,
       "cipCardClawConfigEntry": cipCardClawConfigEntry,
       "cipCardClawConfigPath": cipCardClawConfigPath,
       "cipCardClawConfigDevice": cipCardClawConfigDevice,
       "cipCardClawConfigIpAddr": cipCardClawConfigIpAddr,
       "cipCardClawConfigHostName": cipCardClawConfigHostName,
       "cipCardClawConfigRouterName": cipCardClawConfigRouterName,
       "cipCardClawConfigHostAppl": cipCardClawConfigHostAppl,
       "cipCardClawConfigRouterAppl": cipCardClawConfigRouterAppl,
       "cipCardClawConfigBroadcastEnable": cipCardClawConfigBroadcastEnable,
       "cipCardClawConfigRowStatus": cipCardClawConfigRowStatus,
       "cipCardClawDataXferStatsTable": cipCardClawDataXferStatsTable,
       "cipCardClawDataXferStatsEntry": cipCardClawDataXferStatsEntry,
       "cipCardClawDataXferStatsBlocksRead": cipCardClawDataXferStatsBlocksRead,
       "cipCardClawDataXferStatsBlocksWritten": cipCardClawDataXferStatsBlocksWritten,
       "cipCardClawDataXferStatsBytesRead": cipCardClawDataXferStatsBytesRead,
       "cipCardClawDataXferStatsHCBytesRead": cipCardClawDataXferStatsHCBytesRead,
       "cipCardClawDataXferStatsBytesWritten": cipCardClawDataXferStatsBytesWritten,
       "cipCardClawDataXferStatsHCBytesWritten": cipCardClawDataXferStatsHCBytesWritten,
       "cipCardClawDataXferStatsReadBlocksDropped": cipCardClawDataXferStatsReadBlocksDropped,
       "cipCardClawDataXferStatsWriteBlocksDropped": cipCardClawDataXferStatsWriteBlocksDropped,
       "cipCardClawDataXferStatsBufferGetRetryCount": cipCardClawDataXferStatsBufferGetRetryCount,
       "cipCardTraps": cipCardTraps,
       "cipCardLinkFailure": cipCardLinkFailure,
       "cipCardDtrBrdLinkFailure": cipCardDtrBrdLinkFailure,
       "cipCardApplicationTable": cipCardApplicationTable,
       "cipCardApplicationEntry": cipCardApplicationEntry,
       "cipCardApplicationNameIndex": cipCardApplicationNameIndex,
       "cipCardApplicationRevision": cipCardApplicationRevision,
       "cipCardApplicationCompileInfo": cipCardApplicationCompileInfo,
       "ciscoChannelMibConformance": ciscoChannelMibConformance,
       "ciscoChannelMibCompliances": ciscoChannelMibCompliances,
       "ciscoChannelMibCompliance": ciscoChannelMibCompliance,
       "ciscoChannelMibComplianceRev1": ciscoChannelMibComplianceRev1,
       "ciscoChannelMibComplianceRev2": ciscoChannelMibComplianceRev2,
       "ciscoChannelMibGroups": ciscoChannelMibGroups,
       "ciscoChannelGroup": ciscoChannelGroup,
       "ciscoChannelGroupRev1": ciscoChannelGroupRev1,
       "ciscoChannelGroupRev2": ciscoChannelGroupRev2,
       "ciscoChannelGroupRev3": ciscoChannelGroupRev3}
)
