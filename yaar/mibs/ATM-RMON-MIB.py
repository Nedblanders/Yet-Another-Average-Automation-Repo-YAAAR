# SNMP MIB module (ATM-RMON-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ATM-RMON-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:04:31 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(OwnerString,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "OwnerString",
    "ifIndex")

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
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

atmRmon = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 16)
)
if mibBuilder.loadTexts:
    atmRmon.setLastUpdated("9701240000Z")
if mibBuilder.loadTexts:
    atmRmon.setOrganization("IETF")
if mibBuilder.loadTexts:
    atmRmon.setContactInfo("Andy Bierman Cisco Systems, Inc. Phone: +1 408 527-3711 Email: abierman@cisco.com Keith McCloghrie Cisco Systems, Inc. Phone: +1 408 526-5260 Email: kzm@cisco.com")
if mibBuilder.loadTexts:
    atmRmon.setDescription("The MIB module for managing remote monitoring device implementations for ATM networks.")


# Types definitions


# TEXTUAL-CONVENTIONS



class ZeroBasedCounter32(TextualConvention, Gauge32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "This TC describes an object which counts events with the following semantics: objects of this type will be set to zero(0) on creation and will thereafter count appropriate events, wrapping back to zero(0) when the value 2^32 is reached. Provided that an application discovers the new object within the minimum time to wrap it can use the initial value as a delta since it last polled the table of which this object is part. It is important for a management station to be aware of this minimum time and the actual time between polls, and to discard data if the actual time is too long or there is no defined minimum time. Typically this TC is used in tables where the INDEX space is constantly changing and/or the TimeFilter mechanism is in use."


class LastCreateTime(TextualConvention, TimeTicks):
    status = "current"
    if mibBuilder.loadTexts:
        description = "This TC describes an object that stores the last time its entry was created. This can be used for polling applications to determine that an entry has been deleted and re-created between polls, causing an otherwise undetectable discontinuity in the data."


class AtmAddr(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(8, 8),
        ValueSizeConstraint(13, 13),
        ValueSizeConstraint(20, 20),
    )

    if mibBuilder.loadTexts:
        description = "The ATM address used by the network entity. The address types are: no address (0 octets), E.164 (8 octets), network prefix (13 octets), and NSAP (20 octets). Note: The E.164 address is encoded in BCD format."


class ServiceClass(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("cbrAndVbr", 1),
          ("abrAndUbr", 2))
    )

    if mibBuilder.loadTexts:
        description = "This TC describes an object that identifies the cell delivery class-of-service classification, associated with a particular statistics collection. In order to conserve agent resources, the classifications are limited to two enumerations which distinguish delay-guarantee. Statistics gathered on behalf on collections identified by the 'cbrAndVbr(1)' enumeration represent constant-bit-rate (CBR), real-time and non-real-time variable bit rate (VBR) traffic. Statistics gathered on behalf on collections identified by the 'abrAndUbr(2)' enumeration represent available-bit-rate (ABR) and unspecified-bit-rate (UBR) traffic."


class ResourcePriority(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("lowPriority", 1),
          ("normalPriority", 2),
          ("highPriority", 3))
    )

    if mibBuilder.loadTexts:
        description = "This TC describes an object which indicates the desired resource priority of the entire entry. Lower priorities indicate a lesser requirement to retain resources than higher priority values. A management station can use the resource priority to provide a probe with additional information for managing memory allocation. A probe is strongly encouraged, but not required, to honor all priority requests, all of the time. Objects declared with this TC should be contained within a conceptual control table entry. The indicated resource priority applies to the control entry, all internal data structures maintained on behalf of the control entry, and all external MIB data represented by the control entry. A probe should honor the priority requests in an implementation-dependent way. The data allocation granularity (i.e., shared data structures) may vary greatly for different implementations, so a particular implementation strategy is not mandated. However, the following guidelines are suggested for those agents which implement garbage-collection based on 'least-recently used' (LRU) or other criteria: In the event that the probe runs short of resources, and data entries are to be removed from particular tables to reclaim resources, then entries associated with lower ResourcePriority values should be deleted before entries associated with higher ResourcePriority values, regardless of the resource reclamation algorithm in use. In addition, entries associated with a higher AddressCollectScope value should be deleted before entries with a lower AddressCollectScope value. Note that the priority ordering of entries with the same ResourcePriority and addressCollectScope values is unspecified."


class AddressCollectScope(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("prefix", 1),
          ("prefixAndEsi", 2),
          ("entireAddr", 3))
    )

    if mibBuilder.loadTexts:
        description = "This TC describes an object which indicates the granularity of the addresses represented in associated ATM-RMON collections. Addresses gathered on behalf of collections identified by the 'prefix(1)' enumeration will be cleared to zero in bytes 13 through 20, for indexing and counting purposes. Addresses gathered on behalf of collections identified by the 'prefixAndEsi(2)' enumeration will be cleared to zero in byte 20, for indexing and counting purposes. Addresses gathered on behalf of collections identified by the 'entireAddr(3)' enumeration will be unmodified, for indexing and counting purposes."


class ConnectTime(TextualConvention, Gauge32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "This TC describes an object which indicates the sum of the elapsed times of all connections associated with a particular collection. This is a cumulative total and includes all connections which currently exist and all connections which have been released. Elapsed connection time begins when the call attempt is detected, and ends when the call is released. It is an implementation-specific matter whether call attempts which do not result in successful connections are represented in this total. Call duration is maintained in units of seconds, and are rounded to the nearest second when counted."


# MIB Managed Objects in the order of their OIDs

_AtmRmonMIBObjects_ObjectIdentity = ObjectIdentity
atmRmonMIBObjects = _AtmRmonMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1)
)
_PortSelect_ObjectIdentity = ObjectIdentity
portSelect = _PortSelect_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 1)
)
_PortSelGrpTable_Object = MibTable
portSelGrpTable = _PortSelGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 1, 1)
)
if mibBuilder.loadTexts:
    portSelGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    portSelGrpTable.setDescription("Controls the setup of port and ATM connection selection criteria used on behalf of any collection associated with entries in this table (e.g., atmHostTable). This table allows portSelTable entries with the same value of the portSelCollectGroup object to be grouped together to form port select groups. Note that an agent implementation may restrict the actual number of portSelGrp entries, due to resource limitations.")
_PortSelGrpEntry_Object = MibTableRow
portSelGrpEntry = _PortSelGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 1, 1, 1)
)
portSelGrpEntry.setIndexNames(
    (0, "ATM-RMON-MIB", "portSelGrpIndex"),
)
if mibBuilder.loadTexts:
    portSelGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    portSelGrpEntry.setDescription("A conceptual row in the portSelGrpTable. An example of the indexing of this entry is portSelGrpCreateTime.7 .")


class _PortSelGrpIndex_Type(Integer32):
    """Custom type portSelGrpIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_PortSelGrpIndex_Type.__name__ = "Integer32"
_PortSelGrpIndex_Object = MibTableColumn
portSelGrpIndex = _PortSelGrpIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 1, 1, 1, 1),
    _PortSelGrpIndex_Type()
)
portSelGrpIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    portSelGrpIndex.setStatus("current")
if mibBuilder.loadTexts:
    portSelGrpIndex.setDescription("An arbitrary and unique index for this portSelGrpEntry. If portSelGrpTable entries are recreated by the agent after a restart, then the portSelGrpIndex value must be retained across a restart as well.")


class _PortSelGrpDescr_Type(DisplayString):
    """Custom type portSelGrpDescr based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_PortSelGrpDescr_Type.__name__ = "DisplayString"
_PortSelGrpDescr_Object = MibTableColumn
portSelGrpDescr = _PortSelGrpDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 1, 1, 1, 2),
    _PortSelGrpDescr_Type()
)
portSelGrpDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    portSelGrpDescr.setStatus("current")
if mibBuilder.loadTexts:
    portSelGrpDescr.setDescription("An administratively-assigned descriptive label for this portSelGrp entry.")
_PortSelGrpCreateTime_Type = LastCreateTime
_PortSelGrpCreateTime_Object = MibTableColumn
portSelGrpCreateTime = _PortSelGrpCreateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 1, 1, 1, 3),
    _PortSelGrpCreateTime_Type()
)
portSelGrpCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portSelGrpCreateTime.setStatus("current")
if mibBuilder.loadTexts:
    portSelGrpCreateTime.setDescription("The value of sysUpTime when this portSelGrp entry was activated. This can be used by the management station to ensure that the table has not been deleted and recreated between polls.")
_PortSelGrpOwner_Type = OwnerString
_PortSelGrpOwner_Object = MibTableColumn
portSelGrpOwner = _PortSelGrpOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 1, 1, 1, 4),
    _PortSelGrpOwner_Type()
)
portSelGrpOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    portSelGrpOwner.setStatus("current")
if mibBuilder.loadTexts:
    portSelGrpOwner.setDescription("The entity that configured this entry and is therefore using the resources assigned to it.")
_PortSelGrpStatus_Type = RowStatus
_PortSelGrpStatus_Object = MibTableColumn
portSelGrpStatus = _PortSelGrpStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 1, 1, 1, 5),
    _PortSelGrpStatus_Type()
)
portSelGrpStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    portSelGrpStatus.setStatus("current")
if mibBuilder.loadTexts:
    portSelGrpStatus.setDescription("The status of this row. An entry may not exist in the active state unless all objects in the entry have an appropriate value. No objects are required to be written prior to the row being set to active(1). However, all portSelTable entries which are to be included in collections on behalf of this portSelectGroup, must be completely configured and activated before this object is set to active(1), since the associated instances of portSelStatus cannot be modified once this object has been set to active(1). If this object is not equal to active(1), all associated data collections shall be deleted (e.g., any associated collections in the atmStats, atmHostTable or atmMatrixSDTable). Note that associated portSelTable and any configured collection control entries (e.g., atmHostControlTable) are not deleted when this entry leaves the active state.")
_PortSelTable_Object = MibTable
portSelTable = _PortSelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 1, 2)
)
if mibBuilder.loadTexts:
    portSelTable.setStatus("current")
if mibBuilder.loadTexts:
    portSelTable.setDescription("Controls the setup of selection criteria for a single ATM port, used on behalf of any collections identified with the associated portSelectGroup (identified by its portSelGrpIndex value). This table identifies the collection characteristics for the ATM port indicated by the ifIndex value in the index. Note that an agent implementation may restrict the actual number of portSelTable entries, due to resource limitations.")
_PortSelEntry_Object = MibTableRow
portSelEntry = _PortSelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 1, 2, 1)
)
portSelEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    portSelEntry.setStatus("current")
if mibBuilder.loadTexts:
    portSelEntry.setDescription("A conceptual row in the portSelTable. Entries may only be created on behalf of ATM interfaces. That is, the ifType value associated with each ifIndex value must be equal to atm(37) or atmLogicalPort(80). An example of the indexing of this entry is portSelCreateTime.7 .")


class _PortSelCollectGroup_Type(Integer32):
    """Custom type portSelCollectGroup based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_PortSelCollectGroup_Type.__name__ = "Integer32"
_PortSelCollectGroup_Object = MibTableColumn
portSelCollectGroup = _PortSelCollectGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 1, 2, 1, 1),
    _PortSelCollectGroup_Type()
)
portSelCollectGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    portSelCollectGroup.setStatus("current")
if mibBuilder.loadTexts:
    portSelCollectGroup.setDescription("This object identifies the associated instance of portSelGrpIndex, which indicates the portSelectGroup to which this port is assigned. This object may not be modified if the associated instance of portSelStatus is equal to active(1).")
_PortSelCreateTime_Type = LastCreateTime
_PortSelCreateTime_Object = MibTableColumn
portSelCreateTime = _PortSelCreateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 1, 2, 1, 2),
    _PortSelCreateTime_Type()
)
portSelCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portSelCreateTime.setStatus("current")
if mibBuilder.loadTexts:
    portSelCreateTime.setDescription("The value of sysUpTime when this entry was activated. This can be used by the management station to ensure that the table has not been deleted and recreated between polls.")
_PortSelOwner_Type = OwnerString
_PortSelOwner_Object = MibTableColumn
portSelOwner = _PortSelOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 1, 2, 1, 3),
    _PortSelOwner_Type()
)
portSelOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    portSelOwner.setStatus("current")
if mibBuilder.loadTexts:
    portSelOwner.setDescription("The entity that configured this entry and is therefore using the resources assigned to it.")
_PortSelStatus_Type = RowStatus
_PortSelStatus_Object = MibTableColumn
portSelStatus = _PortSelStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 1, 2, 1, 4),
    _PortSelStatus_Type()
)
portSelStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    portSelStatus.setStatus("current")
if mibBuilder.loadTexts:
    portSelStatus.setDescription("The status of this row. An entry may not exist in the active state unless all objects in the entry have an appropriate value. Specifically, an appropriate value for the portSelCollectGroup object must be set before this object may be set to active(1). An agent may wish to allow portSelTable entries to exist which reference non-existent portSelGrpTable entries, in order to reduce row creation order dependencies. All portSelTable entries which are to be included in a particular collection (as indicated by the portSelCollectGroup object), should be completely configured and activated before the associated portSelGrpStatus object is set to active(1). Configuration of a portSelectGroup cannot be modified once collections on its behalf have been started. This object may not be modified if the associated portSelGroupStatus in in the active(1) state, indicated by a portSelGrpIndex value identical to the value of the portSelCollectGroup object in this entry.")
_AtmStats_ObjectIdentity = ObjectIdentity
atmStats = _AtmStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 2)
)
_AtmStatsControlTable_Object = MibTable
atmStatsControlTable = _AtmStatsControlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 2, 1)
)
if mibBuilder.loadTexts:
    atmStatsControlTable.setStatus("current")
if mibBuilder.loadTexts:
    atmStatsControlTable.setDescription("A list of ATM basic statistic collection table control entries. These entries will enable the collection of statistical totals for an entire portSelectGroup.")
_AtmStatsControlEntry_Object = MibTableRow
atmStatsControlEntry = _AtmStatsControlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 2, 1, 1)
)
atmStatsControlEntry.setIndexNames(
    (0, "ATM-RMON-MIB", "portSelGrpIndex"),
)
if mibBuilder.loadTexts:
    atmStatsControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmStatsControlEntry.setDescription("A conceptual row in the atmStatsControlTable. Entries in this table are identified and indexed by the portSelGrpIndex object. At most one atmStats collection is done per portSelectGroup. An example of the indexing of this entry is atmStatsDropEvents.1 .")
_AtmStatsControlDropEvents_Type = Counter32
_AtmStatsControlDropEvents_Object = MibTableColumn
atmStatsControlDropEvents = _AtmStatsControlDropEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 2, 1, 1, 1),
    _AtmStatsControlDropEvents_Type()
)
atmStatsControlDropEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmStatsControlDropEvents.setStatus("current")
if mibBuilder.loadTexts:
    atmStatsControlDropEvents.setDescription("The total number of events in which cells which should have been counted in the associated atmStatsEntry, but were dropped by the probe due to lack of resources. Note that this number is not necessarily the number of cells or calls dropped; it is just the number of times this condition has been detected.")
_AtmStatsControlOwner_Type = OwnerString
_AtmStatsControlOwner_Object = MibTableColumn
atmStatsControlOwner = _AtmStatsControlOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 2, 1, 1, 2),
    _AtmStatsControlOwner_Type()
)
atmStatsControlOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmStatsControlOwner.setStatus("current")
if mibBuilder.loadTexts:
    atmStatsControlOwner.setDescription("The entity that configured this entry and is therefore using the resources assigned to it.")
_AtmStatsControlStatus_Type = RowStatus
_AtmStatsControlStatus_Object = MibTableColumn
atmStatsControlStatus = _AtmStatsControlStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 2, 1, 1, 3),
    _AtmStatsControlStatus_Type()
)
atmStatsControlStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmStatsControlStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmStatsControlStatus.setDescription("The status of this atmStatsControlEntry. This control entry may be created and destroyed independently of the associated portSelGrpEntry, however its associated atmStatsTable can exist only when the portSelGrpEntry controlling this collection is active. If this object is not equal to active(1), all associated entries in the atmStatsTable shall be deleted.")
_AtmStatsTable_Object = MibTable
atmStatsTable = _AtmStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 2, 2)
)
if mibBuilder.loadTexts:
    atmStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    atmStatsTable.setDescription("A collection of statistical totals for all ATM addresses that have been discovered on behalf of the portSelectGroup associated with this entry.")
_AtmStatsEntry_Object = MibTableRow
atmStatsEntry = _AtmStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 2, 2, 1)
)
atmStatsEntry.setIndexNames(
    (0, "ATM-RMON-MIB", "portSelGrpIndex"),
    (0, "ATM-RMON-MIB", "atmStatsSClass"),
)
if mibBuilder.loadTexts:
    atmStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmStatsEntry.setDescription("A conceptual row in the atmStatsTable. The portSelGrpIndex value in the index identifies the portSelectGroup on whose behalf this entry was created. An example of the indexing of this entry is atmStatsCells.8.1")
_AtmStatsSClass_Type = ServiceClass
_AtmStatsSClass_Object = MibTableColumn
atmStatsSClass = _AtmStatsSClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 2, 2, 1, 1),
    _AtmStatsSClass_Type()
)
atmStatsSClass.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmStatsSClass.setStatus("current")
if mibBuilder.loadTexts:
    atmStatsSClass.setDescription("The quality of service classification for this entry. See the ServiceClass textual convention for details and specific class-of-service values.")
_AtmStatsCreateTime_Type = LastCreateTime
_AtmStatsCreateTime_Object = MibTableColumn
atmStatsCreateTime = _AtmStatsCreateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 2, 2, 1, 2),
    _AtmStatsCreateTime_Type()
)
atmStatsCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmStatsCreateTime.setStatus("current")
if mibBuilder.loadTexts:
    atmStatsCreateTime.setDescription("The value of sysUpTime when this entry was created. This can be used by the management station to ensure that the entry has not been deleted and recreated between polls.")
_AtmStatsCells_Type = Counter32
_AtmStatsCells_Object = MibTableColumn
atmStatsCells = _AtmStatsCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 2, 2, 1, 3),
    _AtmStatsCells_Type()
)
atmStatsCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmStatsCells.setStatus("current")
if mibBuilder.loadTexts:
    atmStatsCells.setDescription("The total number of error-free cells detected on all ATM connections on behalf of this portSelectGroup collection. Note that a particular cell may only cause this counter to increment once, even if multiple criteria is met for inclusion in this portSelectGroup.")
_AtmStatsCellsRollovers_Type = Counter32
_AtmStatsCellsRollovers_Object = MibTableColumn
atmStatsCellsRollovers = _AtmStatsCellsRollovers_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 2, 2, 1, 4),
    _AtmStatsCellsRollovers_Type()
)
atmStatsCellsRollovers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmStatsCellsRollovers.setStatus("current")
if mibBuilder.loadTexts:
    atmStatsCellsRollovers.setDescription("The number of times that the associated instance of the atmStatsCells object has transitioned from the value 2^^32-1 to zero.")
_AtmStatsHCCells_Type = Counter64
_AtmStatsHCCells_Object = MibTableColumn
atmStatsHCCells = _AtmStatsHCCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 2, 2, 1, 5),
    _AtmStatsHCCells_Type()
)
atmStatsHCCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmStatsHCCells.setStatus("current")
if mibBuilder.loadTexts:
    atmStatsHCCells.setDescription("The high capacity version of the atmStatsCells object.")
_AtmStatsNumCallAttempts_Type = Counter32
_AtmStatsNumCallAttempts_Object = MibTableColumn
atmStatsNumCallAttempts = _AtmStatsNumCallAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 2, 2, 1, 6),
    _AtmStatsNumCallAttempts_Type()
)
atmStatsNumCallAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmStatsNumCallAttempts.setStatus("current")
if mibBuilder.loadTexts:
    atmStatsNumCallAttempts.setDescription("The number of call attempts detected on all signalled ATM connections on behalf of this portSelectGroup collection. A probe should increment this counter each time a connection setup attempt (identified with this portSelectGroup) is detected. For point-to-multipoint connections, this counter is incremented once per counted connection, regardless of the number of leafs identified in the connection.")
_AtmStatsNumCalls_Type = Counter32
_AtmStatsNumCalls_Object = MibTableColumn
atmStatsNumCalls = _AtmStatsNumCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 2, 2, 1, 7),
    _AtmStatsNumCalls_Type()
)
atmStatsNumCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmStatsNumCalls.setStatus("current")
if mibBuilder.loadTexts:
    atmStatsNumCalls.setDescription("The number of successfully established calls detected on all signalled ATM connections on behalf of this portSelectGroup collection. Note that this value includes successfully established calls that are currently in progress. A probe should increment this counter each time a valid connection (identified with this portSelectGroup) is successfully established. For point-to-multipoint ATM connections, this counter is incremented once per counted connection, regardless of the number of leafs identified in the connection. Note that when a point-to-point connection setup enters on one port and leaves on another port in the same port select group, it is counted only once.")
_AtmStatsConnTime_Type = ConnectTime
_AtmStatsConnTime_Object = MibTableColumn
atmStatsConnTime = _AtmStatsConnTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 2, 2, 1, 8),
    _AtmStatsConnTime_Type()
)
atmStatsConnTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmStatsConnTime.setStatus("current")
if mibBuilder.loadTexts:
    atmStatsConnTime.setUnits("seconds")
if mibBuilder.loadTexts:
    atmStatsConnTime.setDescription("The elapsed time of all calls identified by the associated instance of the atmStatsNumCallAttempts object. Note that point-to-multipoint calls are counted only once, regardless of the number of leafs participating in the call.")
_AtmHost_ObjectIdentity = ObjectIdentity
atmHost = _AtmHost_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3)
)
_AtmHostControlTable_Object = MibTable
atmHostControlTable = _AtmHostControlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 1)
)
if mibBuilder.loadTexts:
    atmHostControlTable.setStatus("current")
if mibBuilder.loadTexts:
    atmHostControlTable.setDescription("A list of ATM host table control entries. These entries will enable the collection of ATM host information in the atmHostTable. Entries in the atmHostTable will be created on behalf of each entry in this table. A probe is required to support at most one atmHost collection per instance of an associated portSelectGroup, therefore the table is indexed by the portSelGrpIndex.")
_AtmHostControlEntry_Object = MibTableRow
atmHostControlEntry = _AtmHostControlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 1, 1)
)
atmHostControlEntry.setIndexNames(
    (0, "ATM-RMON-MIB", "portSelGrpIndex"),
)
if mibBuilder.loadTexts:
    atmHostControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmHostControlEntry.setDescription("A conceptual row in the atmHostControlTable. Entries in this table are identified and indexed by the portSelGrpIndex object. At most one atmHost collection is done per portSelectGroup. An example of the indexing of this entry is atmHostControlInserts.1")
_AtmHostControlInserts_Type = Counter32
_AtmHostControlInserts_Object = MibTableColumn
atmHostControlInserts = _AtmHostControlInserts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 1, 1, 1),
    _AtmHostControlInserts_Type()
)
atmHostControlInserts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmHostControlInserts.setStatus("current")
if mibBuilder.loadTexts:
    atmHostControlInserts.setDescription("The number of times an atmHost entry has been inserted into the atmHost table. If an entry is inserted, then deleted, and then inserted, this counter will be incremented by 2. To allow for efficient implementation strategies, agents may delay updating this object for short periods of time. For example, an implementation strategy may allow internal data structures to differ from those visible via SNMP for short periods of time. This counter may reflect the internal data structures for those short periods of time. Note that the table size can be determined by subtracting atmHostControlDeletes from atmHostControlInserts.")
_AtmHostControlDeletes_Type = Counter32
_AtmHostControlDeletes_Object = MibTableColumn
atmHostControlDeletes = _AtmHostControlDeletes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 1, 1, 2),
    _AtmHostControlDeletes_Type()
)
atmHostControlDeletes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmHostControlDeletes.setStatus("current")
if mibBuilder.loadTexts:
    atmHostControlDeletes.setDescription("The number of times an atmHost entry has been deleted from the atmHost table (for any reason). If an entry is deleted, then inserted, and then deleted, this counter will be incremented by 2. To allow for efficient implementation strategies, agents may delay updating this object for short periods of time. For example, an implementation strategy may allow internal data structures to differ from those visible via SNMP for short periods of time. This counter may reflect the internal data structures for those short periods of time. Note that the table size can be determined by subtracting atmHostControlDeletes from atmHostControlInserts.")


class _AtmHostControlMaxDesiredEntries_Type(Integer32):
    """Custom type atmHostControlMaxDesiredEntries based on Integer32"""
    defaultValue = -1


_AtmHostControlMaxDesiredEntries_Type.__name__ = "Integer32"
_AtmHostControlMaxDesiredEntries_Object = MibTableColumn
atmHostControlMaxDesiredEntries = _AtmHostControlMaxDesiredEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 1, 1, 3),
    _AtmHostControlMaxDesiredEntries_Type()
)
atmHostControlMaxDesiredEntries.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmHostControlMaxDesiredEntries.setStatus("current")
if mibBuilder.loadTexts:
    atmHostControlMaxDesiredEntries.setDescription("The maximum number of entries that are desired in the atmHostTable on behalf of this control entry. The probe will not create more than this number of associated entries in the table, but may choose to create fewer entries in this table for any reason including the lack of resources. If this value is set to -1, the probe may create any number of entries in this table. If the associated instance of atmHostControlStatus object is equal to active(1), this object may not be modified.")


class _AtmHostControlPriority_Type(ResourcePriority):
    """Custom type atmHostControlPriority based on ResourcePriority"""
    defaultValue = 2


_AtmHostControlPriority_Type.__name__ = "ResourcePriority"
_AtmHostControlPriority_Object = MibTableColumn
atmHostControlPriority = _AtmHostControlPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 1, 1, 4),
    _AtmHostControlPriority_Type()
)
atmHostControlPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmHostControlPriority.setStatus("current")
if mibBuilder.loadTexts:
    atmHostControlPriority.setDescription("The priority this collection should be given to retain resources, in the event the probe must reclaim some resources in order to add new entries to an existing atmHost collection or add new collections of other types. If the associated instance of atmHostControlStatus object is equal to active(1), this object may not be modified.")


class _AtmHostControlAddrCollectScope_Type(AddressCollectScope):
    """Custom type atmHostControlAddrCollectScope based on AddressCollectScope"""
    defaultValue = 2


_AtmHostControlAddrCollectScope_Type.__name__ = "AddressCollectScope"
_AtmHostControlAddrCollectScope_Object = MibTableColumn
atmHostControlAddrCollectScope = _AtmHostControlAddrCollectScope_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 1, 1, 5),
    _AtmHostControlAddrCollectScope_Type()
)
atmHostControlAddrCollectScope.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmHostControlAddrCollectScope.setStatus("current")
if mibBuilder.loadTexts:
    atmHostControlAddrCollectScope.setDescription("This object controls the granularity of address collection in atmHostTable entries created on behalf of this control entry, according to the rules specified by the AddressCollectScope textual convention. If the associated instance of atmHostControlStatus object is equal to active(1), this object may not be modified.")
_AtmHostControlDropEvents_Type = Counter32
_AtmHostControlDropEvents_Object = MibTableColumn
atmHostControlDropEvents = _AtmHostControlDropEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 1, 1, 6),
    _AtmHostControlDropEvents_Type()
)
atmHostControlDropEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmHostControlDropEvents.setStatus("current")
if mibBuilder.loadTexts:
    atmHostControlDropEvents.setDescription("The total number of events in which cells which should have been counted in the associated atmHostEntry, but were dropped by the probe due to lack of resources. Note that this number is not necessarily the number of cells or calls dropped; it is just the number of times this condition has been detected.")
_AtmHostControlOwner_Type = OwnerString
_AtmHostControlOwner_Object = MibTableColumn
atmHostControlOwner = _AtmHostControlOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 1, 1, 7),
    _AtmHostControlOwner_Type()
)
atmHostControlOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmHostControlOwner.setStatus("current")
if mibBuilder.loadTexts:
    atmHostControlOwner.setDescription("The entity that configured this entry and is therefore using the resources assigned to it.")
_AtmHostControlStatus_Type = RowStatus
_AtmHostControlStatus_Object = MibTableColumn
atmHostControlStatus = _AtmHostControlStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 1, 1, 8),
    _AtmHostControlStatus_Type()
)
atmHostControlStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmHostControlStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmHostControlStatus.setDescription("The status of this atmHostControlEntry. An entry may not exist in the active state unless all objects in the entry have an appropriate value. Specifically, appropriate values for the associated instances of atmHostControlMaxDesiredEntries, atmHostControlPriority, and atmHostControlAddrCollectScope must be set before this object may be set to active(1). This control entry may be created and destroyed independently of the associated portSelGrpEntry, however its associated atmHostTable can exist only when the portSelGrpEntry controlling this collection is active. If this object is not equal to active(1), all associated entries in the atmHostTable shall be deleted.")
_AtmHostTable_Object = MibTable
atmHostTable = _AtmHostTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 2)
)
if mibBuilder.loadTexts:
    atmHostTable.setStatus("current")
if mibBuilder.loadTexts:
    atmHostTable.setDescription("A collection of statistics for a particular ATM host address that has been discovered on behalf of the portSelectGroup associated with this entry. The probe will add to this table all addresses seen as the source or destination address in all calls, on all ports configured in the portSelGrpEntry controlling this collection.")
_AtmHostEntry_Object = MibTableRow
atmHostEntry = _AtmHostEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 2, 1)
)
atmHostEntry.setIndexNames(
    (0, "ATM-RMON-MIB", "portSelGrpIndex"),
    (0, "ATM-RMON-MIB", "atmHostAddress"),
    (0, "ATM-RMON-MIB", "atmHostSClass"),
)
if mibBuilder.loadTexts:
    atmHostEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmHostEntry.setDescription("A conceptual row in the atmHostTable. The portSelGrpIndex value in the index identifies the portSelectGroup on whose behalf this entry was created. An example of the indexing of this entry is atmHostInCells.4.20.<NSAP>.2")
_AtmHostAddress_Type = AtmAddr
_AtmHostAddress_Object = MibTableColumn
atmHostAddress = _AtmHostAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 2, 1, 1),
    _AtmHostAddress_Type()
)
atmHostAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmHostAddress.setStatus("current")
if mibBuilder.loadTexts:
    atmHostAddress.setDescription("The ATM address for this atmHostEntry. This is represented as an octet string with specific semantics and length as identified by the AtmAddr textual convention. Note that only 20 octet 'AtmAddr' addresses are collected in this table.")
_AtmHostSClass_Type = ServiceClass
_AtmHostSClass_Object = MibTableColumn
atmHostSClass = _AtmHostSClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 2, 1, 2),
    _AtmHostSClass_Type()
)
atmHostSClass.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmHostSClass.setStatus("current")
if mibBuilder.loadTexts:
    atmHostSClass.setDescription("The quality of service classification for this entry. See the ServiceClass textual convention for details and specific class-of-service values.")
_AtmHostCreateTime_Type = LastCreateTime
_AtmHostCreateTime_Object = MibTableColumn
atmHostCreateTime = _AtmHostCreateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 2, 1, 3),
    _AtmHostCreateTime_Type()
)
atmHostCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmHostCreateTime.setStatus("current")
if mibBuilder.loadTexts:
    atmHostCreateTime.setDescription("The value of sysUpTime when this entry was activated. This can be used by the management station to ensure that the entry has not been deleted and recreated between polls.")
_AtmHostInCells_Type = ZeroBasedCounter32
_AtmHostInCells_Object = MibTableColumn
atmHostInCells = _AtmHostInCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 2, 1, 4),
    _AtmHostInCells_Type()
)
atmHostInCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmHostInCells.setStatus("current")
if mibBuilder.loadTexts:
    atmHostInCells.setDescription("The number of error-free cells detected on ATM connections associated with this portSelectGroup, in which this ATM address was identified as the receiver address, or one of the leaf addresses on a point-to-multipoint ATM connection.")
_AtmHostInCellsRollovers_Type = ZeroBasedCounter32
_AtmHostInCellsRollovers_Object = MibTableColumn
atmHostInCellsRollovers = _AtmHostInCellsRollovers_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 2, 1, 5),
    _AtmHostInCellsRollovers_Type()
)
atmHostInCellsRollovers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmHostInCellsRollovers.setStatus("current")
if mibBuilder.loadTexts:
    atmHostInCellsRollovers.setDescription("The number of times that the associated instance of the atmHostInCells object has transitioned from the value 2^^32-1 to zero.")
_AtmHostInHCCells_Type = Counter64
_AtmHostInHCCells_Object = MibTableColumn
atmHostInHCCells = _AtmHostInHCCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 2, 1, 6),
    _AtmHostInHCCells_Type()
)
atmHostInHCCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmHostInHCCells.setStatus("current")
if mibBuilder.loadTexts:
    atmHostInHCCells.setDescription("The high capacity version of the atmHostInCells object.")
_AtmHostOutCells_Type = ZeroBasedCounter32
_AtmHostOutCells_Object = MibTableColumn
atmHostOutCells = _AtmHostOutCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 2, 1, 7),
    _AtmHostOutCells_Type()
)
atmHostOutCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmHostOutCells.setStatus("current")
if mibBuilder.loadTexts:
    atmHostOutCells.setDescription("The number of error-free cells detected on ATM connections associated with this portSelectGroup, in which this ATM address was identified as the sender address.")
_AtmHostOutCellsRollovers_Type = ZeroBasedCounter32
_AtmHostOutCellsRollovers_Object = MibTableColumn
atmHostOutCellsRollovers = _AtmHostOutCellsRollovers_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 2, 1, 8),
    _AtmHostOutCellsRollovers_Type()
)
atmHostOutCellsRollovers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmHostOutCellsRollovers.setStatus("current")
if mibBuilder.loadTexts:
    atmHostOutCellsRollovers.setDescription("The number of times that the associated instance of the atmHostOutCells object has transitioned from the value 2^^32-1 to zero.")
_AtmHostOutHCCells_Type = Counter64
_AtmHostOutHCCells_Object = MibTableColumn
atmHostOutHCCells = _AtmHostOutHCCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 2, 1, 9),
    _AtmHostOutHCCells_Type()
)
atmHostOutHCCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmHostOutHCCells.setStatus("current")
if mibBuilder.loadTexts:
    atmHostOutHCCells.setDescription("The high capacity version of the atmHostOutCells object.")
_AtmHostInNumCallAttempts_Type = ZeroBasedCounter32
_AtmHostInNumCallAttempts_Object = MibTableColumn
atmHostInNumCallAttempts = _AtmHostInNumCallAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 2, 1, 10),
    _AtmHostInNumCallAttempts_Type()
)
atmHostInNumCallAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmHostInNumCallAttempts.setStatus("current")
if mibBuilder.loadTexts:
    atmHostInNumCallAttempts.setDescription("The number of calls detected on ATM connections associated with this entry, in which the associated endpoint address was identified as the Called Party in an signalled ATM connection establishment attempt. Note that this value includes calls that are currently in progress. A probe should increment this counter each time a connection attempt is detected in which this ATM host is identified as the Called Party, or one of the leaf addresses for point-to-multipoint ATM connections.")
_AtmHostInNumCalls_Type = ZeroBasedCounter32
_AtmHostInNumCalls_Object = MibTableColumn
atmHostInNumCalls = _AtmHostInNumCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 2, 1, 11),
    _AtmHostInNumCalls_Type()
)
atmHostInNumCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmHostInNumCalls.setStatus("current")
if mibBuilder.loadTexts:
    atmHostInNumCalls.setDescription("The number of successfully established calls detected on ATM connections associated with this entry, in which the associated endpoint address was identified as the Called Party address. Note that this value includes calls that are currently in progress. A probe should increment this counter each time a connection is successfully established in which this ATM host is identified as the Called Party address, or one of the leaf addresses for point-to-multipoint ATM connections.")
_AtmHostOutNumCallAttempts_Type = ZeroBasedCounter32
_AtmHostOutNumCallAttempts_Object = MibTableColumn
atmHostOutNumCallAttempts = _AtmHostOutNumCallAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 2, 1, 12),
    _AtmHostOutNumCallAttempts_Type()
)
atmHostOutNumCallAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmHostOutNumCallAttempts.setStatus("current")
if mibBuilder.loadTexts:
    atmHostOutNumCallAttempts.setDescription("The number of calls detected on ATM connections associated with this entry, in which the associated endpoint address was identified as the Calling Party in an signalled ATM connection establishment attempt. Note that this value includes calls that are currently in progress. A probe should increment this counter each time a connection attempt is detected in which this ATM host is identified as the Calling Party. Note that for point-to-multipoint ATM connections, this counter is incremented only once per call, regardless of the number of leafs established at setup time or the number of leaf-initiated-join attempts since the call was established.")
_AtmHostOutNumCalls_Type = ZeroBasedCounter32
_AtmHostOutNumCalls_Object = MibTableColumn
atmHostOutNumCalls = _AtmHostOutNumCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 2, 1, 13),
    _AtmHostOutNumCalls_Type()
)
atmHostOutNumCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmHostOutNumCalls.setStatus("current")
if mibBuilder.loadTexts:
    atmHostOutNumCalls.setDescription("The number of successfully established calls detected on ATM connections associated with this entry, in which the associated endpoint address was identified as the Calling Party address. Note that this value includes calls that are currently in progress. A probe should increment this counter each time a connection is successfully established in which this ATM host is identified as the Calling Party address.")
_AtmHostInConnTime_Type = ConnectTime
_AtmHostInConnTime_Object = MibTableColumn
atmHostInConnTime = _AtmHostInConnTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 2, 1, 14),
    _AtmHostInConnTime_Type()
)
atmHostInConnTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmHostInConnTime.setStatus("current")
if mibBuilder.loadTexts:
    atmHostInConnTime.setUnits("seconds")
if mibBuilder.loadTexts:
    atmHostInConnTime.setDescription("The elapsed time of all calls identified by the associated instance of atmHostInNumCallAttempts.")
_AtmHostOutConnTime_Type = ConnectTime
_AtmHostOutConnTime_Object = MibTableColumn
atmHostOutConnTime = _AtmHostOutConnTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 3, 2, 1, 15),
    _AtmHostOutConnTime_Type()
)
atmHostOutConnTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmHostOutConnTime.setStatus("current")
if mibBuilder.loadTexts:
    atmHostOutConnTime.setUnits("seconds")
if mibBuilder.loadTexts:
    atmHostOutConnTime.setDescription("The elapsed time of all calls identified by the associated instance of atmHostOutNumCallAttempts.")
_AtmMatrix_ObjectIdentity = ObjectIdentity
atmMatrix = _AtmMatrix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4)
)
_AtmMatrixControlTable_Object = MibTable
atmMatrixControlTable = _AtmMatrixControlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 1)
)
if mibBuilder.loadTexts:
    atmMatrixControlTable.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixControlTable.setDescription("A list of ATM matrix table control entries. These entries will enable the collection of ATM matrix information in the atmMatrixSDTable and atmMatrixDSTable. A probe is required to support at most one atmMatrix collection per instance of an associated portSelectGroup, therefore the table is indexed by the portSelGrpIndex.")
_AtmMatrixControlEntry_Object = MibTableRow
atmMatrixControlEntry = _AtmMatrixControlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 1, 1)
)
atmMatrixControlEntry.setIndexNames(
    (0, "ATM-RMON-MIB", "portSelGrpIndex"),
)
if mibBuilder.loadTexts:
    atmMatrixControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixControlEntry.setDescription("A conceptual row in the atmMatrixControlTable. An example of the indexing of this entry is atmMatrixControlInserts.1")
_AtmMatrixControlInserts_Type = Counter32
_AtmMatrixControlInserts_Object = MibTableColumn
atmMatrixControlInserts = _AtmMatrixControlInserts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 1, 1, 1),
    _AtmMatrixControlInserts_Type()
)
atmMatrixControlInserts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixControlInserts.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixControlInserts.setDescription("The number of times an atmMatrix entry has been inserted into the atmMatrix table. If an entry is inserted, then deleted, and then inserted, this counter will be incremented by 2. The addition of a conversation into both the atmMatrixSDTable and atmMatrixDSTable shall be counted as two insertions (even though every addition into one table must be accompanied by an insertion into the other). To allow for efficient implementation strategies, agents may delay updating this object for short periods of time. For example, an implementation strategy may allow internal data structures to differ from those visible via SNMP for short periods of time. This counter may reflect the internal data structures for those short periods of time. Note that the table size can be determined by subtracting atmMatrixControlDeletes from atmMatrixControlInserts, and dividing the result by two.")
_AtmMatrixControlDeletes_Type = Counter32
_AtmMatrixControlDeletes_Object = MibTableColumn
atmMatrixControlDeletes = _AtmMatrixControlDeletes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 1, 1, 2),
    _AtmMatrixControlDeletes_Type()
)
atmMatrixControlDeletes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixControlDeletes.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixControlDeletes.setDescription("The number of times an atmMatrix entry has been deleted from the atmMatrix table (for any reason). If an entry is deleted, then inserted, and then deleted, this counter will be incremented by 2. The deletion of a conversation from both the atmMatrixSDTable and atmMatrixDSTable shall be counted as two deletions (even though every deletion from one table must be accompanied by a deletion from the other). To allow for efficient implementation strategies, agents may delay updating this object for short periods of time. For example, an implementation strategy may allow internal data structures to differ from those visible via SNMP for short periods of time. This counter may reflect the internal data structures for those short periods of time. Note that the table size can be determined by subtracting atmMatrixControlDeletes from atmMatrixControlInserts, and dividing the result by two.")


class _AtmMatrixControlMaxDesiredEntries_Type(Integer32):
    """Custom type atmMatrixControlMaxDesiredEntries based on Integer32"""
    defaultValue = -1


_AtmMatrixControlMaxDesiredEntries_Type.__name__ = "Integer32"
_AtmMatrixControlMaxDesiredEntries_Object = MibTableColumn
atmMatrixControlMaxDesiredEntries = _AtmMatrixControlMaxDesiredEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 1, 1, 3),
    _AtmMatrixControlMaxDesiredEntries_Type()
)
atmMatrixControlMaxDesiredEntries.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmMatrixControlMaxDesiredEntries.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixControlMaxDesiredEntries.setDescription("The maximum number of entries that are desired in the atmMatrixTable on behalf of this control entry. The probe will not create more than this number of associated entries in the table, but may choose to create fewer entries in this table for any reason including the lack of resources. If this value is set to -1, the probe may create any number of entries in this table. If the associated instance of atmMatrixControlStatus object is equal to active(1), this object may not be modified.")


class _AtmMatrixControlPriority_Type(ResourcePriority):
    """Custom type atmMatrixControlPriority based on ResourcePriority"""
    defaultValue = 2


_AtmMatrixControlPriority_Type.__name__ = "ResourcePriority"
_AtmMatrixControlPriority_Object = MibTableColumn
atmMatrixControlPriority = _AtmMatrixControlPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 1, 1, 4),
    _AtmMatrixControlPriority_Type()
)
atmMatrixControlPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmMatrixControlPriority.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixControlPriority.setDescription("The priority this collection should be given to retain resources, in the event the probe must reclaim some resources in order to add new entries to an existing atmMatrix collection or add new collections of other types. If the associated instance of atmMatrixControlStatus object is equal to active(1), this object may not be modified.")


class _AtmMatrixControlAddrCollectScope_Type(AddressCollectScope):
    """Custom type atmMatrixControlAddrCollectScope based on AddressCollectScope"""
    defaultValue = 2


_AtmMatrixControlAddrCollectScope_Type.__name__ = "AddressCollectScope"
_AtmMatrixControlAddrCollectScope_Object = MibTableColumn
atmMatrixControlAddrCollectScope = _AtmMatrixControlAddrCollectScope_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 1, 1, 5),
    _AtmMatrixControlAddrCollectScope_Type()
)
atmMatrixControlAddrCollectScope.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmMatrixControlAddrCollectScope.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixControlAddrCollectScope.setDescription("This object controls the granularity of address collection in atmMatrixSDTable and atmMatrixDSTable entries created on behalf of this control entry, according to the rules specified by the AddressCollectScope textual convention. If the associated instance of atmMatrixControlStatus object is equal to active(1), this object may not be modified.")
_AtmMatrixControlDropEvents_Type = Counter32
_AtmMatrixControlDropEvents_Object = MibTableColumn
atmMatrixControlDropEvents = _AtmMatrixControlDropEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 1, 1, 6),
    _AtmMatrixControlDropEvents_Type()
)
atmMatrixControlDropEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixControlDropEvents.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixControlDropEvents.setDescription("The total number of events in which cells which should have been counted in the associated atmMatrixSDEntry and atmMatrixDSEntry, but were dropped by the probe due to lack of resources. Note that this number is not necessarily the number of cells or calls dropped; it is just the number of times this condition has been detected.")
_AtmMatrixControlOwner_Type = OwnerString
_AtmMatrixControlOwner_Object = MibTableColumn
atmMatrixControlOwner = _AtmMatrixControlOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 1, 1, 7),
    _AtmMatrixControlOwner_Type()
)
atmMatrixControlOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmMatrixControlOwner.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixControlOwner.setDescription("The entity that configured this entry and is therefore using the resources assigned to it.")
_AtmMatrixControlStatus_Type = RowStatus
_AtmMatrixControlStatus_Object = MibTableColumn
atmMatrixControlStatus = _AtmMatrixControlStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 1, 1, 8),
    _AtmMatrixControlStatus_Type()
)
atmMatrixControlStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmMatrixControlStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixControlStatus.setDescription("The status of this atmMatrixControlEntry. An entry may not exist in the active state unless all objects in the entry have an appropriate value. Specifically, the associated instances of atmMatrixControlMaxDesiredEntries, atmMatrixControlPriority, and atmMatrixControlAddrCollectScope objects must be set to appropriate values before this object may be set to active(1). This control entry may be created and destroyed independently of the associated portSelGrpEntry, however its associated atmMatrixSDTable and atmMatrixDSTable can exist only when the portSelGrpEntry controlling this collection is active. If this object is not equal to active(1), all associated entries in the atmMatrixSDTable and atmMatrixDSTable shall be deleted.")
_AtmMatrixSDTable_Object = MibTable
atmMatrixSDTable = _AtmMatrixSDTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 2)
)
if mibBuilder.loadTexts:
    atmMatrixSDTable.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixSDTable.setDescription("A collection of statistics for conversations between particular ATM endpoint addresses that have been discovered on behalf of the portSelectGroup associated with this entry. The probe will add a new entry to this table for all conversations (connections) between distinct source and destination address pairs, detected in all calls, on all ports configured in the portSelGrpEntry controlling this collection. Further, this table will only contain entries that have a corresponding entry in the atmMatrixDSTable with the same source address and destination address.")
_AtmMatrixSDEntry_Object = MibTableRow
atmMatrixSDEntry = _AtmMatrixSDEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 2, 1)
)
atmMatrixSDEntry.setIndexNames(
    (0, "ATM-RMON-MIB", "portSelGrpIndex"),
    (0, "ATM-RMON-MIB", "atmMatrixSDSrcAddress"),
    (0, "ATM-RMON-MIB", "atmMatrixSDDstAddress"),
    (0, "ATM-RMON-MIB", "atmMatrixSDSClass"),
)
if mibBuilder.loadTexts:
    atmMatrixSDEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixSDEntry.setDescription("A conceptual row in the atmMatrixSDTable. The portSelGrpIndex value in the index identifies the portSelectGroup on whose behalf this entry was created. An example of the indexing of this entry is atmMatrixSDCells.1.20.<NSAP>.20.<NSAP>.2")
_AtmMatrixSDSrcAddress_Type = AtmAddr
_AtmMatrixSDSrcAddress_Object = MibTableColumn
atmMatrixSDSrcAddress = _AtmMatrixSDSrcAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 2, 1, 1),
    _AtmMatrixSDSrcAddress_Type()
)
atmMatrixSDSrcAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmMatrixSDSrcAddress.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixSDSrcAddress.setDescription("The transmitting endpoint ATM address for this atmMatrixSDEntry. This is represented as an octet string with specific semantics and length as identified by the AtmAddr textual convention. Note that only 20 octet 'AtmAddr' addresses are collected in this table.")
_AtmMatrixSDDstAddress_Type = AtmAddr
_AtmMatrixSDDstAddress_Object = MibTableColumn
atmMatrixSDDstAddress = _AtmMatrixSDDstAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 2, 1, 2),
    _AtmMatrixSDDstAddress_Type()
)
atmMatrixSDDstAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmMatrixSDDstAddress.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixSDDstAddress.setDescription("The destination endpoint ATM address for this atmMatrixSDEntry. This is represented as an octet string with specific semantics and length as identified by the AtmAddr textual convention. Note that only 20 octet 'AtmAddr' addresses are collected in this table.")
_AtmMatrixSDSClass_Type = ServiceClass
_AtmMatrixSDSClass_Object = MibTableColumn
atmMatrixSDSClass = _AtmMatrixSDSClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 2, 1, 3),
    _AtmMatrixSDSClass_Type()
)
atmMatrixSDSClass.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmMatrixSDSClass.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixSDSClass.setDescription("The quality of service classification for this entry. See the ServiceClass textual convention for details and specific class-of-service values.")
_AtmMatrixSDCreateTime_Type = LastCreateTime
_AtmMatrixSDCreateTime_Object = MibTableColumn
atmMatrixSDCreateTime = _AtmMatrixSDCreateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 2, 1, 4),
    _AtmMatrixSDCreateTime_Type()
)
atmMatrixSDCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixSDCreateTime.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixSDCreateTime.setDescription("The value of sysUpTime when this entry was activated. This can be used by the management station to ensure that the entry has not been deleted and recreated between polls.")
_AtmMatrixSDCells_Type = ZeroBasedCounter32
_AtmMatrixSDCells_Object = MibTableColumn
atmMatrixSDCells = _AtmMatrixSDCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 2, 1, 5),
    _AtmMatrixSDCells_Type()
)
atmMatrixSDCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixSDCells.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixSDCells.setDescription("The number of error-free cells detected on connections in which these ATM addresses were identified as the transmitting and receiving endpoint addresses. Note that for point-to-multipoint connections, an entry is created for each root-to-leaf address-pair that exists, and each cell sent from the root on a point-to-multipoint ATM connection is counted once in each distinct matrix entry.")
_AtmMatrixSDCellsRollovers_Type = ZeroBasedCounter32
_AtmMatrixSDCellsRollovers_Object = MibTableColumn
atmMatrixSDCellsRollovers = _AtmMatrixSDCellsRollovers_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 2, 1, 6),
    _AtmMatrixSDCellsRollovers_Type()
)
atmMatrixSDCellsRollovers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixSDCellsRollovers.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixSDCellsRollovers.setDescription("The number of times that the associated instance of the atmMatrixSDCells object has transitioned from the value 2^^32-1 to zero.")
_AtmMatrixSDHCCells_Type = Counter64
_AtmMatrixSDHCCells_Object = MibTableColumn
atmMatrixSDHCCells = _AtmMatrixSDHCCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 2, 1, 7),
    _AtmMatrixSDHCCells_Type()
)
atmMatrixSDHCCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixSDHCCells.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixSDHCCells.setDescription("The high capacity version of the atmMatrixSDCells object.")
_AtmMatrixSDNumCallAttempts_Type = ZeroBasedCounter32
_AtmMatrixSDNumCallAttempts_Object = MibTableColumn
atmMatrixSDNumCallAttempts = _AtmMatrixSDNumCallAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 2, 1, 8),
    _AtmMatrixSDNumCallAttempts_Type()
)
atmMatrixSDNumCallAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixSDNumCallAttempts.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixSDNumCallAttempts.setDescription("The number of SVC call setup attempts detected on ATM connections within the specified portSelectGroup, in which the indicated atmMatrixSDSrcAddress endpoint address was identified as the Calling Party and the indicated atmMatrixSDDstAddress was identified as the Called Party. Note that this value includes calls that are currently in progress. A probe should increment this counter each time a connection attempt is detected in which these ATM addresses are identified as the calling and called parties.")
_AtmMatrixSDNumCalls_Type = ZeroBasedCounter32
_AtmMatrixSDNumCalls_Object = MibTableColumn
atmMatrixSDNumCalls = _AtmMatrixSDNumCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 2, 1, 9),
    _AtmMatrixSDNumCalls_Type()
)
atmMatrixSDNumCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixSDNumCalls.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixSDNumCalls.setDescription("The number of successful SVC call setups detected on ATM connections within the specified portSelectGroup, in which the indicated atmMatrixSDSrcAddress endpoint address was identified as the Calling Party and the indicated atmMatrixSDDstAddress was identified as the Called Party. Note that this value includes calls that are currently in progress. A probe should increment this counter each time a valid connection is established in which these ATM addresses are identified as the calling and called parties.")
_AtmMatrixSDConnTime_Type = ConnectTime
_AtmMatrixSDConnTime_Object = MibTableColumn
atmMatrixSDConnTime = _AtmMatrixSDConnTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 2, 1, 10),
    _AtmMatrixSDConnTime_Type()
)
atmMatrixSDConnTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixSDConnTime.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixSDConnTime.setUnits("seconds")
if mibBuilder.loadTexts:
    atmMatrixSDConnTime.setDescription("The elapsed time of all calls identified by the associated instance of atmMatrixSDNumCallAttempts.")
_AtmMatrixDSTable_Object = MibTable
atmMatrixDSTable = _AtmMatrixDSTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 3)
)
if mibBuilder.loadTexts:
    atmMatrixDSTable.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixDSTable.setDescription("A collection of statistics for conversations between particular ATM endpoint addresses that have been discovered on behalf of the portSelectGroup associated with this entry. The probe will add a new entry to this table for all conversations (connections) between distinct source and destination address pairs, detected in all cells identified by the associated portSelGrpEntry criteria. Further, this table will only contain entries that have a corresponding entry in the atmMatrixSDTable with the same source address and destination address.")
_AtmMatrixDSEntry_Object = MibTableRow
atmMatrixDSEntry = _AtmMatrixDSEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 3, 1)
)
atmMatrixDSEntry.setIndexNames(
    (0, "ATM-RMON-MIB", "portSelGrpIndex"),
    (0, "ATM-RMON-MIB", "atmMatrixDSDstAddress"),
    (0, "ATM-RMON-MIB", "atmMatrixDSSrcAddress"),
    (0, "ATM-RMON-MIB", "atmMatrixDSSClass"),
)
if mibBuilder.loadTexts:
    atmMatrixDSEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixDSEntry.setDescription("A conceptual row in the atmMatrixDSTable. The portSelGrpIndex value in the index identifies the portSelectGroup on whose behalf this entry was created. An example of the indexing of this entry is atmMatrixDSCells.1.20.<NSAP>.20.<NSAP>.2")
_AtmMatrixDSSrcAddress_Type = AtmAddr
_AtmMatrixDSSrcAddress_Object = MibTableColumn
atmMatrixDSSrcAddress = _AtmMatrixDSSrcAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 3, 1, 1),
    _AtmMatrixDSSrcAddress_Type()
)
atmMatrixDSSrcAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmMatrixDSSrcAddress.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixDSSrcAddress.setDescription("The transmitting endpoint ATM address for this atmMatrixDSEntry. This is represented as an octet string with specific semantics and length as identified by the AtmAddr textual convention. Note that only 20 octet 'AtmAddr' addresses are collected in this table.")
_AtmMatrixDSDstAddress_Type = AtmAddr
_AtmMatrixDSDstAddress_Object = MibTableColumn
atmMatrixDSDstAddress = _AtmMatrixDSDstAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 3, 1, 2),
    _AtmMatrixDSDstAddress_Type()
)
atmMatrixDSDstAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmMatrixDSDstAddress.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixDSDstAddress.setDescription("The destination endpoint ATM address for this atmMatrixDSEntry. This is represented as an octet string with specific semantics and length as identified by the AtmAddr textual convention. Note that only 20 octet 'AtmAddr' addresses are collected in this table.")
_AtmMatrixDSSClass_Type = ServiceClass
_AtmMatrixDSSClass_Object = MibTableColumn
atmMatrixDSSClass = _AtmMatrixDSSClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 3, 1, 3),
    _AtmMatrixDSSClass_Type()
)
atmMatrixDSSClass.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmMatrixDSSClass.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixDSSClass.setDescription("The quality of service classification for this entry. See the ServiceClass textual convention for details and specific class-of-service values.")
_AtmMatrixDSCreateTime_Type = LastCreateTime
_AtmMatrixDSCreateTime_Object = MibTableColumn
atmMatrixDSCreateTime = _AtmMatrixDSCreateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 3, 1, 4),
    _AtmMatrixDSCreateTime_Type()
)
atmMatrixDSCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixDSCreateTime.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixDSCreateTime.setDescription("The value of sysUpTime when this entry was activated. This can be used by the management station to ensure that the entry has not been deleted and recreated between polls.")
_AtmMatrixDSCells_Type = ZeroBasedCounter32
_AtmMatrixDSCells_Object = MibTableColumn
atmMatrixDSCells = _AtmMatrixDSCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 3, 1, 5),
    _AtmMatrixDSCells_Type()
)
atmMatrixDSCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixDSCells.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixDSCells.setDescription("The number of error-free cells detected on ATM connections in which these ATM addresses were identified as the transmitting and receiving endpoint addresses. Note that for point-to-multipoint connections, an entry is created for each root-to-leaf address-pair that exists, and each cell sent from the root on a point-to-multipoint ATM connection is counted once in each distinct matrix entry.")
_AtmMatrixDSCellsRollovers_Type = ZeroBasedCounter32
_AtmMatrixDSCellsRollovers_Object = MibTableColumn
atmMatrixDSCellsRollovers = _AtmMatrixDSCellsRollovers_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 3, 1, 6),
    _AtmMatrixDSCellsRollovers_Type()
)
atmMatrixDSCellsRollovers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixDSCellsRollovers.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixDSCellsRollovers.setDescription("The number of times that the associated instance of the atmMatrixDSCells object has transitioned from the value 2^^32-1 to zero.")
_AtmMatrixDSHCCells_Type = Counter64
_AtmMatrixDSHCCells_Object = MibTableColumn
atmMatrixDSHCCells = _AtmMatrixDSHCCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 3, 1, 7),
    _AtmMatrixDSHCCells_Type()
)
atmMatrixDSHCCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixDSHCCells.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixDSHCCells.setDescription("The high capacity version of the atmMatrixDSCells object.")
_AtmMatrixDSNumCallAttempts_Type = ZeroBasedCounter32
_AtmMatrixDSNumCallAttempts_Object = MibTableColumn
atmMatrixDSNumCallAttempts = _AtmMatrixDSNumCallAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 3, 1, 8),
    _AtmMatrixDSNumCallAttempts_Type()
)
atmMatrixDSNumCallAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixDSNumCallAttempts.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixDSNumCallAttempts.setDescription("The number of SVC call setup attempts detected on ATM connections within the specified portSelectGroup, in which the indicated atmMatrixDSSrcAddress endpoint address was identified as the Calling Party and the indicated atmMatrixDSDstAddress was identified as the Called Party. Note that this value includes calls that are currently in progress. A probe should increment this counter each time a connection attempt is detected in which these ATM addresses are identified as the calling and called parties.")
_AtmMatrixDSNumCalls_Type = ZeroBasedCounter32
_AtmMatrixDSNumCalls_Object = MibTableColumn
atmMatrixDSNumCalls = _AtmMatrixDSNumCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 3, 1, 9),
    _AtmMatrixDSNumCalls_Type()
)
atmMatrixDSNumCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixDSNumCalls.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixDSNumCalls.setDescription("The number of successful SVC call setups detected on ATM connections within the specified portSelectGroup, in which the indicated atmMatrixDSSrcAddress endpoint address was identified as the Calling Party and the indicated atmMatrixDSDstAddress was identified as the Called Party. Note that this value includes calls that are currently in progress. A probe should increment this counter each time a valid connection is established in which these ATM addresses are identified as the calling and called parties.")
_AtmMatrixDSConnTime_Type = ConnectTime
_AtmMatrixDSConnTime_Object = MibTableColumn
atmMatrixDSConnTime = _AtmMatrixDSConnTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 3, 1, 10),
    _AtmMatrixDSConnTime_Type()
)
atmMatrixDSConnTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixDSConnTime.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixDSConnTime.setUnits("seconds")
if mibBuilder.loadTexts:
    atmMatrixDSConnTime.setDescription("The elapsed time of all calls identified by the associated instance of atmMatrixDSNumCallAttempts.")
_AtmMatrixTopNControlTable_Object = MibTable
atmMatrixTopNControlTable = _AtmMatrixTopNControlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 4)
)
if mibBuilder.loadTexts:
    atmMatrixTopNControlTable.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNControlTable.setDescription("A set of parameters that control the creation of a report of the top N matrix entries according to a selected metric.")
_AtmMatrixTopNControlEntry_Object = MibTableRow
atmMatrixTopNControlEntry = _AtmMatrixTopNControlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 4, 1)
)
atmMatrixTopNControlEntry.setIndexNames(
    (0, "ATM-RMON-MIB", "portSelGrpIndex"),
    (0, "ATM-RMON-MIB", "atmMatrixTopNControlIndex"),
)
if mibBuilder.loadTexts:
    atmMatrixTopNControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNControlEntry.setDescription("A conceptual row in the atmMatrixTopNControlTable. An example of the indexing of this table is atmMatrixTopNControlDuration.3.1")


class _AtmMatrixTopNControlIndex_Type(Integer32):
    """Custom type atmMatrixTopNControlIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_AtmMatrixTopNControlIndex_Type.__name__ = "Integer32"
_AtmMatrixTopNControlIndex_Object = MibTableColumn
atmMatrixTopNControlIndex = _AtmMatrixTopNControlIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 4, 1, 1),
    _AtmMatrixTopNControlIndex_Type()
)
atmMatrixTopNControlIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmMatrixTopNControlIndex.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNControlIndex.setDescription("An index that is used to uniquely identify an entry in the atmMatrixTopNControlTable. Each such entry defines one top N report prepared on behalf of one atmMatrix entry, which must exist before this entry may be created.")


class _AtmMatrixTopNControlRateBase_Type(Integer32):
    """Custom type atmMatrixTopNControlRateBase based on Integer32"""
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
        *(("atmMatrixTopNCells", 1),
          ("atmMatrixTopNNumCallAttempts", 2),
          ("atmMatrixTopNNumCalls", 3),
          ("atmMatrixTopNConnTime", 4))
    )


_AtmMatrixTopNControlRateBase_Type.__name__ = "Integer32"
_AtmMatrixTopNControlRateBase_Object = MibTableColumn
atmMatrixTopNControlRateBase = _AtmMatrixTopNControlRateBase_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 4, 1, 2),
    _AtmMatrixTopNControlRateBase_Type()
)
atmMatrixTopNControlRateBase.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmMatrixTopNControlRateBase.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNControlRateBase.setDescription("The variable for each atmMatrix entry that the atmMatrixTopNEntries are sorted by. This object may not be modified if the associated atmMatrixTopNControlStatus object is equal to active(1).")
_AtmMatrixTopNControlSClass_Type = ServiceClass
_AtmMatrixTopNControlSClass_Object = MibTableColumn
atmMatrixTopNControlSClass = _AtmMatrixTopNControlSClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 4, 1, 3),
    _AtmMatrixTopNControlSClass_Type()
)
atmMatrixTopNControlSClass.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmMatrixTopNControlSClass.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNControlSClass.setDescription("The service class for which this topN control entry is collecting information in associated atmMatrixTopN reports. This object may not be modified if the associated atmMatrixTopNControlStatus object is equal to active(1).")


class _AtmMatrixTopNControlTimeRemaining_Type(Integer32):
    """Custom type atmMatrixTopNControlTimeRemaining based on Integer32"""
    defaultValue = 1800


_AtmMatrixTopNControlTimeRemaining_Type.__name__ = "Integer32"
_AtmMatrixTopNControlTimeRemaining_Object = MibTableColumn
atmMatrixTopNControlTimeRemaining = _AtmMatrixTopNControlTimeRemaining_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 4, 1, 4),
    _AtmMatrixTopNControlTimeRemaining_Type()
)
atmMatrixTopNControlTimeRemaining.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmMatrixTopNControlTimeRemaining.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNControlTimeRemaining.setDescription("The number of seconds left in the report currently being collected. When this object is modified by the management station, a new collection is started, possibly aborting a currently running report. The new value is used as the requested duration of this report, and is immediately loaded into the associated atmMatrixTopNControlDuration object. When the report finishes, the probe will automatically start another collection with the same initial value of atmMatrixTopNControlTimeRemaining. Thus the management station may simply read the resulting reports repeatedly, checking the startTime and duration each time to ensure that a report was not missed or that the report parameters were not changed. While the value of this object is non-zero, it decrements by one per second until it reaches zero. At the time that this object decrements to zero, the report is made accessible in the atmMatrixTopNTable, overwriting any report that may be there. When this object is modified by the management station, any associated entries in the atmMatrixTopNTable shall be deleted.")
_AtmMatrixTopNControlGeneratedReports_Type = Counter32
_AtmMatrixTopNControlGeneratedReports_Object = MibTableColumn
atmMatrixTopNControlGeneratedReports = _AtmMatrixTopNControlGeneratedReports_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 4, 1, 5),
    _AtmMatrixTopNControlGeneratedReports_Type()
)
atmMatrixTopNControlGeneratedReports.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixTopNControlGeneratedReports.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNControlGeneratedReports.setDescription("The number of reports that have been generated by this entry.")
_AtmMatrixTopNControlDuration_Type = Integer32
_AtmMatrixTopNControlDuration_Object = MibTableColumn
atmMatrixTopNControlDuration = _AtmMatrixTopNControlDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 4, 1, 6),
    _AtmMatrixTopNControlDuration_Type()
)
atmMatrixTopNControlDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixTopNControlDuration.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNControlDuration.setDescription("The number of seconds that this report has collected during the last sampling interval. When the associated atmMatrixTopNControlTimeRemaining object is set, this object shall be set by the probe to the same value and shall not be modified until the next time the atmMatrixTopNControlTimeRemaining is set. This value shall be zero if no reports have been requested for this atmMatrixTopNControlEntry.")


class _AtmMatrixTopNControlRequestedSize_Type(Integer32):
    """Custom type atmMatrixTopNControlRequestedSize based on Integer32"""
    defaultValue = 150


_AtmMatrixTopNControlRequestedSize_Type.__name__ = "Integer32"
_AtmMatrixTopNControlRequestedSize_Object = MibTableColumn
atmMatrixTopNControlRequestedSize = _AtmMatrixTopNControlRequestedSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 4, 1, 7),
    _AtmMatrixTopNControlRequestedSize_Type()
)
atmMatrixTopNControlRequestedSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmMatrixTopNControlRequestedSize.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNControlRequestedSize.setDescription("The maximum number of host entries requested for this report. When this object is created or modified, the probe should set atmMatrixTopNControlGrantedSize as closely to this object as is possible for the particular probe implementation and available resources.")
_AtmMatrixTopNControlGrantedSize_Type = Integer32
_AtmMatrixTopNControlGrantedSize_Object = MibTableColumn
atmMatrixTopNControlGrantedSize = _AtmMatrixTopNControlGrantedSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 4, 1, 8),
    _AtmMatrixTopNControlGrantedSize_Type()
)
atmMatrixTopNControlGrantedSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixTopNControlGrantedSize.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNControlGrantedSize.setDescription("The maximum number of host entries in this report. When the associated atmMatrixTopNControlRequestedSize object is created or modified, the probe should set this object as closely to the requested value as is possible for the particular implementation and available resources. The probe must not lower this value except as a result of a set to the associated atmMatrixTopNControlRequestedSize object. For example, if the value of atmMatrixTopNControlRateBase is equal to atmMatrixTopNCells(1), when the next topN report is generated, host entries with the highest value of atmMatrixSDCells shall be placed in this table in decreasing order of this rate until there is no more room or until there are no more matrix entries. Each atmMatrixSDCells value is copied to the associated atmMatrixTopNRate object. It is an implementation-specific matter how entries with the same value are sorted. It is also an implementation- specific matter as to whether or not zero-valued entries are available.")
_AtmMatrixTopNControlStartTime_Type = TimeStamp
_AtmMatrixTopNControlStartTime_Object = MibTableColumn
atmMatrixTopNControlStartTime = _AtmMatrixTopNControlStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 4, 1, 9),
    _AtmMatrixTopNControlStartTime_Type()
)
atmMatrixTopNControlStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixTopNControlStartTime.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNControlStartTime.setDescription("The value of sysUpTime when this top N report was last started. In other words, this is the time that the associated atmMatrixTopNControlTimeRemaining object was modified to start the requested report or the time the report was last automatically (re)started. This object may be used by the management station to determine if a report was missed or not.")
_AtmMatrixTopNControlOwner_Type = OwnerString
_AtmMatrixTopNControlOwner_Object = MibTableColumn
atmMatrixTopNControlOwner = _AtmMatrixTopNControlOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 4, 1, 10),
    _AtmMatrixTopNControlOwner_Type()
)
atmMatrixTopNControlOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmMatrixTopNControlOwner.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNControlOwner.setDescription("The entity that configured this entry and is therefore using the resources assigned to it.")
_AtmMatrixTopNControlStatus_Type = RowStatus
_AtmMatrixTopNControlStatus_Object = MibTableColumn
atmMatrixTopNControlStatus = _AtmMatrixTopNControlStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 4, 1, 11),
    _AtmMatrixTopNControlStatus_Type()
)
atmMatrixTopNControlStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmMatrixTopNControlStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNControlStatus.setDescription("The status of this atmMatrixTopNControlEntry. An entry may not exist in the active state unless all objects in the entry have an appropriate value. If this object is not equal to active(1), all associated entries in the atmMatrixTopNTable shall be deleted by the agent.")
_AtmMatrixTopNTable_Object = MibTable
atmMatrixTopNTable = _AtmMatrixTopNTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 5)
)
if mibBuilder.loadTexts:
    atmMatrixTopNTable.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNTable.setDescription("A set of statistics for those matrix entries that have counted the highest number of cells, calls, or connection time.")
_AtmMatrixTopNEntry_Object = MibTableRow
atmMatrixTopNEntry = _AtmMatrixTopNEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 5, 1)
)
atmMatrixTopNEntry.setIndexNames(
    (0, "ATM-RMON-MIB", "portSelGrpIndex"),
    (0, "ATM-RMON-MIB", "atmMatrixTopNControlIndex"),
    (0, "ATM-RMON-MIB", "atmMatrixTopNIndex"),
)
if mibBuilder.loadTexts:
    atmMatrixTopNEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNEntry.setDescription("A conceptual row in the atmMatrixTopNTable. The atmMatrixTopNControlIndex value in the index identifies the atmMatrixTopNControlEntry on whose behalf this entry was created. An example of the indexing of this table is atmMatrixTopNSrcAddress.1.3.10")


class _AtmMatrixTopNIndex_Type(Integer32):
    """Custom type atmMatrixTopNIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_AtmMatrixTopNIndex_Type.__name__ = "Integer32"
_AtmMatrixTopNIndex_Object = MibTableColumn
atmMatrixTopNIndex = _AtmMatrixTopNIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 5, 1, 1),
    _AtmMatrixTopNIndex_Type()
)
atmMatrixTopNIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmMatrixTopNIndex.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNIndex.setDescription("An index that uniquely identifies an entry in the atmMatrixTopNTable among those in the same report. This index is between 1 and N, where N is the number of entries in this report. Each conversation in the selected atmMatrixSDTable, for the report interval, is ranked in descending order of the metric identified by the atmMatrixTopNRate object. For example, if the value of atmMatrixTopNControlRateBase is equal to atmMatrixTopNCells(1), increasing values of atmMatrixTopNIndex shall be assigned to entries with decreasing delta values of atmMatrixSDCells (for the report interval), until index N is assigned or there are no more atmMatrixSDEntries.")
_AtmMatrixTopNSrcAddress_Type = AtmAddr
_AtmMatrixTopNSrcAddress_Object = MibTableColumn
atmMatrixTopNSrcAddress = _AtmMatrixTopNSrcAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 5, 1, 2),
    _AtmMatrixTopNSrcAddress_Type()
)
atmMatrixTopNSrcAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixTopNSrcAddress.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNSrcAddress.setDescription("The ATM endpoint address identified as the source of the traffic measured in this report. Note that only 20 octet 'AtmAddr' addresses are collected in this table.")
_AtmMatrixTopNDstAddress_Type = AtmAddr
_AtmMatrixTopNDstAddress_Object = MibTableColumn
atmMatrixTopNDstAddress = _AtmMatrixTopNDstAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 5, 1, 3),
    _AtmMatrixTopNDstAddress_Type()
)
atmMatrixTopNDstAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixTopNDstAddress.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNDstAddress.setDescription("The ATM endpoint address identified as the destination of the traffic measured in this report. Note that only 20 octet 'AtmAddr' addresses are collected in this table.")
_AtmMatrixTopNRate_Type = Integer32
_AtmMatrixTopNRate_Object = MibTableColumn
atmMatrixTopNRate = _AtmMatrixTopNRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 5, 1, 4),
    _AtmMatrixTopNRate_Type()
)
atmMatrixTopNRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixTopNRate.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNRate.setDescription("The value of the ranked metric for this conversation, for this report. If the associated value of atmMatrixTopNRateBase is equal to atmMatrixTopNCells(1), then this object is assigned the delta value of the atmMatrixSDCells object during this report interval. If the associated value of atmMatrixTopNRateBase is equal to atmMatrixTopNNumCallAttempts(2), then this object is assigned the delta value of the atmMatrixSDNumCallAttempts object during this report interval. If the associated value of atmMatrixTopNRateBase is equal to atmMatrixTopNNumCalls(3), then this object is assigned the delta value of the atmMatrixSDNumCalls object during this report interval. If the associated value of atmMatrixTopNRateBase is equal to atmMatrixTopNConnTime(4), then this object is assigned the delta value of the atmMatrixSDConnTime object during this report interval.")
_AtmMatrixTopNReverseRate_Type = Integer32
_AtmMatrixTopNReverseRate_Object = MibTableColumn
atmMatrixTopNReverseRate = _AtmMatrixTopNReverseRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 4, 5, 1, 5),
    _AtmMatrixTopNReverseRate_Type()
)
atmMatrixTopNReverseRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmMatrixTopNReverseRate.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixTopNReverseRate.setDescription("The value of the associated metric for this conversation, and for this report, but for the reverse direction. For example, if the associated value of atmMatrixTopNRateBase is equal to atmMatrixTopNCells(1), then this object contains the atmMatrixSDCells delta cell rate for the reverse direction traffic (i.e., destination to source traffic).")
_AtmConfig_ObjectIdentity = ObjectIdentity
atmConfig = _AtmConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 5)
)


class _AtmRmonDataCollectMode_Type(Integer32):
    """Custom type atmRmonDataCollectMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("inactive", 2))
    )


_AtmRmonDataCollectMode_Type.__name__ = "Integer32"
_AtmRmonDataCollectMode_Object = MibScalar
atmRmonDataCollectMode = _AtmRmonDataCollectMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 1, 5, 1),
    _AtmRmonDataCollectMode_Type()
)
atmRmonDataCollectMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    atmRmonDataCollectMode.setStatus("current")
if mibBuilder.loadTexts:
    atmRmonDataCollectMode.setDescription("Controls the internal data collection for the entire ATM-RMON agent. If this object has a value of 'active(1)', then data tables will be created and maintained (normal behavior). If this object has a value of 'inactive(2)' then ATM-RMON monitoring will not occur, even if valid control tables exist for particular collections. Data tables for active collections are deleted when this object is changed to 'inactive(2)', but control tables are not deleted. When this object is changed to 'active(1)', data collection is started for all valid control tables. ")
_AtmRmonNotifications_ObjectIdentity = ObjectIdentity
atmRmonNotifications = _AtmRmonNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 2)
)
_AtmRmonConformance_ObjectIdentity = ObjectIdentity
atmRmonConformance = _AtmRmonConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 3)
)
_AtmRmonMIBCompliances_ObjectIdentity = ObjectIdentity
atmRmonMIBCompliances = _AtmRmonMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 3, 1)
)
_AtmRmonMIBGroups_ObjectIdentity = ObjectIdentity
atmRmonMIBGroups = _AtmRmonMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 3, 2)
)

# Managed Objects groups

portSelectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 3, 2, 1)
)
portSelectGroup.setObjects(
      *(("ATM-RMON-MIB", "portSelGrpDescr"),
        ("ATM-RMON-MIB", "portSelGrpCreateTime"),
        ("ATM-RMON-MIB", "portSelGrpOwner"),
        ("ATM-RMON-MIB", "portSelGrpStatus"),
        ("ATM-RMON-MIB", "portSelCollectGroup"),
        ("ATM-RMON-MIB", "portSelCreateTime"),
        ("ATM-RMON-MIB", "portSelOwner"),
        ("ATM-RMON-MIB", "portSelStatus"))
)
if mibBuilder.loadTexts:
    portSelectGroup.setStatus("current")
if mibBuilder.loadTexts:
    portSelectGroup.setDescription("Selects the ATM connections that should be monitored as part of a specific collection-group.")

atmStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 3, 2, 2)
)
atmStatsGroup.setObjects(
      *(("ATM-RMON-MIB", "atmStatsControlDropEvents"),
        ("ATM-RMON-MIB", "atmStatsControlOwner"),
        ("ATM-RMON-MIB", "atmStatsControlStatus"),
        ("ATM-RMON-MIB", "atmStatsCreateTime"),
        ("ATM-RMON-MIB", "atmStatsCells"),
        ("ATM-RMON-MIB", "atmStatsCellsRollovers"),
        ("ATM-RMON-MIB", "atmStatsNumCallAttempts"),
        ("ATM-RMON-MIB", "atmStatsNumCalls"),
        ("ATM-RMON-MIB", "atmStatsConnTime"))
)
if mibBuilder.loadTexts:
    atmStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    atmStatsGroup.setDescription("Counts the basic statistics for collections on behalf of particular portSelectGroup collections.")

atmStatsHCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 3, 2, 3)
)
atmStatsHCGroup.setObjects(
    ("ATM-RMON-MIB", "atmStatsHCCells")
)
if mibBuilder.loadTexts:
    atmStatsHCGroup.setStatus("current")
if mibBuilder.loadTexts:
    atmStatsHCGroup.setDescription("Counts the high capacity basic statistics for collections on behalf of particular portSelectGroup collections. The atmStatsGroup must be implemented if the atmStatsHCGroup is implemented. This group is mandatory for implementations which support high capacity counters.")

atmHostGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 3, 2, 4)
)
atmHostGroup.setObjects(
      *(("ATM-RMON-MIB", "atmHostControlInserts"),
        ("ATM-RMON-MIB", "atmHostControlDeletes"),
        ("ATM-RMON-MIB", "atmHostControlMaxDesiredEntries"),
        ("ATM-RMON-MIB", "atmHostControlPriority"),
        ("ATM-RMON-MIB", "atmHostControlAddrCollectScope"),
        ("ATM-RMON-MIB", "atmHostControlDropEvents"),
        ("ATM-RMON-MIB", "atmHostControlOwner"),
        ("ATM-RMON-MIB", "atmHostControlStatus"),
        ("ATM-RMON-MIB", "atmHostCreateTime"),
        ("ATM-RMON-MIB", "atmHostInCells"),
        ("ATM-RMON-MIB", "atmHostInCellsRollovers"),
        ("ATM-RMON-MIB", "atmHostOutCells"),
        ("ATM-RMON-MIB", "atmHostOutCellsRollovers"),
        ("ATM-RMON-MIB", "atmHostInNumCallAttempts"),
        ("ATM-RMON-MIB", "atmHostInNumCalls"),
        ("ATM-RMON-MIB", "atmHostOutNumCallAttempts"),
        ("ATM-RMON-MIB", "atmHostOutNumCalls"),
        ("ATM-RMON-MIB", "atmHostInConnTime"),
        ("ATM-RMON-MIB", "atmHostOutConnTime"))
)
if mibBuilder.loadTexts:
    atmHostGroup.setStatus("current")
if mibBuilder.loadTexts:
    atmHostGroup.setDescription("Counts the amount of traffic sent from and to each ATM address discovered by the probe, on behalf of particular portSelectGroup collections.")

atmHostHCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 3, 2, 5)
)
atmHostHCGroup.setObjects(
      *(("ATM-RMON-MIB", "atmHostInHCCells"),
        ("ATM-RMON-MIB", "atmHostOutHCCells"))
)
if mibBuilder.loadTexts:
    atmHostHCGroup.setStatus("current")
if mibBuilder.loadTexts:
    atmHostHCGroup.setDescription("Counts the amount of traffic sent from and to each ATM address discovered by the probe, on behalf of particular portSelectGroup collections, using high-capacity counters. The atmHostGroup must be implemented if the atmHostHCGroup is implemented. This group is mandatory for implementations which support high capacity counters.")

atmMatrixGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 3, 2, 6)
)
atmMatrixGroup.setObjects(
      *(("ATM-RMON-MIB", "atmMatrixControlInserts"),
        ("ATM-RMON-MIB", "atmMatrixControlDeletes"),
        ("ATM-RMON-MIB", "atmMatrixControlMaxDesiredEntries"),
        ("ATM-RMON-MIB", "atmMatrixControlPriority"),
        ("ATM-RMON-MIB", "atmMatrixControlAddrCollectScope"),
        ("ATM-RMON-MIB", "atmMatrixControlDropEvents"),
        ("ATM-RMON-MIB", "atmMatrixControlOwner"),
        ("ATM-RMON-MIB", "atmMatrixControlStatus"),
        ("ATM-RMON-MIB", "atmMatrixSDCreateTime"),
        ("ATM-RMON-MIB", "atmMatrixSDCells"),
        ("ATM-RMON-MIB", "atmMatrixSDCellsRollovers"),
        ("ATM-RMON-MIB", "atmMatrixSDNumCallAttempts"),
        ("ATM-RMON-MIB", "atmMatrixSDNumCalls"),
        ("ATM-RMON-MIB", "atmMatrixSDConnTime"),
        ("ATM-RMON-MIB", "atmMatrixDSCreateTime"),
        ("ATM-RMON-MIB", "atmMatrixDSCells"),
        ("ATM-RMON-MIB", "atmMatrixDSCellsRollovers"),
        ("ATM-RMON-MIB", "atmMatrixDSNumCallAttempts"),
        ("ATM-RMON-MIB", "atmMatrixDSNumCalls"),
        ("ATM-RMON-MIB", "atmMatrixDSConnTime"),
        ("ATM-RMON-MIB", "atmMatrixTopNControlRateBase"),
        ("ATM-RMON-MIB", "atmMatrixTopNControlSClass"),
        ("ATM-RMON-MIB", "atmMatrixTopNControlTimeRemaining"),
        ("ATM-RMON-MIB", "atmMatrixTopNControlGeneratedReports"),
        ("ATM-RMON-MIB", "atmMatrixTopNControlDuration"),
        ("ATM-RMON-MIB", "atmMatrixTopNControlRequestedSize"),
        ("ATM-RMON-MIB", "atmMatrixTopNControlGrantedSize"),
        ("ATM-RMON-MIB", "atmMatrixTopNControlStartTime"),
        ("ATM-RMON-MIB", "atmMatrixTopNControlOwner"),
        ("ATM-RMON-MIB", "atmMatrixTopNControlStatus"),
        ("ATM-RMON-MIB", "atmMatrixTopNSrcAddress"),
        ("ATM-RMON-MIB", "atmMatrixTopNDstAddress"),
        ("ATM-RMON-MIB", "atmMatrixTopNRate"),
        ("ATM-RMON-MIB", "atmMatrixTopNReverseRate"))
)
if mibBuilder.loadTexts:
    atmMatrixGroup.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixGroup.setDescription("Counts the amount of traffic sent between each pair of ATM addresses discovered by the probe, on behalf of particular portSelectGroup collections.")

atmMatrixHCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 3, 2, 7)
)
atmMatrixHCGroup.setObjects(
      *(("ATM-RMON-MIB", "atmMatrixSDHCCells"),
        ("ATM-RMON-MIB", "atmMatrixDSHCCells"))
)
if mibBuilder.loadTexts:
    atmMatrixHCGroup.setStatus("current")
if mibBuilder.loadTexts:
    atmMatrixHCGroup.setDescription("Counts the amount of traffic sent between each pair of ATM addresses discovered by the probe, on behalf of particular portSelectGroup collections, using high capacity counters. The atmMatrixGroup must be implemented if the atmMatrixHCGroup is implemented. This group is mandatory for implementations which support high capacity counters.")

atmConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 3, 2, 8)
)
atmConfigGroup.setObjects(
    ("ATM-RMON-MIB", "atmRmonDataCollectMode")
)
if mibBuilder.loadTexts:
    atmConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    atmConfigGroup.setDescription("Configuration extentions used to control internal agent behavior.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

atmRmonMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 16, 3, 1, 1)
)
atmRmonMIBCompliance.setObjects(
      *(("ATM-RMON-MIB", "portSelectGroup"),
        ("ATM-RMON-MIB", "atmStatsGroup"),
        ("ATM-RMON-MIB", "atmHostGroup"),
        ("ATM-RMON-MIB", "atmMatrixGroup"))
)
if mibBuilder.loadTexts:
    atmRmonMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    atmRmonMIBCompliance.setDescription("Describes the requirements for conformance to the ATM-RMON MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ATM-RMON-MIB",
    **{"ZeroBasedCounter32": ZeroBasedCounter32,
       "LastCreateTime": LastCreateTime,
       "AtmAddr": AtmAddr,
       "ServiceClass": ServiceClass,
       "ResourcePriority": ResourcePriority,
       "AddressCollectScope": AddressCollectScope,
       "ConnectTime": ConnectTime,
       "atmRmon": atmRmon,
       "atmRmonMIBObjects": atmRmonMIBObjects,
       "portSelect": portSelect,
       "portSelGrpTable": portSelGrpTable,
       "portSelGrpEntry": portSelGrpEntry,
       "portSelGrpIndex": portSelGrpIndex,
       "portSelGrpDescr": portSelGrpDescr,
       "portSelGrpCreateTime": portSelGrpCreateTime,
       "portSelGrpOwner": portSelGrpOwner,
       "portSelGrpStatus": portSelGrpStatus,
       "portSelTable": portSelTable,
       "portSelEntry": portSelEntry,
       "portSelCollectGroup": portSelCollectGroup,
       "portSelCreateTime": portSelCreateTime,
       "portSelOwner": portSelOwner,
       "portSelStatus": portSelStatus,
       "atmStats": atmStats,
       "atmStatsControlTable": atmStatsControlTable,
       "atmStatsControlEntry": atmStatsControlEntry,
       "atmStatsControlDropEvents": atmStatsControlDropEvents,
       "atmStatsControlOwner": atmStatsControlOwner,
       "atmStatsControlStatus": atmStatsControlStatus,
       "atmStatsTable": atmStatsTable,
       "atmStatsEntry": atmStatsEntry,
       "atmStatsSClass": atmStatsSClass,
       "atmStatsCreateTime": atmStatsCreateTime,
       "atmStatsCells": atmStatsCells,
       "atmStatsCellsRollovers": atmStatsCellsRollovers,
       "atmStatsHCCells": atmStatsHCCells,
       "atmStatsNumCallAttempts": atmStatsNumCallAttempts,
       "atmStatsNumCalls": atmStatsNumCalls,
       "atmStatsConnTime": atmStatsConnTime,
       "atmHost": atmHost,
       "atmHostControlTable": atmHostControlTable,
       "atmHostControlEntry": atmHostControlEntry,
       "atmHostControlInserts": atmHostControlInserts,
       "atmHostControlDeletes": atmHostControlDeletes,
       "atmHostControlMaxDesiredEntries": atmHostControlMaxDesiredEntries,
       "atmHostControlPriority": atmHostControlPriority,
       "atmHostControlAddrCollectScope": atmHostControlAddrCollectScope,
       "atmHostControlDropEvents": atmHostControlDropEvents,
       "atmHostControlOwner": atmHostControlOwner,
       "atmHostControlStatus": atmHostControlStatus,
       "atmHostTable": atmHostTable,
       "atmHostEntry": atmHostEntry,
       "atmHostAddress": atmHostAddress,
       "atmHostSClass": atmHostSClass,
       "atmHostCreateTime": atmHostCreateTime,
       "atmHostInCells": atmHostInCells,
       "atmHostInCellsRollovers": atmHostInCellsRollovers,
       "atmHostInHCCells": atmHostInHCCells,
       "atmHostOutCells": atmHostOutCells,
       "atmHostOutCellsRollovers": atmHostOutCellsRollovers,
       "atmHostOutHCCells": atmHostOutHCCells,
       "atmHostInNumCallAttempts": atmHostInNumCallAttempts,
       "atmHostInNumCalls": atmHostInNumCalls,
       "atmHostOutNumCallAttempts": atmHostOutNumCallAttempts,
       "atmHostOutNumCalls": atmHostOutNumCalls,
       "atmHostInConnTime": atmHostInConnTime,
       "atmHostOutConnTime": atmHostOutConnTime,
       "atmMatrix": atmMatrix,
       "atmMatrixControlTable": atmMatrixControlTable,
       "atmMatrixControlEntry": atmMatrixControlEntry,
       "atmMatrixControlInserts": atmMatrixControlInserts,
       "atmMatrixControlDeletes": atmMatrixControlDeletes,
       "atmMatrixControlMaxDesiredEntries": atmMatrixControlMaxDesiredEntries,
       "atmMatrixControlPriority": atmMatrixControlPriority,
       "atmMatrixControlAddrCollectScope": atmMatrixControlAddrCollectScope,
       "atmMatrixControlDropEvents": atmMatrixControlDropEvents,
       "atmMatrixControlOwner": atmMatrixControlOwner,
       "atmMatrixControlStatus": atmMatrixControlStatus,
       "atmMatrixSDTable": atmMatrixSDTable,
       "atmMatrixSDEntry": atmMatrixSDEntry,
       "atmMatrixSDSrcAddress": atmMatrixSDSrcAddress,
       "atmMatrixSDDstAddress": atmMatrixSDDstAddress,
       "atmMatrixSDSClass": atmMatrixSDSClass,
       "atmMatrixSDCreateTime": atmMatrixSDCreateTime,
       "atmMatrixSDCells": atmMatrixSDCells,
       "atmMatrixSDCellsRollovers": atmMatrixSDCellsRollovers,
       "atmMatrixSDHCCells": atmMatrixSDHCCells,
       "atmMatrixSDNumCallAttempts": atmMatrixSDNumCallAttempts,
       "atmMatrixSDNumCalls": atmMatrixSDNumCalls,
       "atmMatrixSDConnTime": atmMatrixSDConnTime,
       "atmMatrixDSTable": atmMatrixDSTable,
       "atmMatrixDSEntry": atmMatrixDSEntry,
       "atmMatrixDSSrcAddress": atmMatrixDSSrcAddress,
       "atmMatrixDSDstAddress": atmMatrixDSDstAddress,
       "atmMatrixDSSClass": atmMatrixDSSClass,
       "atmMatrixDSCreateTime": atmMatrixDSCreateTime,
       "atmMatrixDSCells": atmMatrixDSCells,
       "atmMatrixDSCellsRollovers": atmMatrixDSCellsRollovers,
       "atmMatrixDSHCCells": atmMatrixDSHCCells,
       "atmMatrixDSNumCallAttempts": atmMatrixDSNumCallAttempts,
       "atmMatrixDSNumCalls": atmMatrixDSNumCalls,
       "atmMatrixDSConnTime": atmMatrixDSConnTime,
       "atmMatrixTopNControlTable": atmMatrixTopNControlTable,
       "atmMatrixTopNControlEntry": atmMatrixTopNControlEntry,
       "atmMatrixTopNControlIndex": atmMatrixTopNControlIndex,
       "atmMatrixTopNControlRateBase": atmMatrixTopNControlRateBase,
       "atmMatrixTopNControlSClass": atmMatrixTopNControlSClass,
       "atmMatrixTopNControlTimeRemaining": atmMatrixTopNControlTimeRemaining,
       "atmMatrixTopNControlGeneratedReports": atmMatrixTopNControlGeneratedReports,
       "atmMatrixTopNControlDuration": atmMatrixTopNControlDuration,
       "atmMatrixTopNControlRequestedSize": atmMatrixTopNControlRequestedSize,
       "atmMatrixTopNControlGrantedSize": atmMatrixTopNControlGrantedSize,
       "atmMatrixTopNControlStartTime": atmMatrixTopNControlStartTime,
       "atmMatrixTopNControlOwner": atmMatrixTopNControlOwner,
       "atmMatrixTopNControlStatus": atmMatrixTopNControlStatus,
       "atmMatrixTopNTable": atmMatrixTopNTable,
       "atmMatrixTopNEntry": atmMatrixTopNEntry,
       "atmMatrixTopNIndex": atmMatrixTopNIndex,
       "atmMatrixTopNSrcAddress": atmMatrixTopNSrcAddress,
       "atmMatrixTopNDstAddress": atmMatrixTopNDstAddress,
       "atmMatrixTopNRate": atmMatrixTopNRate,
       "atmMatrixTopNReverseRate": atmMatrixTopNReverseRate,
       "atmConfig": atmConfig,
       "atmRmonDataCollectMode": atmRmonDataCollectMode,
       "atmRmonNotifications": atmRmonNotifications,
       "atmRmonConformance": atmRmonConformance,
       "atmRmonMIBCompliances": atmRmonMIBCompliances,
       "atmRmonMIBCompliance": atmRmonMIBCompliance,
       "atmRmonMIBGroups": atmRmonMIBGroups,
       "portSelectGroup": portSelectGroup,
       "atmStatsGroup": atmStatsGroup,
       "atmStatsHCGroup": atmStatsHCGroup,
       "atmHostGroup": atmHostGroup,
       "atmHostHCGroup": atmHostHCGroup,
       "atmMatrixGroup": atmMatrixGroup,
       "atmMatrixHCGroup": atmMatrixHCGroup,
       "atmConfigGroup": atmConfigGroup}
)
