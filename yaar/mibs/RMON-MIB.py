# SNMP MIB module (RMON-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\RMON-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:55 2026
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
 iso,
 mib_2) = mibBuilder.importSymbols(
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
    "iso",
    "mib-2")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

rmonMibModule = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 16, 20, 8)
)
if mibBuilder.loadTexts:
    rmonMibModule.setRevisions(
        ("2000-05-11 00:00",
         "1995-02-01 00:00",
         "1991-11-01 00:00")
    )
if mibBuilder.loadTexts:
    rmonMibModule.setLastUpdated("200005110000Z")
if mibBuilder.loadTexts:
    rmonMibModule.setOrganization("IETF RMON MIB Working Group")
if mibBuilder.loadTexts:
    rmonMibModule.setContactInfo("Steve Waldbusser Phone: +1-650-948-6500 Fax: +1-650-745-0671 Email: waldbusser@nextbeacon.com")
if mibBuilder.loadTexts:
    rmonMibModule.setDescription("Remote network monitoring devices, often called monitors or probes, are instruments that exist for the purpose of managing a network. This MIB defines objects for managing remote network monitoring devices.")


# Types definitions


# TEXTUAL-CONVENTIONS



class OwnerString(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 127),
    )

    if mibBuilder.loadTexts:
        description = "This data type is used to model an administratively assigned name of the owner of a resource. Implementations must accept values composed of well-formed NVT ASCII sequences. In addition, implementations should accept values composed of well-formed UTF-8 sequences. It is suggested that this name contain one or more of the following: IP address, management station name, network manager's name, location, or phone number. In some cases the agent itself will be the owner of an entry. In these cases, this string shall be set to a string starting with 'monitor'. SNMP access control is articulated entirely in terms of the contents of MIB views; access to a particular SNMP object instance depends only upon its presence or absence in a particular MIB view and never upon its value or the value of related object instances. Thus, objects of this type afford resolution of resource contention only among cooperating managers; they realize no access control function with respect to uncooperative parties."


class EntryStatus(TextualConvention, Integer32):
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
        *(("valid", 1),
          ("createRequest", 2),
          ("underCreation", 3),
          ("invalid", 4))
    )

    if mibBuilder.loadTexts:
        description = "The status of a table entry. Setting this object to the value invalid(4) has the effect of invalidating the corresponding entry. That is, it effectively disassociates the mapping identified with said entry. It is an implementation-specific matter as to whether the agent removes an invalidated entry from the table. Accordingly, management stations must be prepared to receive tabular information from agents that corresponds to entries currently not in use. Proper interpretation of such entries requires examination of the relevant EntryStatus object. An existing instance of this object cannot be set to createRequest(2). This object may only be set to createRequest(2) when this instance is created. When this object is created, the agent may wish to create supplemental object instances with default values to complete a conceptual row in this table. Because the creation of these default objects is entirely at the option of the agent, the manager must not assume that any will be created, but may make use of any that are created. Immediately after completing the create operation, the agent must set this object to underCreation(3). When in the underCreation(3) state, an entry is allowed to exist in a possibly incomplete, possibly inconsistent state, usually to allow it to be modified in multiple PDUs. When in this state, an entry is not fully active. Entries shall exist in the underCreation(3) state until the management station is finished configuring the entry and sets this object to valid(1) or aborts, setting this object to invalid(4). If the agent determines that an entry has been in the underCreation(3) state for an abnormally long time, it may decide that the management station has crashed. If the agent makes this decision, it may set this object to invalid(4) to reclaim the entry. A prudent agent will understand that the management station may need to wait for human input and will allow for that possibility in its determination of this abnormally long period. An entry in the valid(1) state is fully configured and consistent and fully represents the configuration or operation such a row is intended to represent. For example, it could be a statistical function that is configured and active, or a filter that is available in the list of filters processed by the packet capture process. A manager is restricted to changing the state of an entry in the following ways: To: valid createRequest underCreation invalid From: valid OK NO OK OK createRequest N/A N/A N/A N/A underCreation OK NO OK OK invalid NO NO NO OK nonExistent NO OK NO OK In the table above, it is not applicable to move the state from the createRequest state to any other state because the manager will never find the variable in that state. The nonExistent state is not a value of the enumeration, rather it means that the entryStatus variable does not exist at all. An agent may allow an entryStatus variable to change state in additional ways, so long as the semantics of the states are followed. This allowance is made to ease the implementation of the agent and is made despite the fact that managers should never exercise these additional state transitions."


# MIB Managed Objects in the order of their OIDs

_Rmon_ObjectIdentity = ObjectIdentity
rmon = _Rmon_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16)
)
_RmonEventsV2_ObjectIdentity = ObjectIdentity
rmonEventsV2 = _RmonEventsV2_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 0)
)
if mibBuilder.loadTexts:
    rmonEventsV2.setStatus("current")
if mibBuilder.loadTexts:
    rmonEventsV2.setDescription("Definition point for RMON notifications.")
_Statistics_ObjectIdentity = ObjectIdentity
statistics = _Statistics_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 1)
)
_EtherStatsTable_Object = MibTable
etherStatsTable = _EtherStatsTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1)
)
if mibBuilder.loadTexts:
    etherStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsTable.setDescription("A list of Ethernet statistics entries.")
_EtherStatsEntry_Object = MibTableRow
etherStatsEntry = _EtherStatsEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1)
)
etherStatsEntry.setIndexNames(
    (0, "RMON-MIB", "etherStatsIndex"),
)
if mibBuilder.loadTexts:
    etherStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsEntry.setDescription("A collection of statistics kept for a particular Ethernet interface. As an example, an instance of the etherStatsPkts object might be named etherStatsPkts.1")


class _EtherStatsIndex_Type(Integer32):
    """Custom type etherStatsIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_EtherStatsIndex_Type.__name__ = "Integer32"
_EtherStatsIndex_Object = MibTableColumn
etherStatsIndex = _EtherStatsIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 1),
    _EtherStatsIndex_Type()
)
etherStatsIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherStatsIndex.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsIndex.setDescription("The value of this object uniquely identifies this etherStats entry.")
_EtherStatsDataSource_Type = ObjectIdentifier
_EtherStatsDataSource_Object = MibTableColumn
etherStatsDataSource = _EtherStatsDataSource_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 2),
    _EtherStatsDataSource_Type()
)
etherStatsDataSource.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    etherStatsDataSource.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsDataSource.setDescription("This object identifies the source of the data that this etherStats entry is configured to analyze. This source can be any ethernet interface on this device. In order to identify a particular interface, this object shall identify the instance of the ifIndex object, defined in RFC 2233 [17], for the desired interface. For example, if an entry were to receive data from interface #1, this object would be set to ifIndex.1. The statistics in this group reflect all packets on the local network segment attached to the identified interface. An agent may or may not be able to tell if fundamental changes to the media of the interface have occurred and necessitate an invalidation of this entry. For example, a hot-pluggable ethernet card could be pulled out and replaced by a token-ring card. In such a case, if the agent has such knowledge of the change, it is recommended that it invalidate this entry. This object may not be modified if the associated etherStatsStatus object is equal to valid(1).")
_EtherStatsDropEvents_Type = Counter32
_EtherStatsDropEvents_Object = MibTableColumn
etherStatsDropEvents = _EtherStatsDropEvents_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 3),
    _EtherStatsDropEvents_Type()
)
etherStatsDropEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherStatsDropEvents.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsDropEvents.setDescription("The total number of events in which packets were dropped by the probe due to lack of resources. Note that this number is not necessarily the number of packets dropped; it is just the number of times this condition has been detected.")
_EtherStatsOctets_Type = Counter32
_EtherStatsOctets_Object = MibTableColumn
etherStatsOctets = _EtherStatsOctets_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 4),
    _EtherStatsOctets_Type()
)
etherStatsOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherStatsOctets.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    etherStatsOctets.setDescription("The total number of octets of data (including those in bad packets) received on the network (excluding framing bits but including FCS octets). This object can be used as a reasonable estimate of 10-Megabit ethernet utilization. If greater precision is desired, the etherStatsPkts and etherStatsOctets objects should be sampled before and after a common interval. The differences in the sampled values are Pkts and Octets, respectively, and the number of seconds in the interval is Interval. These values are used to calculate the Utilization as follows: Pkts * (9.6 + 6.4) + (Octets * .8) Utilization = ------------------------------------- Interval * 10,000 The result of this equation is the value Utilization which is the percent utilization of the ethernet segment on a scale of 0 to 100 percent.")
_EtherStatsPkts_Type = Counter32
_EtherStatsPkts_Object = MibTableColumn
etherStatsPkts = _EtherStatsPkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 5),
    _EtherStatsPkts_Type()
)
etherStatsPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherStatsPkts.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    etherStatsPkts.setDescription("The total number of packets (including bad packets, broadcast packets, and multicast packets) received.")
_EtherStatsBroadcastPkts_Type = Counter32
_EtherStatsBroadcastPkts_Object = MibTableColumn
etherStatsBroadcastPkts = _EtherStatsBroadcastPkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 6),
    _EtherStatsBroadcastPkts_Type()
)
etherStatsBroadcastPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherStatsBroadcastPkts.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsBroadcastPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    etherStatsBroadcastPkts.setDescription("The total number of good packets received that were directed to the broadcast address. Note that this does not include multicast packets.")
_EtherStatsMulticastPkts_Type = Counter32
_EtherStatsMulticastPkts_Object = MibTableColumn
etherStatsMulticastPkts = _EtherStatsMulticastPkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 7),
    _EtherStatsMulticastPkts_Type()
)
etherStatsMulticastPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherStatsMulticastPkts.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsMulticastPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    etherStatsMulticastPkts.setDescription("The total number of good packets received that were directed to a multicast address. Note that this number does not include packets directed to the broadcast address.")
_EtherStatsCRCAlignErrors_Type = Counter32
_EtherStatsCRCAlignErrors_Object = MibTableColumn
etherStatsCRCAlignErrors = _EtherStatsCRCAlignErrors_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 8),
    _EtherStatsCRCAlignErrors_Type()
)
etherStatsCRCAlignErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherStatsCRCAlignErrors.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsCRCAlignErrors.setUnits("Packets")
if mibBuilder.loadTexts:
    etherStatsCRCAlignErrors.setDescription("The total number of packets received that had a length (excluding framing bits, but including FCS octets) of between 64 and 1518 octets, inclusive, but had either a bad Frame Check Sequence (FCS) with an integral number of octets (FCS Error) or a bad FCS with a non-integral number of octets (Alignment Error).")
_EtherStatsUndersizePkts_Type = Counter32
_EtherStatsUndersizePkts_Object = MibTableColumn
etherStatsUndersizePkts = _EtherStatsUndersizePkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 9),
    _EtherStatsUndersizePkts_Type()
)
etherStatsUndersizePkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherStatsUndersizePkts.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsUndersizePkts.setUnits("Packets")
if mibBuilder.loadTexts:
    etherStatsUndersizePkts.setDescription("The total number of packets received that were less than 64 octets long (excluding framing bits, but including FCS octets) and were otherwise well formed.")
_EtherStatsOversizePkts_Type = Counter32
_EtherStatsOversizePkts_Object = MibTableColumn
etherStatsOversizePkts = _EtherStatsOversizePkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 10),
    _EtherStatsOversizePkts_Type()
)
etherStatsOversizePkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherStatsOversizePkts.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsOversizePkts.setUnits("Packets")
if mibBuilder.loadTexts:
    etherStatsOversizePkts.setDescription("The total number of packets received that were longer than 1518 octets (excluding framing bits, but including FCS octets) and were otherwise well formed.")
_EtherStatsFragments_Type = Counter32
_EtherStatsFragments_Object = MibTableColumn
etherStatsFragments = _EtherStatsFragments_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 11),
    _EtherStatsFragments_Type()
)
etherStatsFragments.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherStatsFragments.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsFragments.setUnits("Packets")
if mibBuilder.loadTexts:
    etherStatsFragments.setDescription("The total number of packets received that were less than 64 octets in length (excluding framing bits but including FCS octets) and had either a bad Frame Check Sequence (FCS) with an integral number of octets (FCS Error) or a bad FCS with a non-integral number of octets (Alignment Error). Note that it is entirely normal for etherStatsFragments to increment. This is because it counts both runts (which are normal occurrences due to collisions) and noise hits.")
_EtherStatsJabbers_Type = Counter32
_EtherStatsJabbers_Object = MibTableColumn
etherStatsJabbers = _EtherStatsJabbers_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 12),
    _EtherStatsJabbers_Type()
)
etherStatsJabbers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherStatsJabbers.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsJabbers.setUnits("Packets")
if mibBuilder.loadTexts:
    etherStatsJabbers.setDescription("The total number of packets received that were longer than 1518 octets (excluding framing bits, but including FCS octets), and had either a bad Frame Check Sequence (FCS) with an integral number of octets (FCS Error) or a bad FCS with a non-integral number of octets (Alignment Error). Note that this definition of jabber is different than the definition in IEEE-802.3 section 8.2.1.5 (10BASE5) and section 10.3.1.4 (10BASE2). These documents define jabber as the condition where any packet exceeds 20 ms. The allowed range to detect jabber is between 20 ms and 150 ms.")
_EtherStatsCollisions_Type = Counter32
_EtherStatsCollisions_Object = MibTableColumn
etherStatsCollisions = _EtherStatsCollisions_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 13),
    _EtherStatsCollisions_Type()
)
etherStatsCollisions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherStatsCollisions.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsCollisions.setUnits("Collisions")
if mibBuilder.loadTexts:
    etherStatsCollisions.setDescription("The best estimate of the total number of collisions on this Ethernet segment. The value returned will depend on the location of the RMON probe. Section 8.2.1.3 (10BASE-5) and section 10.3.1.3 (10BASE-2) of IEEE standard 802.3 states that a station must detect a collision, in the receive mode, if three or more stations are transmitting simultaneously. A repeater port must detect a collision when two or more stations are transmitting simultaneously. Thus a probe placed on a repeater port could record more collisions than a probe connected to a station on the same segment would. Probe location plays a much smaller role when considering 10BASE-T. 14.2.1.4 (10BASE-T) of IEEE standard 802.3 defines a collision as the simultaneous presence of signals on the DO and RD circuits (transmitting and receiving at the same time). A 10BASE-T station can only detect collisions when it is transmitting. Thus probes placed on a station and a repeater, should report the same number of collisions. Note also that an RMON probe inside a repeater should ideally report collisions between the repeater and one or more other hosts (transmit collisions as defined by IEEE 802.3k) plus receiver collisions observed on any coax segments to which the repeater is connected.")
_EtherStatsPkts64Octets_Type = Counter32
_EtherStatsPkts64Octets_Object = MibTableColumn
etherStatsPkts64Octets = _EtherStatsPkts64Octets_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 14),
    _EtherStatsPkts64Octets_Type()
)
etherStatsPkts64Octets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherStatsPkts64Octets.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsPkts64Octets.setUnits("Packets")
if mibBuilder.loadTexts:
    etherStatsPkts64Octets.setDescription("The total number of packets (including bad packets) received that were 64 octets in length (excluding framing bits but including FCS octets).")
_EtherStatsPkts65to127Octets_Type = Counter32
_EtherStatsPkts65to127Octets_Object = MibTableColumn
etherStatsPkts65to127Octets = _EtherStatsPkts65to127Octets_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 15),
    _EtherStatsPkts65to127Octets_Type()
)
etherStatsPkts65to127Octets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherStatsPkts65to127Octets.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsPkts65to127Octets.setUnits("Packets")
if mibBuilder.loadTexts:
    etherStatsPkts65to127Octets.setDescription("The total number of packets (including bad packets) received that were between 65 and 127 octets in length inclusive (excluding framing bits but including FCS octets).")
_EtherStatsPkts128to255Octets_Type = Counter32
_EtherStatsPkts128to255Octets_Object = MibTableColumn
etherStatsPkts128to255Octets = _EtherStatsPkts128to255Octets_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 16),
    _EtherStatsPkts128to255Octets_Type()
)
etherStatsPkts128to255Octets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherStatsPkts128to255Octets.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsPkts128to255Octets.setUnits("Packets")
if mibBuilder.loadTexts:
    etherStatsPkts128to255Octets.setDescription("The total number of packets (including bad packets) received that were between 128 and 255 octets in length inclusive (excluding framing bits but including FCS octets).")
_EtherStatsPkts256to511Octets_Type = Counter32
_EtherStatsPkts256to511Octets_Object = MibTableColumn
etherStatsPkts256to511Octets = _EtherStatsPkts256to511Octets_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 17),
    _EtherStatsPkts256to511Octets_Type()
)
etherStatsPkts256to511Octets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherStatsPkts256to511Octets.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsPkts256to511Octets.setUnits("Packets")
if mibBuilder.loadTexts:
    etherStatsPkts256to511Octets.setDescription("The total number of packets (including bad packets) received that were between 256 and 511 octets in length inclusive (excluding framing bits but including FCS octets).")
_EtherStatsPkts512to1023Octets_Type = Counter32
_EtherStatsPkts512to1023Octets_Object = MibTableColumn
etherStatsPkts512to1023Octets = _EtherStatsPkts512to1023Octets_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 18),
    _EtherStatsPkts512to1023Octets_Type()
)
etherStatsPkts512to1023Octets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherStatsPkts512to1023Octets.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsPkts512to1023Octets.setUnits("Packets")
if mibBuilder.loadTexts:
    etherStatsPkts512to1023Octets.setDescription("The total number of packets (including bad packets) received that were between 512 and 1023 octets in length inclusive (excluding framing bits but including FCS octets).")
_EtherStatsPkts1024to1518Octets_Type = Counter32
_EtherStatsPkts1024to1518Octets_Object = MibTableColumn
etherStatsPkts1024to1518Octets = _EtherStatsPkts1024to1518Octets_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 19),
    _EtherStatsPkts1024to1518Octets_Type()
)
etherStatsPkts1024to1518Octets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherStatsPkts1024to1518Octets.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsPkts1024to1518Octets.setUnits("Packets")
if mibBuilder.loadTexts:
    etherStatsPkts1024to1518Octets.setDescription("The total number of packets (including bad packets) received that were between 1024 and 1518 octets in length inclusive (excluding framing bits but including FCS octets).")
_EtherStatsOwner_Type = OwnerString
_EtherStatsOwner_Object = MibTableColumn
etherStatsOwner = _EtherStatsOwner_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 20),
    _EtherStatsOwner_Type()
)
etherStatsOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    etherStatsOwner.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsOwner.setDescription("The entity that configured this entry and is therefore using the resources assigned to it.")
_EtherStatsStatus_Type = EntryStatus
_EtherStatsStatus_Object = MibTableColumn
etherStatsStatus = _EtherStatsStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 1, 1, 1, 21),
    _EtherStatsStatus_Type()
)
etherStatsStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    etherStatsStatus.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsStatus.setDescription("The status of this etherStats entry.")
_History_ObjectIdentity = ObjectIdentity
history = _History_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 2)
)
_HistoryControlTable_Object = MibTable
historyControlTable = _HistoryControlTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 1)
)
if mibBuilder.loadTexts:
    historyControlTable.setStatus("current")
if mibBuilder.loadTexts:
    historyControlTable.setDescription("A list of history control entries.")
_HistoryControlEntry_Object = MibTableRow
historyControlEntry = _HistoryControlEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 1, 1)
)
historyControlEntry.setIndexNames(
    (0, "RMON-MIB", "historyControlIndex"),
)
if mibBuilder.loadTexts:
    historyControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    historyControlEntry.setDescription("A list of parameters that set up a periodic sampling of statistics. As an example, an instance of the historyControlInterval object might be named historyControlInterval.2")


class _HistoryControlIndex_Type(Integer32):
    """Custom type historyControlIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_HistoryControlIndex_Type.__name__ = "Integer32"
_HistoryControlIndex_Object = MibTableColumn
historyControlIndex = _HistoryControlIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 1, 1, 1),
    _HistoryControlIndex_Type()
)
historyControlIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    historyControlIndex.setStatus("current")
if mibBuilder.loadTexts:
    historyControlIndex.setDescription("An index that uniquely identifies an entry in the historyControl table. Each such entry defines a set of samples at a particular interval for an interface on the device.")
_HistoryControlDataSource_Type = ObjectIdentifier
_HistoryControlDataSource_Object = MibTableColumn
historyControlDataSource = _HistoryControlDataSource_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 1, 1, 2),
    _HistoryControlDataSource_Type()
)
historyControlDataSource.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    historyControlDataSource.setStatus("current")
if mibBuilder.loadTexts:
    historyControlDataSource.setDescription("This object identifies the source of the data for which historical data was collected and placed in a media-specific table on behalf of this historyControlEntry. This source can be any interface on this device. In order to identify a particular interface, this object shall identify the instance of the ifIndex object, defined in RFC 2233 [17], for the desired interface. For example, if an entry were to receive data from interface #1, this object would be set to ifIndex.1. The statistics in this group reflect all packets on the local network segment attached to the identified interface. An agent may or may not be able to tell if fundamental changes to the media of the interface have occurred and necessitate an invalidation of this entry. For example, a hot-pluggable ethernet card could be pulled out and replaced by a token-ring card. In such a case, if the agent has such knowledge of the change, it is recommended that it invalidate this entry. This object may not be modified if the associated historyControlStatus object is equal to valid(1).")


class _HistoryControlBucketsRequested_Type(Integer32):
    """Custom type historyControlBucketsRequested based on Integer32"""
    defaultValue = 50

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_HistoryControlBucketsRequested_Type.__name__ = "Integer32"
_HistoryControlBucketsRequested_Object = MibTableColumn
historyControlBucketsRequested = _HistoryControlBucketsRequested_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 1, 1, 3),
    _HistoryControlBucketsRequested_Type()
)
historyControlBucketsRequested.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    historyControlBucketsRequested.setStatus("current")
if mibBuilder.loadTexts:
    historyControlBucketsRequested.setDescription("The requested number of discrete time intervals over which data is to be saved in the part of the media-specific table associated with this historyControlEntry. When this object is created or modified, the probe should set historyControlBucketsGranted as closely to this object as is possible for the particular probe implementation and available resources.")


class _HistoryControlBucketsGranted_Type(Integer32):
    """Custom type historyControlBucketsGranted based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_HistoryControlBucketsGranted_Type.__name__ = "Integer32"
_HistoryControlBucketsGranted_Object = MibTableColumn
historyControlBucketsGranted = _HistoryControlBucketsGranted_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 1, 1, 4),
    _HistoryControlBucketsGranted_Type()
)
historyControlBucketsGranted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    historyControlBucketsGranted.setStatus("current")
if mibBuilder.loadTexts:
    historyControlBucketsGranted.setDescription("The number of discrete sampling intervals over which data shall be saved in the part of the media-specific table associated with this historyControlEntry. When the associated historyControlBucketsRequested object is created or modified, the probe should set this object as closely to the requested value as is possible for the particular probe implementation and available resources. The probe must not lower this value except as a result of a modification to the associated historyControlBucketsRequested object. There will be times when the actual number of buckets associated with this entry is less than the value of this object. In this case, at the end of each sampling interval, a new bucket will be added to the media-specific table. When the number of buckets reaches the value of this object and a new bucket is to be added to the media-specific table, the oldest bucket associated with this historyControlEntry shall be deleted by the agent so that the new bucket can be added. When the value of this object changes to a value less than the current value, entries are deleted from the media-specific table associated with this historyControlEntry. Enough of the oldest of these entries shall be deleted by the agent so that their number remains less than or equal to the new value of this object. When the value of this object changes to a value greater than the current value, the number of associated media- specific entries may be allowed to grow.")


class _HistoryControlInterval_Type(Integer32):
    """Custom type historyControlInterval based on Integer32"""
    defaultValue = 1800

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 3600),
    )


_HistoryControlInterval_Type.__name__ = "Integer32"
_HistoryControlInterval_Object = MibTableColumn
historyControlInterval = _HistoryControlInterval_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 1, 1, 5),
    _HistoryControlInterval_Type()
)
historyControlInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    historyControlInterval.setStatus("current")
if mibBuilder.loadTexts:
    historyControlInterval.setUnits("Seconds")
if mibBuilder.loadTexts:
    historyControlInterval.setDescription("The interval in seconds over which the data is sampled for each bucket in the part of the media-specific table associated with this historyControlEntry. This interval can be set to any number of seconds between 1 and 3600 (1 hour). Because the counters in a bucket may overflow at their maximum value with no indication, a prudent manager will take into account the possibility of overflow in any of the associated counters. It is important to consider the minimum time in which any counter could overflow on a particular media type and set the historyControlInterval object to a value less than this interval. This is typically most important for the 'octets' counter in any media-specific table. For example, on an Ethernet network, the etherHistoryOctets counter could overflow in about one hour at the Ethernet's maximum utilization. This object may not be modified if the associated historyControlStatus object is equal to valid(1).")
_HistoryControlOwner_Type = OwnerString
_HistoryControlOwner_Object = MibTableColumn
historyControlOwner = _HistoryControlOwner_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 1, 1, 6),
    _HistoryControlOwner_Type()
)
historyControlOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    historyControlOwner.setStatus("current")
if mibBuilder.loadTexts:
    historyControlOwner.setDescription("The entity that configured this entry and is therefore using the resources assigned to it.")
_HistoryControlStatus_Type = EntryStatus
_HistoryControlStatus_Object = MibTableColumn
historyControlStatus = _HistoryControlStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 1, 1, 7),
    _HistoryControlStatus_Type()
)
historyControlStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    historyControlStatus.setStatus("current")
if mibBuilder.loadTexts:
    historyControlStatus.setDescription("The status of this historyControl entry. Each instance of the media-specific table associated with this historyControlEntry will be deleted by the agent if this historyControlEntry is not equal to valid(1).")
_EtherHistoryTable_Object = MibTable
etherHistoryTable = _EtherHistoryTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 2)
)
if mibBuilder.loadTexts:
    etherHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    etherHistoryTable.setDescription("A list of Ethernet history entries.")
_EtherHistoryEntry_Object = MibTableRow
etherHistoryEntry = _EtherHistoryEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 2, 1)
)
etherHistoryEntry.setIndexNames(
    (0, "RMON-MIB", "etherHistoryIndex"),
    (0, "RMON-MIB", "etherHistorySampleIndex"),
)
if mibBuilder.loadTexts:
    etherHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    etherHistoryEntry.setDescription("An historical sample of Ethernet statistics on a particular Ethernet interface. This sample is associated with the historyControlEntry which set up the parameters for a regular collection of these samples. As an example, an instance of the etherHistoryPkts object might be named etherHistoryPkts.2.89")


class _EtherHistoryIndex_Type(Integer32):
    """Custom type etherHistoryIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_EtherHistoryIndex_Type.__name__ = "Integer32"
_EtherHistoryIndex_Object = MibTableColumn
etherHistoryIndex = _EtherHistoryIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 2, 1, 1),
    _EtherHistoryIndex_Type()
)
etherHistoryIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherHistoryIndex.setStatus("current")
if mibBuilder.loadTexts:
    etherHistoryIndex.setDescription("The history of which this entry is a part. The history identified by a particular value of this index is the same history as identified by the same value of historyControlIndex.")


class _EtherHistorySampleIndex_Type(Integer32):
    """Custom type etherHistorySampleIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_EtherHistorySampleIndex_Type.__name__ = "Integer32"
_EtherHistorySampleIndex_Object = MibTableColumn
etherHistorySampleIndex = _EtherHistorySampleIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 2, 1, 2),
    _EtherHistorySampleIndex_Type()
)
etherHistorySampleIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherHistorySampleIndex.setStatus("current")
if mibBuilder.loadTexts:
    etherHistorySampleIndex.setDescription("An index that uniquely identifies the particular sample this entry represents among all samples associated with the same historyControlEntry. This index starts at 1 and increases by one as each new sample is taken.")
_EtherHistoryIntervalStart_Type = TimeTicks
_EtherHistoryIntervalStart_Object = MibTableColumn
etherHistoryIntervalStart = _EtherHistoryIntervalStart_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 2, 1, 3),
    _EtherHistoryIntervalStart_Type()
)
etherHistoryIntervalStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherHistoryIntervalStart.setStatus("current")
if mibBuilder.loadTexts:
    etherHistoryIntervalStart.setDescription("The value of sysUpTime at the start of the interval over which this sample was measured. If the probe keeps track of the time of day, it should start the first sample of the history at a time such that when the next hour of the day begins, a sample is started at that instant. Note that following this rule may require the probe to delay collecting the first sample of the history, as each sample must be of the same interval. Also note that the sample which is currently being collected is not accessible in this table until the end of its interval.")
_EtherHistoryDropEvents_Type = Counter32
_EtherHistoryDropEvents_Object = MibTableColumn
etherHistoryDropEvents = _EtherHistoryDropEvents_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 2, 1, 4),
    _EtherHistoryDropEvents_Type()
)
etherHistoryDropEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherHistoryDropEvents.setStatus("current")
if mibBuilder.loadTexts:
    etherHistoryDropEvents.setDescription("The total number of events in which packets were dropped by the probe due to lack of resources during this sampling interval. Note that this number is not necessarily the number of packets dropped, it is just the number of times this condition has been detected.")
_EtherHistoryOctets_Type = Counter32
_EtherHistoryOctets_Object = MibTableColumn
etherHistoryOctets = _EtherHistoryOctets_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 2, 1, 5),
    _EtherHistoryOctets_Type()
)
etherHistoryOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherHistoryOctets.setStatus("current")
if mibBuilder.loadTexts:
    etherHistoryOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    etherHistoryOctets.setDescription("The total number of octets of data (including those in bad packets) received on the network (excluding framing bits but including FCS octets).")
_EtherHistoryPkts_Type = Counter32
_EtherHistoryPkts_Object = MibTableColumn
etherHistoryPkts = _EtherHistoryPkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 2, 1, 6),
    _EtherHistoryPkts_Type()
)
etherHistoryPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherHistoryPkts.setStatus("current")
if mibBuilder.loadTexts:
    etherHistoryPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    etherHistoryPkts.setDescription("The number of packets (including bad packets) received during this sampling interval.")
_EtherHistoryBroadcastPkts_Type = Counter32
_EtherHistoryBroadcastPkts_Object = MibTableColumn
etherHistoryBroadcastPkts = _EtherHistoryBroadcastPkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 2, 1, 7),
    _EtherHistoryBroadcastPkts_Type()
)
etherHistoryBroadcastPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherHistoryBroadcastPkts.setStatus("current")
if mibBuilder.loadTexts:
    etherHistoryBroadcastPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    etherHistoryBroadcastPkts.setDescription("The number of good packets received during this sampling interval that were directed to the broadcast address.")
_EtherHistoryMulticastPkts_Type = Counter32
_EtherHistoryMulticastPkts_Object = MibTableColumn
etherHistoryMulticastPkts = _EtherHistoryMulticastPkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 2, 1, 8),
    _EtherHistoryMulticastPkts_Type()
)
etherHistoryMulticastPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherHistoryMulticastPkts.setStatus("current")
if mibBuilder.loadTexts:
    etherHistoryMulticastPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    etherHistoryMulticastPkts.setDescription("The number of good packets received during this sampling interval that were directed to a multicast address. Note that this number does not include packets addressed to the broadcast address.")
_EtherHistoryCRCAlignErrors_Type = Counter32
_EtherHistoryCRCAlignErrors_Object = MibTableColumn
etherHistoryCRCAlignErrors = _EtherHistoryCRCAlignErrors_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 2, 1, 9),
    _EtherHistoryCRCAlignErrors_Type()
)
etherHistoryCRCAlignErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherHistoryCRCAlignErrors.setStatus("current")
if mibBuilder.loadTexts:
    etherHistoryCRCAlignErrors.setUnits("Packets")
if mibBuilder.loadTexts:
    etherHistoryCRCAlignErrors.setDescription("The number of packets received during this sampling interval that had a length (excluding framing bits but including FCS octets) between 64 and 1518 octets, inclusive, but had either a bad Frame Check Sequence (FCS) with an integral number of octets (FCS Error) or a bad FCS with a non-integral number of octets (Alignment Error).")
_EtherHistoryUndersizePkts_Type = Counter32
_EtherHistoryUndersizePkts_Object = MibTableColumn
etherHistoryUndersizePkts = _EtherHistoryUndersizePkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 2, 1, 10),
    _EtherHistoryUndersizePkts_Type()
)
etherHistoryUndersizePkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherHistoryUndersizePkts.setStatus("current")
if mibBuilder.loadTexts:
    etherHistoryUndersizePkts.setUnits("Packets")
if mibBuilder.loadTexts:
    etherHistoryUndersizePkts.setDescription("The number of packets received during this sampling interval that were less than 64 octets long (excluding framing bits but including FCS octets) and were otherwise well formed.")
_EtherHistoryOversizePkts_Type = Counter32
_EtherHistoryOversizePkts_Object = MibTableColumn
etherHistoryOversizePkts = _EtherHistoryOversizePkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 2, 1, 11),
    _EtherHistoryOversizePkts_Type()
)
etherHistoryOversizePkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherHistoryOversizePkts.setStatus("current")
if mibBuilder.loadTexts:
    etherHistoryOversizePkts.setUnits("Packets")
if mibBuilder.loadTexts:
    etherHistoryOversizePkts.setDescription("The number of packets received during this sampling interval that were longer than 1518 octets (excluding framing bits but including FCS octets) but were otherwise well formed.")
_EtherHistoryFragments_Type = Counter32
_EtherHistoryFragments_Object = MibTableColumn
etherHistoryFragments = _EtherHistoryFragments_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 2, 1, 12),
    _EtherHistoryFragments_Type()
)
etherHistoryFragments.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherHistoryFragments.setStatus("current")
if mibBuilder.loadTexts:
    etherHistoryFragments.setUnits("Packets")
if mibBuilder.loadTexts:
    etherHistoryFragments.setDescription("The total number of packets received during this sampling interval that were less than 64 octets in length (excluding framing bits but including FCS octets) had either a bad Frame Check Sequence (FCS) with an integral number of octets (FCS Error) or a bad FCS with a non-integral number of octets (Alignment Error). Note that it is entirely normal for etherHistoryFragments to increment. This is because it counts both runts (which are normal occurrences due to collisions) and noise hits.")
_EtherHistoryJabbers_Type = Counter32
_EtherHistoryJabbers_Object = MibTableColumn
etherHistoryJabbers = _EtherHistoryJabbers_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 2, 1, 13),
    _EtherHistoryJabbers_Type()
)
etherHistoryJabbers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherHistoryJabbers.setStatus("current")
if mibBuilder.loadTexts:
    etherHistoryJabbers.setUnits("Packets")
if mibBuilder.loadTexts:
    etherHistoryJabbers.setDescription("The number of packets received during this sampling interval that were longer than 1518 octets (excluding framing bits but including FCS octets), and had either a bad Frame Check Sequence (FCS) with an integral number of octets (FCS Error) or a bad FCS with a non-integral number of octets (Alignment Error). Note that this definition of jabber is different than the definition in IEEE-802.3 section 8.2.1.5 (10BASE5) and section 10.3.1.4 (10BASE2). These documents define jabber as the condition where any packet exceeds 20 ms. The allowed range to detect jabber is between 20 ms and 150 ms.")
_EtherHistoryCollisions_Type = Counter32
_EtherHistoryCollisions_Object = MibTableColumn
etherHistoryCollisions = _EtherHistoryCollisions_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 2, 1, 14),
    _EtherHistoryCollisions_Type()
)
etherHistoryCollisions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherHistoryCollisions.setStatus("current")
if mibBuilder.loadTexts:
    etherHistoryCollisions.setUnits("Collisions")
if mibBuilder.loadTexts:
    etherHistoryCollisions.setDescription("The best estimate of the total number of collisions on this Ethernet segment during this sampling interval. The value returned will depend on the location of the RMON probe. Section 8.2.1.3 (10BASE-5) and section 10.3.1.3 (10BASE-2) of IEEE standard 802.3 states that a station must detect a collision, in the receive mode, if three or more stations are transmitting simultaneously. A repeater port must detect a collision when two or more stations are transmitting simultaneously. Thus a probe placed on a repeater port could record more collisions than a probe connected to a station on the same segment would. Probe location plays a much smaller role when considering 10BASE-T. 14.2.1.4 (10BASE-T) of IEEE standard 802.3 defines a collision as the simultaneous presence of signals on the DO and RD circuits (transmitting and receiving at the same time). A 10BASE-T station can only detect collisions when it is transmitting. Thus probes placed on a station and a repeater, should report the same number of collisions. Note also that an RMON probe inside a repeater should ideally report collisions between the repeater and one or more other hosts (transmit collisions as defined by IEEE 802.3k) plus receiver collisions observed on any coax segments to which the repeater is connected.")


class _EtherHistoryUtilization_Type(Integer32):
    """Custom type etherHistoryUtilization based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10000),
    )


_EtherHistoryUtilization_Type.__name__ = "Integer32"
_EtherHistoryUtilization_Object = MibTableColumn
etherHistoryUtilization = _EtherHistoryUtilization_Object(
    (1, 3, 6, 1, 2, 1, 16, 2, 2, 1, 15),
    _EtherHistoryUtilization_Type()
)
etherHistoryUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherHistoryUtilization.setStatus("current")
if mibBuilder.loadTexts:
    etherHistoryUtilization.setDescription("The best estimate of the mean physical layer network utilization on this interface during this sampling interval, in hundredths of a percent.")
_Alarm_ObjectIdentity = ObjectIdentity
alarm = _Alarm_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 3)
)
_AlarmTable_Object = MibTable
alarmTable = _AlarmTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 3, 1)
)
if mibBuilder.loadTexts:
    alarmTable.setStatus("current")
if mibBuilder.loadTexts:
    alarmTable.setDescription("A list of alarm entries.")
_AlarmEntry_Object = MibTableRow
alarmEntry = _AlarmEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 3, 1, 1)
)
alarmEntry.setIndexNames(
    (0, "RMON-MIB", "alarmIndex"),
)
if mibBuilder.loadTexts:
    alarmEntry.setStatus("current")
if mibBuilder.loadTexts:
    alarmEntry.setDescription("A list of parameters that set up a periodic checking for alarm conditions. For example, an instance of the alarmValue object might be named alarmValue.8")


class _AlarmIndex_Type(Integer32):
    """Custom type alarmIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_AlarmIndex_Type.__name__ = "Integer32"
_AlarmIndex_Object = MibTableColumn
alarmIndex = _AlarmIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 3, 1, 1, 1),
    _AlarmIndex_Type()
)
alarmIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alarmIndex.setStatus("current")
if mibBuilder.loadTexts:
    alarmIndex.setDescription("An index that uniquely identifies an entry in the alarm table. Each such entry defines a diagnostic sample at a particular interval for an object on the device.")
_AlarmInterval_Type = Integer32
_AlarmInterval_Object = MibTableColumn
alarmInterval = _AlarmInterval_Object(
    (1, 3, 6, 1, 2, 1, 16, 3, 1, 1, 2),
    _AlarmInterval_Type()
)
alarmInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    alarmInterval.setStatus("current")
if mibBuilder.loadTexts:
    alarmInterval.setUnits("Seconds")
if mibBuilder.loadTexts:
    alarmInterval.setDescription("The interval in seconds over which the data is sampled and compared with the rising and falling thresholds. When setting this variable, care should be taken in the case of deltaValue sampling - the interval should be set short enough that the sampled variable is very unlikely to increase or decrease by more than 2^31 - 1 during a single sampling interval. This object may not be modified if the associated alarmStatus object is equal to valid(1).")
_AlarmVariable_Type = ObjectIdentifier
_AlarmVariable_Object = MibTableColumn
alarmVariable = _AlarmVariable_Object(
    (1, 3, 6, 1, 2, 1, 16, 3, 1, 1, 3),
    _AlarmVariable_Type()
)
alarmVariable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    alarmVariable.setStatus("current")
if mibBuilder.loadTexts:
    alarmVariable.setDescription("The object identifier of the particular variable to be sampled. Only variables that resolve to an ASN.1 primitive type of INTEGER (INTEGER, Integer32, Counter32, Counter64, Gauge, or TimeTicks) may be sampled. Because SNMP access control is articulated entirely in terms of the contents of MIB views, no access control mechanism exists that can restrict the value of this object to identify only those objects that exist in a particular MIB view. Because there is thus no acceptable means of restricting the read access that could be obtained through the alarm mechanism, the probe must only grant write access to this object in those views that have read access to all objects on the probe. During a set operation, if the supplied variable name is not available in the selected MIB view, a badValue error must be returned. If at any time the variable name of an established alarmEntry is no longer available in the selected MIB view, the probe must change the status of this alarmEntry to invalid(4). This object may not be modified if the associated alarmStatus object is equal to valid(1).")


class _AlarmSampleType_Type(Integer32):
    """Custom type alarmSampleType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("absoluteValue", 1),
          ("deltaValue", 2))
    )


_AlarmSampleType_Type.__name__ = "Integer32"
_AlarmSampleType_Object = MibTableColumn
alarmSampleType = _AlarmSampleType_Object(
    (1, 3, 6, 1, 2, 1, 16, 3, 1, 1, 4),
    _AlarmSampleType_Type()
)
alarmSampleType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    alarmSampleType.setStatus("current")
if mibBuilder.loadTexts:
    alarmSampleType.setDescription("The method of sampling the selected variable and calculating the value to be compared against the thresholds. If the value of this object is absoluteValue(1), the value of the selected variable will be compared directly with the thresholds at the end of the sampling interval. If the value of this object is deltaValue(2), the value of the selected variable at the last sample will be subtracted from the current value, and the difference compared with the thresholds. This object may not be modified if the associated alarmStatus object is equal to valid(1).")
_AlarmValue_Type = Integer32
_AlarmValue_Object = MibTableColumn
alarmValue = _AlarmValue_Object(
    (1, 3, 6, 1, 2, 1, 16, 3, 1, 1, 5),
    _AlarmValue_Type()
)
alarmValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alarmValue.setStatus("current")
if mibBuilder.loadTexts:
    alarmValue.setDescription("The value of the statistic during the last sampling period. For example, if the sample type is deltaValue, this value will be the difference between the samples at the beginning and end of the period. If the sample type is absoluteValue, this value will be the sampled value at the end of the period. This is the value that is compared with the rising and falling thresholds. The value during the current sampling period is not made available until the period is completed and will remain available until the next period completes.")


class _AlarmStartupAlarm_Type(Integer32):
    """Custom type alarmStartupAlarm based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("risingAlarm", 1),
          ("fallingAlarm", 2),
          ("risingOrFallingAlarm", 3))
    )


_AlarmStartupAlarm_Type.__name__ = "Integer32"
_AlarmStartupAlarm_Object = MibTableColumn
alarmStartupAlarm = _AlarmStartupAlarm_Object(
    (1, 3, 6, 1, 2, 1, 16, 3, 1, 1, 6),
    _AlarmStartupAlarm_Type()
)
alarmStartupAlarm.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    alarmStartupAlarm.setStatus("current")
if mibBuilder.loadTexts:
    alarmStartupAlarm.setDescription("The alarm that may be sent when this entry is first set to valid. If the first sample after this entry becomes valid is greater than or equal to the risingThreshold and alarmStartupAlarm is equal to risingAlarm(1) or risingOrFallingAlarm(3), then a single rising alarm will be generated. If the first sample after this entry becomes valid is less than or equal to the fallingThreshold and alarmStartupAlarm is equal to fallingAlarm(2) or risingOrFallingAlarm(3), then a single falling alarm will be generated. This object may not be modified if the associated alarmStatus object is equal to valid(1).")
_AlarmRisingThreshold_Type = Integer32
_AlarmRisingThreshold_Object = MibTableColumn
alarmRisingThreshold = _AlarmRisingThreshold_Object(
    (1, 3, 6, 1, 2, 1, 16, 3, 1, 1, 7),
    _AlarmRisingThreshold_Type()
)
alarmRisingThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    alarmRisingThreshold.setStatus("current")
if mibBuilder.loadTexts:
    alarmRisingThreshold.setDescription("A threshold for the sampled statistic. When the current sampled value is greater than or equal to this threshold, and the value at the last sampling interval was less than this threshold, a single event will be generated. A single event will also be generated if the first sample after this entry becomes valid is greater than or equal to this threshold and the associated alarmStartupAlarm is equal to risingAlarm(1) or risingOrFallingAlarm(3). After a rising event is generated, another such event will not be generated until the sampled value falls below this threshold and reaches the alarmFallingThreshold. This object may not be modified if the associated alarmStatus object is equal to valid(1).")
_AlarmFallingThreshold_Type = Integer32
_AlarmFallingThreshold_Object = MibTableColumn
alarmFallingThreshold = _AlarmFallingThreshold_Object(
    (1, 3, 6, 1, 2, 1, 16, 3, 1, 1, 8),
    _AlarmFallingThreshold_Type()
)
alarmFallingThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    alarmFallingThreshold.setStatus("current")
if mibBuilder.loadTexts:
    alarmFallingThreshold.setDescription("A threshold for the sampled statistic. When the current sampled value is less than or equal to this threshold, and the value at the last sampling interval was greater than this threshold, a single event will be generated. A single event will also be generated if the first sample after this entry becomes valid is less than or equal to this threshold and the associated alarmStartupAlarm is equal to fallingAlarm(2) or risingOrFallingAlarm(3). After a falling event is generated, another such event will not be generated until the sampled value rises above this threshold and reaches the alarmRisingThreshold. This object may not be modified if the associated alarmStatus object is equal to valid(1).")


class _AlarmRisingEventIndex_Type(Integer32):
    """Custom type alarmRisingEventIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_AlarmRisingEventIndex_Type.__name__ = "Integer32"
_AlarmRisingEventIndex_Object = MibTableColumn
alarmRisingEventIndex = _AlarmRisingEventIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 3, 1, 1, 9),
    _AlarmRisingEventIndex_Type()
)
alarmRisingEventIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    alarmRisingEventIndex.setStatus("current")
if mibBuilder.loadTexts:
    alarmRisingEventIndex.setDescription("The index of the eventEntry that is used when a rising threshold is crossed. The eventEntry identified by a particular value of this index is the same as identified by the same value of the eventIndex object. If there is no corresponding entry in the eventTable, then no association exists. In particular, if this value is zero, no associated event will be generated, as zero is not a valid event index. This object may not be modified if the associated alarmStatus object is equal to valid(1).")


class _AlarmFallingEventIndex_Type(Integer32):
    """Custom type alarmFallingEventIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_AlarmFallingEventIndex_Type.__name__ = "Integer32"
_AlarmFallingEventIndex_Object = MibTableColumn
alarmFallingEventIndex = _AlarmFallingEventIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 3, 1, 1, 10),
    _AlarmFallingEventIndex_Type()
)
alarmFallingEventIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    alarmFallingEventIndex.setStatus("current")
if mibBuilder.loadTexts:
    alarmFallingEventIndex.setDescription("The index of the eventEntry that is used when a falling threshold is crossed. The eventEntry identified by a particular value of this index is the same as identified by the same value of the eventIndex object. If there is no corresponding entry in the eventTable, then no association exists. In particular, if this value is zero, no associated event will be generated, as zero is not a valid event index. This object may not be modified if the associated alarmStatus object is equal to valid(1).")
_AlarmOwner_Type = OwnerString
_AlarmOwner_Object = MibTableColumn
alarmOwner = _AlarmOwner_Object(
    (1, 3, 6, 1, 2, 1, 16, 3, 1, 1, 11),
    _AlarmOwner_Type()
)
alarmOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    alarmOwner.setStatus("current")
if mibBuilder.loadTexts:
    alarmOwner.setDescription("The entity that configured this entry and is therefore using the resources assigned to it.")
_AlarmStatus_Type = EntryStatus
_AlarmStatus_Object = MibTableColumn
alarmStatus = _AlarmStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 3, 1, 1, 12),
    _AlarmStatus_Type()
)
alarmStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    alarmStatus.setStatus("current")
if mibBuilder.loadTexts:
    alarmStatus.setDescription("The status of this alarm entry.")
_Hosts_ObjectIdentity = ObjectIdentity
hosts = _Hosts_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 4)
)
_HostControlTable_Object = MibTable
hostControlTable = _HostControlTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 1)
)
if mibBuilder.loadTexts:
    hostControlTable.setStatus("current")
if mibBuilder.loadTexts:
    hostControlTable.setDescription("A list of host table control entries.")
_HostControlEntry_Object = MibTableRow
hostControlEntry = _HostControlEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 1, 1)
)
hostControlEntry.setIndexNames(
    (0, "RMON-MIB", "hostControlIndex"),
)
if mibBuilder.loadTexts:
    hostControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    hostControlEntry.setDescription("A list of parameters that set up the discovery of hosts on a particular interface and the collection of statistics about these hosts. For example, an instance of the hostControlTableSize object might be named hostControlTableSize.1")


class _HostControlIndex_Type(Integer32):
    """Custom type hostControlIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_HostControlIndex_Type.__name__ = "Integer32"
_HostControlIndex_Object = MibTableColumn
hostControlIndex = _HostControlIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 1, 1, 1),
    _HostControlIndex_Type()
)
hostControlIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostControlIndex.setStatus("current")
if mibBuilder.loadTexts:
    hostControlIndex.setDescription("An index that uniquely identifies an entry in the hostControl table. Each such entry defines a function that discovers hosts on a particular interface and places statistics about them in the hostTable and the hostTimeTable on behalf of this hostControlEntry.")
_HostControlDataSource_Type = ObjectIdentifier
_HostControlDataSource_Object = MibTableColumn
hostControlDataSource = _HostControlDataSource_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 1, 1, 2),
    _HostControlDataSource_Type()
)
hostControlDataSource.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hostControlDataSource.setStatus("current")
if mibBuilder.loadTexts:
    hostControlDataSource.setDescription("This object identifies the source of the data for this instance of the host function. This source can be any interface on this device. In order to identify a particular interface, this object shall identify the instance of the ifIndex object, defined in RFC 2233 [17], for the desired interface. For example, if an entry were to receive data from interface #1, this object would be set to ifIndex.1. The statistics in this group reflect all packets on the local network segment attached to the identified interface. An agent may or may not be able to tell if fundamental changes to the media of the interface have occurred and necessitate an invalidation of this entry. For example, a hot-pluggable ethernet card could be pulled out and replaced by a token-ring card. In such a case, if the agent has such knowledge of the change, it is recommended that it invalidate this entry. This object may not be modified if the associated hostControlStatus object is equal to valid(1).")
_HostControlTableSize_Type = Integer32
_HostControlTableSize_Object = MibTableColumn
hostControlTableSize = _HostControlTableSize_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 1, 1, 3),
    _HostControlTableSize_Type()
)
hostControlTableSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostControlTableSize.setStatus("current")
if mibBuilder.loadTexts:
    hostControlTableSize.setDescription("The number of hostEntries in the hostTable and the hostTimeTable associated with this hostControlEntry.")
_HostControlLastDeleteTime_Type = TimeTicks
_HostControlLastDeleteTime_Object = MibTableColumn
hostControlLastDeleteTime = _HostControlLastDeleteTime_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 1, 1, 4),
    _HostControlLastDeleteTime_Type()
)
hostControlLastDeleteTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostControlLastDeleteTime.setStatus("current")
if mibBuilder.loadTexts:
    hostControlLastDeleteTime.setDescription("The value of sysUpTime when the last entry was deleted from the portion of the hostTable associated with this hostControlEntry. If no deletions have occurred, this value shall be zero.")
_HostControlOwner_Type = OwnerString
_HostControlOwner_Object = MibTableColumn
hostControlOwner = _HostControlOwner_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 1, 1, 5),
    _HostControlOwner_Type()
)
hostControlOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hostControlOwner.setStatus("current")
if mibBuilder.loadTexts:
    hostControlOwner.setDescription("The entity that configured this entry and is therefore using the resources assigned to it.")
_HostControlStatus_Type = EntryStatus
_HostControlStatus_Object = MibTableColumn
hostControlStatus = _HostControlStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 1, 1, 6),
    _HostControlStatus_Type()
)
hostControlStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hostControlStatus.setStatus("current")
if mibBuilder.loadTexts:
    hostControlStatus.setDescription("The status of this hostControl entry. If this object is not equal to valid(1), all associated entries in the hostTable, hostTimeTable, and the hostTopNTable shall be deleted by the agent.")
_HostTable_Object = MibTable
hostTable = _HostTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 2)
)
if mibBuilder.loadTexts:
    hostTable.setStatus("current")
if mibBuilder.loadTexts:
    hostTable.setDescription("A list of host entries.")
_HostEntry_Object = MibTableRow
hostEntry = _HostEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 2, 1)
)
hostEntry.setIndexNames(
    (0, "RMON-MIB", "hostIndex"),
    (0, "RMON-MIB", "hostAddress"),
)
if mibBuilder.loadTexts:
    hostEntry.setStatus("current")
if mibBuilder.loadTexts:
    hostEntry.setDescription("A collection of statistics for a particular host that has been discovered on an interface of this device. For example, an instance of the hostOutBroadcastPkts object might be named hostOutBroadcastPkts.1.6.8.0.32.27.3.176")
_HostAddress_Type = OctetString
_HostAddress_Object = MibTableColumn
hostAddress = _HostAddress_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 2, 1, 1),
    _HostAddress_Type()
)
hostAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostAddress.setStatus("current")
if mibBuilder.loadTexts:
    hostAddress.setDescription("The physical address of this host.")


class _HostCreationOrder_Type(Integer32):
    """Custom type hostCreationOrder based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_HostCreationOrder_Type.__name__ = "Integer32"
_HostCreationOrder_Object = MibTableColumn
hostCreationOrder = _HostCreationOrder_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 2, 1, 2),
    _HostCreationOrder_Type()
)
hostCreationOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostCreationOrder.setStatus("current")
if mibBuilder.loadTexts:
    hostCreationOrder.setDescription("An index that defines the relative ordering of the creation time of hosts captured for a particular hostControlEntry. This index shall be between 1 and N, where N is the value of the associated hostControlTableSize. The ordering of the indexes is based on the order of each entry's insertion into the table, in which entries added earlier have a lower index value than entries added later. It is important to note that the order for a particular entry may change as an (earlier) entry is deleted from the table. Because this order may change, management stations should make use of the hostControlLastDeleteTime variable in the hostControlEntry associated with the relevant portion of the hostTable. By observing this variable, the management station may detect the circumstances where a previous association between a value of hostCreationOrder and a hostEntry may no longer hold.")


class _HostIndex_Type(Integer32):
    """Custom type hostIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_HostIndex_Type.__name__ = "Integer32"
_HostIndex_Object = MibTableColumn
hostIndex = _HostIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 2, 1, 3),
    _HostIndex_Type()
)
hostIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostIndex.setStatus("current")
if mibBuilder.loadTexts:
    hostIndex.setDescription("The set of collected host statistics of which this entry is a part. The set of hosts identified by a particular value of this index is associated with the hostControlEntry as identified by the same value of hostControlIndex.")
_HostInPkts_Type = Counter32
_HostInPkts_Object = MibTableColumn
hostInPkts = _HostInPkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 2, 1, 4),
    _HostInPkts_Type()
)
hostInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostInPkts.setStatus("current")
if mibBuilder.loadTexts:
    hostInPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    hostInPkts.setDescription("The number of good packets transmitted to this address since it was added to the hostTable.")
_HostOutPkts_Type = Counter32
_HostOutPkts_Object = MibTableColumn
hostOutPkts = _HostOutPkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 2, 1, 5),
    _HostOutPkts_Type()
)
hostOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    hostOutPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    hostOutPkts.setDescription("The number of packets, including bad packets, transmitted by this address since it was added to the hostTable.")
_HostInOctets_Type = Counter32
_HostInOctets_Object = MibTableColumn
hostInOctets = _HostInOctets_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 2, 1, 6),
    _HostInOctets_Type()
)
hostInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostInOctets.setStatus("current")
if mibBuilder.loadTexts:
    hostInOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    hostInOctets.setDescription("The number of octets transmitted to this address since it was added to the hostTable (excluding framing bits but including FCS octets), except for those octets in bad packets.")
_HostOutOctets_Type = Counter32
_HostOutOctets_Object = MibTableColumn
hostOutOctets = _HostOutOctets_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 2, 1, 7),
    _HostOutOctets_Type()
)
hostOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    hostOutOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    hostOutOctets.setDescription("The number of octets transmitted by this address since it was added to the hostTable (excluding framing bits but including FCS octets), including those octets in bad packets.")
_HostOutErrors_Type = Counter32
_HostOutErrors_Object = MibTableColumn
hostOutErrors = _HostOutErrors_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 2, 1, 8),
    _HostOutErrors_Type()
)
hostOutErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostOutErrors.setStatus("current")
if mibBuilder.loadTexts:
    hostOutErrors.setUnits("Packets")
if mibBuilder.loadTexts:
    hostOutErrors.setDescription("The number of bad packets transmitted by this address since this host was added to the hostTable.")
_HostOutBroadcastPkts_Type = Counter32
_HostOutBroadcastPkts_Object = MibTableColumn
hostOutBroadcastPkts = _HostOutBroadcastPkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 2, 1, 9),
    _HostOutBroadcastPkts_Type()
)
hostOutBroadcastPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostOutBroadcastPkts.setStatus("current")
if mibBuilder.loadTexts:
    hostOutBroadcastPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    hostOutBroadcastPkts.setDescription("The number of good packets transmitted by this address that were directed to the broadcast address since this host was added to the hostTable.")
_HostOutMulticastPkts_Type = Counter32
_HostOutMulticastPkts_Object = MibTableColumn
hostOutMulticastPkts = _HostOutMulticastPkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 2, 1, 10),
    _HostOutMulticastPkts_Type()
)
hostOutMulticastPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostOutMulticastPkts.setStatus("current")
if mibBuilder.loadTexts:
    hostOutMulticastPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    hostOutMulticastPkts.setDescription("The number of good packets transmitted by this address that were directed to a multicast address since this host was added to the hostTable. Note that this number does not include packets directed to the broadcast address.")
_HostTimeTable_Object = MibTable
hostTimeTable = _HostTimeTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 3)
)
if mibBuilder.loadTexts:
    hostTimeTable.setStatus("current")
if mibBuilder.loadTexts:
    hostTimeTable.setDescription("A list of time-ordered host table entries.")
_HostTimeEntry_Object = MibTableRow
hostTimeEntry = _HostTimeEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 3, 1)
)
hostTimeEntry.setIndexNames(
    (0, "RMON-MIB", "hostTimeIndex"),
    (0, "RMON-MIB", "hostTimeCreationOrder"),
)
if mibBuilder.loadTexts:
    hostTimeEntry.setStatus("current")
if mibBuilder.loadTexts:
    hostTimeEntry.setDescription("A collection of statistics for a particular host that has been discovered on an interface of this device. This collection includes the relative ordering of the creation time of this object. For example, an instance of the hostTimeOutBroadcastPkts object might be named hostTimeOutBroadcastPkts.1.687")
_HostTimeAddress_Type = OctetString
_HostTimeAddress_Object = MibTableColumn
hostTimeAddress = _HostTimeAddress_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 3, 1, 1),
    _HostTimeAddress_Type()
)
hostTimeAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostTimeAddress.setStatus("current")
if mibBuilder.loadTexts:
    hostTimeAddress.setDescription("The physical address of this host.")


class _HostTimeCreationOrder_Type(Integer32):
    """Custom type hostTimeCreationOrder based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_HostTimeCreationOrder_Type.__name__ = "Integer32"
_HostTimeCreationOrder_Object = MibTableColumn
hostTimeCreationOrder = _HostTimeCreationOrder_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 3, 1, 2),
    _HostTimeCreationOrder_Type()
)
hostTimeCreationOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostTimeCreationOrder.setStatus("current")
if mibBuilder.loadTexts:
    hostTimeCreationOrder.setDescription("An index that uniquely identifies an entry in the hostTime table among those entries associated with the same hostControlEntry. This index shall be between 1 and N, where N is the value of the associated hostControlTableSize. The ordering of the indexes is based on the order of each entry's insertion into the table, in which entries added earlier have a lower index value than entries added later. Thus the management station has the ability to learn of new entries added to this table without downloading the entire table. It is important to note that the index for a particular entry may change as an (earlier) entry is deleted from the table. Because this order may change, management stations should make use of the hostControlLastDeleteTime variable in the hostControlEntry associated with the relevant portion of the hostTimeTable. By observing this variable, the management station may detect the circumstances where a download of the table may have missed entries, and where a previous association between a value of hostTimeCreationOrder and a hostTimeEntry may no longer hold.")


class _HostTimeIndex_Type(Integer32):
    """Custom type hostTimeIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_HostTimeIndex_Type.__name__ = "Integer32"
_HostTimeIndex_Object = MibTableColumn
hostTimeIndex = _HostTimeIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 3, 1, 3),
    _HostTimeIndex_Type()
)
hostTimeIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostTimeIndex.setStatus("current")
if mibBuilder.loadTexts:
    hostTimeIndex.setDescription("The set of collected host statistics of which this entry is a part. The set of hosts identified by a particular value of this index is associated with the hostControlEntry as identified by the same value of hostControlIndex.")
_HostTimeInPkts_Type = Counter32
_HostTimeInPkts_Object = MibTableColumn
hostTimeInPkts = _HostTimeInPkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 3, 1, 4),
    _HostTimeInPkts_Type()
)
hostTimeInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostTimeInPkts.setStatus("current")
if mibBuilder.loadTexts:
    hostTimeInPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    hostTimeInPkts.setDescription("The number of good packets transmitted to this address since it was added to the hostTimeTable.")
_HostTimeOutPkts_Type = Counter32
_HostTimeOutPkts_Object = MibTableColumn
hostTimeOutPkts = _HostTimeOutPkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 3, 1, 5),
    _HostTimeOutPkts_Type()
)
hostTimeOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostTimeOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    hostTimeOutPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    hostTimeOutPkts.setDescription("The number of packets, including bad packets, transmitted by this address since it was added to the hostTimeTable.")
_HostTimeInOctets_Type = Counter32
_HostTimeInOctets_Object = MibTableColumn
hostTimeInOctets = _HostTimeInOctets_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 3, 1, 6),
    _HostTimeInOctets_Type()
)
hostTimeInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostTimeInOctets.setStatus("current")
if mibBuilder.loadTexts:
    hostTimeInOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    hostTimeInOctets.setDescription("The number of octets transmitted to this address since it was added to the hostTimeTable (excluding framing bits but including FCS octets), except for those octets in bad packets.")
_HostTimeOutOctets_Type = Counter32
_HostTimeOutOctets_Object = MibTableColumn
hostTimeOutOctets = _HostTimeOutOctets_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 3, 1, 7),
    _HostTimeOutOctets_Type()
)
hostTimeOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostTimeOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    hostTimeOutOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    hostTimeOutOctets.setDescription("The number of octets transmitted by this address since it was added to the hostTimeTable (excluding framing bits but including FCS octets), including those octets in bad packets.")
_HostTimeOutErrors_Type = Counter32
_HostTimeOutErrors_Object = MibTableColumn
hostTimeOutErrors = _HostTimeOutErrors_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 3, 1, 8),
    _HostTimeOutErrors_Type()
)
hostTimeOutErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostTimeOutErrors.setStatus("current")
if mibBuilder.loadTexts:
    hostTimeOutErrors.setUnits("Packets")
if mibBuilder.loadTexts:
    hostTimeOutErrors.setDescription("The number of bad packets transmitted by this address since this host was added to the hostTimeTable.")
_HostTimeOutBroadcastPkts_Type = Counter32
_HostTimeOutBroadcastPkts_Object = MibTableColumn
hostTimeOutBroadcastPkts = _HostTimeOutBroadcastPkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 3, 1, 9),
    _HostTimeOutBroadcastPkts_Type()
)
hostTimeOutBroadcastPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostTimeOutBroadcastPkts.setStatus("current")
if mibBuilder.loadTexts:
    hostTimeOutBroadcastPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    hostTimeOutBroadcastPkts.setDescription("The number of good packets transmitted by this address that were directed to the broadcast address since this host was added to the hostTimeTable.")
_HostTimeOutMulticastPkts_Type = Counter32
_HostTimeOutMulticastPkts_Object = MibTableColumn
hostTimeOutMulticastPkts = _HostTimeOutMulticastPkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 4, 3, 1, 10),
    _HostTimeOutMulticastPkts_Type()
)
hostTimeOutMulticastPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostTimeOutMulticastPkts.setStatus("current")
if mibBuilder.loadTexts:
    hostTimeOutMulticastPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    hostTimeOutMulticastPkts.setDescription("The number of good packets transmitted by this address that were directed to a multicast address since this host was added to the hostTimeTable. Note that this number does not include packets directed to the broadcast address.")
_HostTopN_ObjectIdentity = ObjectIdentity
hostTopN = _HostTopN_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 5)
)
_HostTopNControlTable_Object = MibTable
hostTopNControlTable = _HostTopNControlTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 5, 1)
)
if mibBuilder.loadTexts:
    hostTopNControlTable.setStatus("current")
if mibBuilder.loadTexts:
    hostTopNControlTable.setDescription("A list of top N host control entries.")
_HostTopNControlEntry_Object = MibTableRow
hostTopNControlEntry = _HostTopNControlEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 5, 1, 1)
)
hostTopNControlEntry.setIndexNames(
    (0, "RMON-MIB", "hostTopNControlIndex"),
)
if mibBuilder.loadTexts:
    hostTopNControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    hostTopNControlEntry.setDescription("A set of parameters that control the creation of a report of the top N hosts according to several metrics. For example, an instance of the hostTopNDuration object might be named hostTopNDuration.3")


class _HostTopNControlIndex_Type(Integer32):
    """Custom type hostTopNControlIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_HostTopNControlIndex_Type.__name__ = "Integer32"
_HostTopNControlIndex_Object = MibTableColumn
hostTopNControlIndex = _HostTopNControlIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 5, 1, 1, 1),
    _HostTopNControlIndex_Type()
)
hostTopNControlIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostTopNControlIndex.setStatus("current")
if mibBuilder.loadTexts:
    hostTopNControlIndex.setDescription("An index that uniquely identifies an entry in the hostTopNControl table. Each such entry defines one top N report prepared for one interface.")


class _HostTopNHostIndex_Type(Integer32):
    """Custom type hostTopNHostIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_HostTopNHostIndex_Type.__name__ = "Integer32"
_HostTopNHostIndex_Object = MibTableColumn
hostTopNHostIndex = _HostTopNHostIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 5, 1, 1, 2),
    _HostTopNHostIndex_Type()
)
hostTopNHostIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hostTopNHostIndex.setStatus("current")
if mibBuilder.loadTexts:
    hostTopNHostIndex.setDescription("The host table for which a top N report will be prepared on behalf of this entry. The host table identified by a particular value of this index is associated with the same host table as identified by the same value of hostIndex. This object may not be modified if the associated hostTopNStatus object is equal to valid(1).")


class _HostTopNRateBase_Type(Integer32):
    """Custom type hostTopNRateBase based on Integer32"""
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
        *(("hostTopNInPkts", 1),
          ("hostTopNOutPkts", 2),
          ("hostTopNInOctets", 3),
          ("hostTopNOutOctets", 4),
          ("hostTopNOutErrors", 5),
          ("hostTopNOutBroadcastPkts", 6),
          ("hostTopNOutMulticastPkts", 7))
    )


_HostTopNRateBase_Type.__name__ = "Integer32"
_HostTopNRateBase_Object = MibTableColumn
hostTopNRateBase = _HostTopNRateBase_Object(
    (1, 3, 6, 1, 2, 1, 16, 5, 1, 1, 3),
    _HostTopNRateBase_Type()
)
hostTopNRateBase.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hostTopNRateBase.setStatus("current")
if mibBuilder.loadTexts:
    hostTopNRateBase.setDescription("The variable for each host that the hostTopNRate variable is based upon. This object may not be modified if the associated hostTopNStatus object is equal to valid(1).")


class _HostTopNTimeRemaining_Type(Integer32):
    """Custom type hostTopNTimeRemaining based on Integer32"""
    defaultValue = 0


_HostTopNTimeRemaining_Type.__name__ = "Integer32"
_HostTopNTimeRemaining_Object = MibTableColumn
hostTopNTimeRemaining = _HostTopNTimeRemaining_Object(
    (1, 3, 6, 1, 2, 1, 16, 5, 1, 1, 4),
    _HostTopNTimeRemaining_Type()
)
hostTopNTimeRemaining.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hostTopNTimeRemaining.setStatus("current")
if mibBuilder.loadTexts:
    hostTopNTimeRemaining.setUnits("Seconds")
if mibBuilder.loadTexts:
    hostTopNTimeRemaining.setDescription("The number of seconds left in the report currently being collected. When this object is modified by the management station, a new collection is started, possibly aborting a currently running report. The new value is used as the requested duration of this report, which is loaded into the associated hostTopNDuration object. When this object is set to a non-zero value, any associated hostTopNEntries shall be made inaccessible by the monitor. While the value of this object is non-zero, it decrements by one per second until it reaches zero. During this time, all associated hostTopNEntries shall remain inaccessible. At the time that this object decrements to zero, the report is made accessible in the hostTopNTable. Thus, the hostTopN table needs to be created only at the end of the collection interval.")


class _HostTopNDuration_Type(Integer32):
    """Custom type hostTopNDuration based on Integer32"""
    defaultValue = 0


_HostTopNDuration_Type.__name__ = "Integer32"
_HostTopNDuration_Object = MibTableColumn
hostTopNDuration = _HostTopNDuration_Object(
    (1, 3, 6, 1, 2, 1, 16, 5, 1, 1, 5),
    _HostTopNDuration_Type()
)
hostTopNDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostTopNDuration.setStatus("current")
if mibBuilder.loadTexts:
    hostTopNDuration.setUnits("Seconds")
if mibBuilder.loadTexts:
    hostTopNDuration.setDescription("The number of seconds that this report has collected during the last sampling interval, or if this report is currently being collected, the number of seconds that this report is being collected during this sampling interval. When the associated hostTopNTimeRemaining object is set, this object shall be set by the probe to the same value and shall not be modified until the next time the hostTopNTimeRemaining is set. This value shall be zero if no reports have been requested for this hostTopNControlEntry.")


class _HostTopNRequestedSize_Type(Integer32):
    """Custom type hostTopNRequestedSize based on Integer32"""
    defaultValue = 10


_HostTopNRequestedSize_Type.__name__ = "Integer32"
_HostTopNRequestedSize_Object = MibTableColumn
hostTopNRequestedSize = _HostTopNRequestedSize_Object(
    (1, 3, 6, 1, 2, 1, 16, 5, 1, 1, 6),
    _HostTopNRequestedSize_Type()
)
hostTopNRequestedSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hostTopNRequestedSize.setStatus("current")
if mibBuilder.loadTexts:
    hostTopNRequestedSize.setDescription("The maximum number of hosts requested for the top N table. When this object is created or modified, the probe should set hostTopNGrantedSize as closely to this object as is possible for the particular probe implementation and available resources.")
_HostTopNGrantedSize_Type = Integer32
_HostTopNGrantedSize_Object = MibTableColumn
hostTopNGrantedSize = _HostTopNGrantedSize_Object(
    (1, 3, 6, 1, 2, 1, 16, 5, 1, 1, 7),
    _HostTopNGrantedSize_Type()
)
hostTopNGrantedSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostTopNGrantedSize.setStatus("current")
if mibBuilder.loadTexts:
    hostTopNGrantedSize.setDescription("The maximum number of hosts in the top N table. When the associated hostTopNRequestedSize object is created or modified, the probe should set this object as closely to the requested value as is possible for the particular implementation and available resources. The probe must not lower this value except as a result of a set to the associated hostTopNRequestedSize object. Hosts with the highest value of hostTopNRate shall be placed in this table in decreasing order of this rate until there is no more room or until there are no more hosts.")
_HostTopNStartTime_Type = TimeTicks
_HostTopNStartTime_Object = MibTableColumn
hostTopNStartTime = _HostTopNStartTime_Object(
    (1, 3, 6, 1, 2, 1, 16, 5, 1, 1, 8),
    _HostTopNStartTime_Type()
)
hostTopNStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostTopNStartTime.setStatus("current")
if mibBuilder.loadTexts:
    hostTopNStartTime.setDescription("The value of sysUpTime when this top N report was last started. In other words, this is the time that the associated hostTopNTimeRemaining object was modified to start the requested report.")
_HostTopNOwner_Type = OwnerString
_HostTopNOwner_Object = MibTableColumn
hostTopNOwner = _HostTopNOwner_Object(
    (1, 3, 6, 1, 2, 1, 16, 5, 1, 1, 9),
    _HostTopNOwner_Type()
)
hostTopNOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hostTopNOwner.setStatus("current")
if mibBuilder.loadTexts:
    hostTopNOwner.setDescription("The entity that configured this entry and is therefore using the resources assigned to it.")
_HostTopNStatus_Type = EntryStatus
_HostTopNStatus_Object = MibTableColumn
hostTopNStatus = _HostTopNStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 5, 1, 1, 10),
    _HostTopNStatus_Type()
)
hostTopNStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hostTopNStatus.setStatus("current")
if mibBuilder.loadTexts:
    hostTopNStatus.setDescription("The status of this hostTopNControl entry. If this object is not equal to valid(1), all associated hostTopNEntries shall be deleted by the agent.")
_HostTopNTable_Object = MibTable
hostTopNTable = _HostTopNTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 5, 2)
)
if mibBuilder.loadTexts:
    hostTopNTable.setStatus("current")
if mibBuilder.loadTexts:
    hostTopNTable.setDescription("A list of top N host entries.")
_HostTopNEntry_Object = MibTableRow
hostTopNEntry = _HostTopNEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 5, 2, 1)
)
hostTopNEntry.setIndexNames(
    (0, "RMON-MIB", "hostTopNReport"),
    (0, "RMON-MIB", "hostTopNIndex"),
)
if mibBuilder.loadTexts:
    hostTopNEntry.setStatus("current")
if mibBuilder.loadTexts:
    hostTopNEntry.setDescription("A set of statistics for a host that is part of a top N report. For example, an instance of the hostTopNRate object might be named hostTopNRate.3.10")


class _HostTopNReport_Type(Integer32):
    """Custom type hostTopNReport based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_HostTopNReport_Type.__name__ = "Integer32"
_HostTopNReport_Object = MibTableColumn
hostTopNReport = _HostTopNReport_Object(
    (1, 3, 6, 1, 2, 1, 16, 5, 2, 1, 1),
    _HostTopNReport_Type()
)
hostTopNReport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostTopNReport.setStatus("current")
if mibBuilder.loadTexts:
    hostTopNReport.setDescription("This object identifies the top N report of which this entry is a part. The set of hosts identified by a particular value of this object is part of the same report as identified by the same value of the hostTopNControlIndex object.")


class _HostTopNIndex_Type(Integer32):
    """Custom type hostTopNIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_HostTopNIndex_Type.__name__ = "Integer32"
_HostTopNIndex_Object = MibTableColumn
hostTopNIndex = _HostTopNIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 5, 2, 1, 2),
    _HostTopNIndex_Type()
)
hostTopNIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostTopNIndex.setStatus("current")
if mibBuilder.loadTexts:
    hostTopNIndex.setDescription("An index that uniquely identifies an entry in the hostTopN table among those in the same report. This index is between 1 and N, where N is the number of entries in this table. Increasing values of hostTopNIndex shall be assigned to entries with decreasing values of hostTopNRate until index N is assigned to the entry with the lowest value of hostTopNRate or there are no more hostTopNEntries.")
_HostTopNAddress_Type = OctetString
_HostTopNAddress_Object = MibTableColumn
hostTopNAddress = _HostTopNAddress_Object(
    (1, 3, 6, 1, 2, 1, 16, 5, 2, 1, 3),
    _HostTopNAddress_Type()
)
hostTopNAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostTopNAddress.setStatus("current")
if mibBuilder.loadTexts:
    hostTopNAddress.setDescription("The physical address of this host.")
_HostTopNRate_Type = Integer32
_HostTopNRate_Object = MibTableColumn
hostTopNRate = _HostTopNRate_Object(
    (1, 3, 6, 1, 2, 1, 16, 5, 2, 1, 4),
    _HostTopNRate_Type()
)
hostTopNRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hostTopNRate.setStatus("current")
if mibBuilder.loadTexts:
    hostTopNRate.setDescription("The amount of change in the selected variable during this sampling interval. The selected variable is this host's instance of the object selected by hostTopNRateBase.")
_Matrix_ObjectIdentity = ObjectIdentity
matrix = _Matrix_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 6)
)
_MatrixControlTable_Object = MibTable
matrixControlTable = _MatrixControlTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 1)
)
if mibBuilder.loadTexts:
    matrixControlTable.setStatus("current")
if mibBuilder.loadTexts:
    matrixControlTable.setDescription("A list of information entries for the traffic matrix on each interface.")
_MatrixControlEntry_Object = MibTableRow
matrixControlEntry = _MatrixControlEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 1, 1)
)
matrixControlEntry.setIndexNames(
    (0, "RMON-MIB", "matrixControlIndex"),
)
if mibBuilder.loadTexts:
    matrixControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    matrixControlEntry.setDescription("Information about a traffic matrix on a particular interface. For example, an instance of the matrixControlLastDeleteTime object might be named matrixControlLastDeleteTime.1")


class _MatrixControlIndex_Type(Integer32):
    """Custom type matrixControlIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MatrixControlIndex_Type.__name__ = "Integer32"
_MatrixControlIndex_Object = MibTableColumn
matrixControlIndex = _MatrixControlIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 1, 1, 1),
    _MatrixControlIndex_Type()
)
matrixControlIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    matrixControlIndex.setStatus("current")
if mibBuilder.loadTexts:
    matrixControlIndex.setDescription("An index that uniquely identifies an entry in the matrixControl table. Each such entry defines a function that discovers conversations on a particular interface and places statistics about them in the matrixSDTable and the matrixDSTable on behalf of this matrixControlEntry.")
_MatrixControlDataSource_Type = ObjectIdentifier
_MatrixControlDataSource_Object = MibTableColumn
matrixControlDataSource = _MatrixControlDataSource_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 1, 1, 2),
    _MatrixControlDataSource_Type()
)
matrixControlDataSource.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    matrixControlDataSource.setStatus("current")
if mibBuilder.loadTexts:
    matrixControlDataSource.setDescription("This object identifies the source of the data from which this entry creates a traffic matrix. This source can be any interface on this device. In order to identify a particular interface, this object shall identify the instance of the ifIndex object, defined in RFC 2233 [17], for the desired interface. For example, if an entry were to receive data from interface #1, this object would be set to ifIndex.1. The statistics in this group reflect all packets on the local network segment attached to the identified interface. An agent may or may not be able to tell if fundamental changes to the media of the interface have occurred and necessitate an invalidation of this entry. For example, a hot-pluggable ethernet card could be pulled out and replaced by a token-ring card. In such a case, if the agent has such knowledge of the change, it is recommended that it invalidate this entry. This object may not be modified if the associated matrixControlStatus object is equal to valid(1).")
_MatrixControlTableSize_Type = Integer32
_MatrixControlTableSize_Object = MibTableColumn
matrixControlTableSize = _MatrixControlTableSize_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 1, 1, 3),
    _MatrixControlTableSize_Type()
)
matrixControlTableSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    matrixControlTableSize.setStatus("current")
if mibBuilder.loadTexts:
    matrixControlTableSize.setDescription("The number of matrixSDEntries in the matrixSDTable for this interface. This must also be the value of the number of entries in the matrixDSTable for this interface.")
_MatrixControlLastDeleteTime_Type = TimeTicks
_MatrixControlLastDeleteTime_Object = MibTableColumn
matrixControlLastDeleteTime = _MatrixControlLastDeleteTime_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 1, 1, 4),
    _MatrixControlLastDeleteTime_Type()
)
matrixControlLastDeleteTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    matrixControlLastDeleteTime.setStatus("current")
if mibBuilder.loadTexts:
    matrixControlLastDeleteTime.setDescription("The value of sysUpTime when the last entry was deleted from the portion of the matrixSDTable or matrixDSTable associated with this matrixControlEntry. If no deletions have occurred, this value shall be zero.")
_MatrixControlOwner_Type = OwnerString
_MatrixControlOwner_Object = MibTableColumn
matrixControlOwner = _MatrixControlOwner_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 1, 1, 5),
    _MatrixControlOwner_Type()
)
matrixControlOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    matrixControlOwner.setStatus("current")
if mibBuilder.loadTexts:
    matrixControlOwner.setDescription("The entity that configured this entry and is therefore using the resources assigned to it.")
_MatrixControlStatus_Type = EntryStatus
_MatrixControlStatus_Object = MibTableColumn
matrixControlStatus = _MatrixControlStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 1, 1, 6),
    _MatrixControlStatus_Type()
)
matrixControlStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    matrixControlStatus.setStatus("current")
if mibBuilder.loadTexts:
    matrixControlStatus.setDescription("The status of this matrixControl entry. If this object is not equal to valid(1), all associated entries in the matrixSDTable and the matrixDSTable shall be deleted by the agent.")
_MatrixSDTable_Object = MibTable
matrixSDTable = _MatrixSDTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 2)
)
if mibBuilder.loadTexts:
    matrixSDTable.setStatus("current")
if mibBuilder.loadTexts:
    matrixSDTable.setDescription("A list of traffic matrix entries indexed by source and destination MAC address.")
_MatrixSDEntry_Object = MibTableRow
matrixSDEntry = _MatrixSDEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 2, 1)
)
matrixSDEntry.setIndexNames(
    (0, "RMON-MIB", "matrixSDIndex"),
    (0, "RMON-MIB", "matrixSDSourceAddress"),
    (0, "RMON-MIB", "matrixSDDestAddress"),
)
if mibBuilder.loadTexts:
    matrixSDEntry.setStatus("current")
if mibBuilder.loadTexts:
    matrixSDEntry.setDescription("A collection of statistics for communications between two addresses on a particular interface. For example, an instance of the matrixSDPkts object might be named matrixSDPkts.1.6.8.0.32.27.3.176.6.8.0.32.10.8.113")
_MatrixSDSourceAddress_Type = OctetString
_MatrixSDSourceAddress_Object = MibTableColumn
matrixSDSourceAddress = _MatrixSDSourceAddress_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 2, 1, 1),
    _MatrixSDSourceAddress_Type()
)
matrixSDSourceAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    matrixSDSourceAddress.setStatus("current")
if mibBuilder.loadTexts:
    matrixSDSourceAddress.setDescription("The source physical address.")
_MatrixSDDestAddress_Type = OctetString
_MatrixSDDestAddress_Object = MibTableColumn
matrixSDDestAddress = _MatrixSDDestAddress_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 2, 1, 2),
    _MatrixSDDestAddress_Type()
)
matrixSDDestAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    matrixSDDestAddress.setStatus("current")
if mibBuilder.loadTexts:
    matrixSDDestAddress.setDescription("The destination physical address.")


class _MatrixSDIndex_Type(Integer32):
    """Custom type matrixSDIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MatrixSDIndex_Type.__name__ = "Integer32"
_MatrixSDIndex_Object = MibTableColumn
matrixSDIndex = _MatrixSDIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 2, 1, 3),
    _MatrixSDIndex_Type()
)
matrixSDIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    matrixSDIndex.setStatus("current")
if mibBuilder.loadTexts:
    matrixSDIndex.setDescription("The set of collected matrix statistics of which this entry is a part. The set of matrix statistics identified by a particular value of this index is associated with the same matrixControlEntry as identified by the same value of matrixControlIndex.")
_MatrixSDPkts_Type = Counter32
_MatrixSDPkts_Object = MibTableColumn
matrixSDPkts = _MatrixSDPkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 2, 1, 4),
    _MatrixSDPkts_Type()
)
matrixSDPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    matrixSDPkts.setStatus("current")
if mibBuilder.loadTexts:
    matrixSDPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    matrixSDPkts.setDescription("The number of packets transmitted from the source address to the destination address (this number includes bad packets).")
_MatrixSDOctets_Type = Counter32
_MatrixSDOctets_Object = MibTableColumn
matrixSDOctets = _MatrixSDOctets_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 2, 1, 5),
    _MatrixSDOctets_Type()
)
matrixSDOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    matrixSDOctets.setStatus("current")
if mibBuilder.loadTexts:
    matrixSDOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    matrixSDOctets.setDescription("The number of octets (excluding framing bits but including FCS octets) contained in all packets transmitted from the source address to the destination address.")
_MatrixSDErrors_Type = Counter32
_MatrixSDErrors_Object = MibTableColumn
matrixSDErrors = _MatrixSDErrors_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 2, 1, 6),
    _MatrixSDErrors_Type()
)
matrixSDErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    matrixSDErrors.setStatus("current")
if mibBuilder.loadTexts:
    matrixSDErrors.setUnits("Packets")
if mibBuilder.loadTexts:
    matrixSDErrors.setDescription("The number of bad packets transmitted from the source address to the destination address.")
_MatrixDSTable_Object = MibTable
matrixDSTable = _MatrixDSTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 3)
)
if mibBuilder.loadTexts:
    matrixDSTable.setStatus("current")
if mibBuilder.loadTexts:
    matrixDSTable.setDescription("A list of traffic matrix entries indexed by destination and source MAC address.")
_MatrixDSEntry_Object = MibTableRow
matrixDSEntry = _MatrixDSEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 3, 1)
)
matrixDSEntry.setIndexNames(
    (0, "RMON-MIB", "matrixDSIndex"),
    (0, "RMON-MIB", "matrixDSDestAddress"),
    (0, "RMON-MIB", "matrixDSSourceAddress"),
)
if mibBuilder.loadTexts:
    matrixDSEntry.setStatus("current")
if mibBuilder.loadTexts:
    matrixDSEntry.setDescription("A collection of statistics for communications between two addresses on a particular interface. For example, an instance of the matrixSDPkts object might be named matrixSDPkts.1.6.8.0.32.10.8.113.6.8.0.32.27.3.176")
_MatrixDSSourceAddress_Type = OctetString
_MatrixDSSourceAddress_Object = MibTableColumn
matrixDSSourceAddress = _MatrixDSSourceAddress_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 3, 1, 1),
    _MatrixDSSourceAddress_Type()
)
matrixDSSourceAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    matrixDSSourceAddress.setStatus("current")
if mibBuilder.loadTexts:
    matrixDSSourceAddress.setDescription("The source physical address.")
_MatrixDSDestAddress_Type = OctetString
_MatrixDSDestAddress_Object = MibTableColumn
matrixDSDestAddress = _MatrixDSDestAddress_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 3, 1, 2),
    _MatrixDSDestAddress_Type()
)
matrixDSDestAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    matrixDSDestAddress.setStatus("current")
if mibBuilder.loadTexts:
    matrixDSDestAddress.setDescription("The destination physical address.")


class _MatrixDSIndex_Type(Integer32):
    """Custom type matrixDSIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MatrixDSIndex_Type.__name__ = "Integer32"
_MatrixDSIndex_Object = MibTableColumn
matrixDSIndex = _MatrixDSIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 3, 1, 3),
    _MatrixDSIndex_Type()
)
matrixDSIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    matrixDSIndex.setStatus("current")
if mibBuilder.loadTexts:
    matrixDSIndex.setDescription("The set of collected matrix statistics of which this entry is a part. The set of matrix statistics identified by a particular value of this index is associated with the same matrixControlEntry as identified by the same value of matrixControlIndex.")
_MatrixDSPkts_Type = Counter32
_MatrixDSPkts_Object = MibTableColumn
matrixDSPkts = _MatrixDSPkts_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 3, 1, 4),
    _MatrixDSPkts_Type()
)
matrixDSPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    matrixDSPkts.setStatus("current")
if mibBuilder.loadTexts:
    matrixDSPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    matrixDSPkts.setDescription("The number of packets transmitted from the source address to the destination address (this number includes bad packets).")
_MatrixDSOctets_Type = Counter32
_MatrixDSOctets_Object = MibTableColumn
matrixDSOctets = _MatrixDSOctets_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 3, 1, 5),
    _MatrixDSOctets_Type()
)
matrixDSOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    matrixDSOctets.setStatus("current")
if mibBuilder.loadTexts:
    matrixDSOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    matrixDSOctets.setDescription("The number of octets (excluding framing bits but including FCS octets) contained in all packets transmitted from the source address to the destination address.")
_MatrixDSErrors_Type = Counter32
_MatrixDSErrors_Object = MibTableColumn
matrixDSErrors = _MatrixDSErrors_Object(
    (1, 3, 6, 1, 2, 1, 16, 6, 3, 1, 6),
    _MatrixDSErrors_Type()
)
matrixDSErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    matrixDSErrors.setStatus("current")
if mibBuilder.loadTexts:
    matrixDSErrors.setUnits("Packets")
if mibBuilder.loadTexts:
    matrixDSErrors.setDescription("The number of bad packets transmitted from the source address to the destination address.")
_Filter_ObjectIdentity = ObjectIdentity
filter = _Filter_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 7)
)
_FilterTable_Object = MibTable
filterTable = _FilterTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 1)
)
if mibBuilder.loadTexts:
    filterTable.setStatus("current")
if mibBuilder.loadTexts:
    filterTable.setDescription("A list of packet filter entries.")
_FilterEntry_Object = MibTableRow
filterEntry = _FilterEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 1, 1)
)
filterEntry.setIndexNames(
    (0, "RMON-MIB", "filterIndex"),
)
if mibBuilder.loadTexts:
    filterEntry.setStatus("current")
if mibBuilder.loadTexts:
    filterEntry.setDescription("A set of parameters for a packet filter applied on a particular interface. As an example, an instance of the filterPktData object might be named filterPktData.12")


class _FilterIndex_Type(Integer32):
    """Custom type filterIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_FilterIndex_Type.__name__ = "Integer32"
_FilterIndex_Object = MibTableColumn
filterIndex = _FilterIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 1, 1, 1),
    _FilterIndex_Type()
)
filterIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    filterIndex.setStatus("current")
if mibBuilder.loadTexts:
    filterIndex.setDescription("An index that uniquely identifies an entry in the filter table. Each such entry defines one filter that is to be applied to every packet received on an interface.")


class _FilterChannelIndex_Type(Integer32):
    """Custom type filterChannelIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_FilterChannelIndex_Type.__name__ = "Integer32"
_FilterChannelIndex_Object = MibTableColumn
filterChannelIndex = _FilterChannelIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 1, 1, 2),
    _FilterChannelIndex_Type()
)
filterChannelIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    filterChannelIndex.setStatus("current")
if mibBuilder.loadTexts:
    filterChannelIndex.setDescription("This object identifies the channel of which this filter is a part. The filters identified by a particular value of this object are associated with the same channel as identified by the same value of the channelIndex object.")


class _FilterPktDataOffset_Type(Integer32):
    """Custom type filterPktDataOffset based on Integer32"""
    defaultValue = 0


_FilterPktDataOffset_Type.__name__ = "Integer32"
_FilterPktDataOffset_Object = MibTableColumn
filterPktDataOffset = _FilterPktDataOffset_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 1, 1, 3),
    _FilterPktDataOffset_Type()
)
filterPktDataOffset.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    filterPktDataOffset.setStatus("current")
if mibBuilder.loadTexts:
    filterPktDataOffset.setUnits("Octets")
if mibBuilder.loadTexts:
    filterPktDataOffset.setDescription("The offset from the beginning of each packet where a match of packet data will be attempted. This offset is measured from the point in the physical layer packet after the framing bits, if any. For example, in an Ethernet frame, this point is at the beginning of the destination MAC address. This object may not be modified if the associated filterStatus object is equal to valid(1).")
_FilterPktData_Type = OctetString
_FilterPktData_Object = MibTableColumn
filterPktData = _FilterPktData_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 1, 1, 4),
    _FilterPktData_Type()
)
filterPktData.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    filterPktData.setStatus("current")
if mibBuilder.loadTexts:
    filterPktData.setDescription("The data that is to be matched with the input packet. For each packet received, this filter and the accompanying filterPktDataMask and filterPktDataNotMask will be adjusted for the offset. The only bits relevant to this match algorithm are those that have the corresponding filterPktDataMask bit equal to one. The following three rules are then applied to every packet: (1) If the packet is too short and does not have data corresponding to part of the filterPktData, the packet will fail this data match. (2) For each relevant bit from the packet with the corresponding filterPktDataNotMask bit set to zero, if the bit from the packet is not equal to the corresponding bit from the filterPktData, then the packet will fail this data match. (3) If for every relevant bit from the packet with the corresponding filterPktDataNotMask bit set to one, the bit from the packet is equal to the corresponding bit from the filterPktData, then the packet will fail this data match. Any packets that have not failed any of the three matches above have passed this data match. In particular, a zero length filter will match any packet. This object may not be modified if the associated filterStatus object is equal to valid(1).")
_FilterPktDataMask_Type = OctetString
_FilterPktDataMask_Object = MibTableColumn
filterPktDataMask = _FilterPktDataMask_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 1, 1, 5),
    _FilterPktDataMask_Type()
)
filterPktDataMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    filterPktDataMask.setStatus("current")
if mibBuilder.loadTexts:
    filterPktDataMask.setDescription("The mask that is applied to the match process. After adjusting this mask for the offset, only those bits in the received packet that correspond to bits set in this mask are relevant for further processing by the match algorithm. The offset is applied to filterPktDataMask in the same way it is applied to the filter. For the purposes of the matching algorithm, if the associated filterPktData object is longer than this mask, this mask is conceptually extended with '1' bits until it reaches the length of the filterPktData object. This object may not be modified if the associated filterStatus object is equal to valid(1).")
_FilterPktDataNotMask_Type = OctetString
_FilterPktDataNotMask_Object = MibTableColumn
filterPktDataNotMask = _FilterPktDataNotMask_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 1, 1, 6),
    _FilterPktDataNotMask_Type()
)
filterPktDataNotMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    filterPktDataNotMask.setStatus("current")
if mibBuilder.loadTexts:
    filterPktDataNotMask.setDescription("The inversion mask that is applied to the match process. After adjusting this mask for the offset, those relevant bits in the received packet that correspond to bits cleared in this mask must all be equal to their corresponding bits in the filterPktData object for the packet to be accepted. In addition, at least one of those relevant bits in the received packet that correspond to bits set in this mask must be different to its corresponding bit in the filterPktData object. For the purposes of the matching algorithm, if the associated filterPktData object is longer than this mask, this mask is conceptually extended with '0' bits until it reaches the length of the filterPktData object. This object may not be modified if the associated filterStatus object is equal to valid(1).")
_FilterPktStatus_Type = Integer32
_FilterPktStatus_Object = MibTableColumn
filterPktStatus = _FilterPktStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 1, 1, 7),
    _FilterPktStatus_Type()
)
filterPktStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    filterPktStatus.setStatus("current")
if mibBuilder.loadTexts:
    filterPktStatus.setDescription("The status that is to be matched with the input packet. The only bits relevant to this match algorithm are those that have the corresponding filterPktStatusMask bit equal to one. The following two rules are then applied to every packet: (1) For each relevant bit from the packet status with the corresponding filterPktStatusNotMask bit set to zero, if the bit from the packet status is not equal to the corresponding bit from the filterPktStatus, then the packet will fail this status match. (2) If for every relevant bit from the packet status with the corresponding filterPktStatusNotMask bit set to one, the bit from the packet status is equal to the corresponding bit from the filterPktStatus, then the packet will fail this status match. Any packets that have not failed either of the two matches above have passed this status match. In particular, a zero length status filter will match any packet's status. The value of the packet status is a sum. This sum initially takes the value zero. Then, for each error, E, that has been discovered in this packet, 2 raised to a value representing E is added to the sum. The errors and the bits that represent them are dependent on the media type of the interface that this channel is receiving packets from. The errors defined for a packet captured off of an Ethernet interface are as follows: bit # Error 0 Packet is longer than 1518 octets 1 Packet is shorter than 64 octets 2 Packet experienced a CRC or Alignment error For example, an Ethernet fragment would have a value of 6 (2^1 + 2^2). As this MIB is expanded to new media types, this object will have other media-specific errors defined. For the purposes of this status matching algorithm, if the packet status is longer than this filterPktStatus object, this object is conceptually extended with '0' bits until it reaches the size of the packet status. This object may not be modified if the associated filterStatus object is equal to valid(1).")
_FilterPktStatusMask_Type = Integer32
_FilterPktStatusMask_Object = MibTableColumn
filterPktStatusMask = _FilterPktStatusMask_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 1, 1, 8),
    _FilterPktStatusMask_Type()
)
filterPktStatusMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    filterPktStatusMask.setStatus("current")
if mibBuilder.loadTexts:
    filterPktStatusMask.setDescription("The mask that is applied to the status match process. Only those bits in the received packet that correspond to bits set in this mask are relevant for further processing by the status match algorithm. For the purposes of the matching algorithm, if the associated filterPktStatus object is longer than this mask, this mask is conceptually extended with '1' bits until it reaches the size of the filterPktStatus. In addition, if a packet status is longer than this mask, this mask is conceptually extended with '0' bits until it reaches the size of the packet status. This object may not be modified if the associated filterStatus object is equal to valid(1).")
_FilterPktStatusNotMask_Type = Integer32
_FilterPktStatusNotMask_Object = MibTableColumn
filterPktStatusNotMask = _FilterPktStatusNotMask_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 1, 1, 9),
    _FilterPktStatusNotMask_Type()
)
filterPktStatusNotMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    filterPktStatusNotMask.setStatus("current")
if mibBuilder.loadTexts:
    filterPktStatusNotMask.setDescription("The inversion mask that is applied to the status match process. Those relevant bits in the received packet status that correspond to bits cleared in this mask must all be equal to their corresponding bits in the filterPktStatus object for the packet to be accepted. In addition, at least one of those relevant bits in the received packet status that correspond to bits set in this mask must be different to its corresponding bit in the filterPktStatus object for the packet to be accepted. For the purposes of the matching algorithm, if the associated filterPktStatus object or a packet status is longer than this mask, this mask is conceptually extended with '0' bits until it reaches the longer of the lengths of the filterPktStatus object and the packet status. This object may not be modified if the associated filterStatus object is equal to valid(1).")
_FilterOwner_Type = OwnerString
_FilterOwner_Object = MibTableColumn
filterOwner = _FilterOwner_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 1, 1, 10),
    _FilterOwner_Type()
)
filterOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    filterOwner.setStatus("current")
if mibBuilder.loadTexts:
    filterOwner.setDescription("The entity that configured this entry and is therefore using the resources assigned to it.")
_FilterStatus_Type = EntryStatus
_FilterStatus_Object = MibTableColumn
filterStatus = _FilterStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 1, 1, 11),
    _FilterStatus_Type()
)
filterStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    filterStatus.setStatus("current")
if mibBuilder.loadTexts:
    filterStatus.setDescription("The status of this filter entry.")
_ChannelTable_Object = MibTable
channelTable = _ChannelTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 2)
)
if mibBuilder.loadTexts:
    channelTable.setStatus("current")
if mibBuilder.loadTexts:
    channelTable.setDescription("A list of packet channel entries.")
_ChannelEntry_Object = MibTableRow
channelEntry = _ChannelEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 2, 1)
)
channelEntry.setIndexNames(
    (0, "RMON-MIB", "channelIndex"),
)
if mibBuilder.loadTexts:
    channelEntry.setStatus("current")
if mibBuilder.loadTexts:
    channelEntry.setDescription("A set of parameters for a packet channel applied on a particular interface. As an example, an instance of the channelMatches object might be named channelMatches.3")


class _ChannelIndex_Type(Integer32):
    """Custom type channelIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_ChannelIndex_Type.__name__ = "Integer32"
_ChannelIndex_Object = MibTableColumn
channelIndex = _ChannelIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 2, 1, 1),
    _ChannelIndex_Type()
)
channelIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    channelIndex.setStatus("current")
if mibBuilder.loadTexts:
    channelIndex.setDescription("An index that uniquely identifies an entry in the channel table. Each such entry defines one channel, a logical data and event stream. It is suggested that before creating a channel, an application should scan all instances of the filterChannelIndex object to make sure that there are no pre-existing filters that would be inadvertently be linked to the channel.")


class _ChannelIfIndex_Type(Integer32):
    """Custom type channelIfIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_ChannelIfIndex_Type.__name__ = "Integer32"
_ChannelIfIndex_Object = MibTableColumn
channelIfIndex = _ChannelIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 2, 1, 2),
    _ChannelIfIndex_Type()
)
channelIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    channelIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    channelIfIndex.setDescription("The value of this object uniquely identifies the interface on this remote network monitoring device to which the associated filters are applied to allow data into this channel. The interface identified by a particular value of this object is the same interface as identified by the same value of the ifIndex object, defined in RFC 2233 [17]. The filters in this group are applied to all packets on the local network segment attached to the identified interface. An agent may or may not be able to tell if fundamental changes to the media of the interface have occurred and necessitate an invalidation of this entry. For example, a hot-pluggable ethernet card could be pulled out and replaced by a token-ring card. In such a case, if the agent has such knowledge of the change, it is recommended that it invalidate this entry. This object may not be modified if the associated channelStatus object is equal to valid(1).")


class _ChannelAcceptType_Type(Integer32):
    """Custom type channelAcceptType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("acceptMatched", 1),
          ("acceptFailed", 2))
    )


_ChannelAcceptType_Type.__name__ = "Integer32"
_ChannelAcceptType_Object = MibTableColumn
channelAcceptType = _ChannelAcceptType_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 2, 1, 3),
    _ChannelAcceptType_Type()
)
channelAcceptType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    channelAcceptType.setStatus("current")
if mibBuilder.loadTexts:
    channelAcceptType.setDescription("This object controls the action of the filters associated with this channel. If this object is equal to acceptMatched(1), packets will be accepted to this channel if they are accepted by both the packet data and packet status matches of an associated filter. If this object is equal to acceptFailed(2), packets will be accepted to this channel only if they fail either the packet data match or the packet status match of each of the associated filters. In particular, a channel with no associated filters will match no packets if set to acceptMatched(1) case and will match all packets in the acceptFailed(2) case. This object may not be modified if the associated channelStatus object is equal to valid(1).")


class _ChannelDataControl_Type(Integer32):
    """Custom type channelDataControl based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("on", 1),
          ("off", 2))
    )


_ChannelDataControl_Type.__name__ = "Integer32"
_ChannelDataControl_Object = MibTableColumn
channelDataControl = _ChannelDataControl_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 2, 1, 4),
    _ChannelDataControl_Type()
)
channelDataControl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    channelDataControl.setStatus("current")
if mibBuilder.loadTexts:
    channelDataControl.setDescription("This object controls the flow of data through this channel. If this object is on(1), data, status and events flow through this channel. If this object is off(2), data, status and events will not flow through this channel.")


class _ChannelTurnOnEventIndex_Type(Integer32):
    """Custom type channelTurnOnEventIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_ChannelTurnOnEventIndex_Type.__name__ = "Integer32"
_ChannelTurnOnEventIndex_Object = MibTableColumn
channelTurnOnEventIndex = _ChannelTurnOnEventIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 2, 1, 5),
    _ChannelTurnOnEventIndex_Type()
)
channelTurnOnEventIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    channelTurnOnEventIndex.setStatus("current")
if mibBuilder.loadTexts:
    channelTurnOnEventIndex.setDescription("The value of this object identifies the event that is configured to turn the associated channelDataControl from off to on when the event is generated. The event identified by a particular value of this object is the same event as identified by the same value of the eventIndex object. If there is no corresponding entry in the eventTable, then no association exists. In fact, if no event is intended for this channel, channelTurnOnEventIndex must be set to zero, a non-existent event index. This object may not be modified if the associated channelStatus object is equal to valid(1).")


class _ChannelTurnOffEventIndex_Type(Integer32):
    """Custom type channelTurnOffEventIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_ChannelTurnOffEventIndex_Type.__name__ = "Integer32"
_ChannelTurnOffEventIndex_Object = MibTableColumn
channelTurnOffEventIndex = _ChannelTurnOffEventIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 2, 1, 6),
    _ChannelTurnOffEventIndex_Type()
)
channelTurnOffEventIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    channelTurnOffEventIndex.setStatus("current")
if mibBuilder.loadTexts:
    channelTurnOffEventIndex.setDescription("The value of this object identifies the event that is configured to turn the associated channelDataControl from on to off when the event is generated. The event identified by a particular value of this object is the same event as identified by the same value of the eventIndex object. If there is no corresponding entry in the eventTable, then no association exists. In fact, if no event is intended for this channel, channelTurnOffEventIndex must be set to zero, a non-existent event index. This object may not be modified if the associated channelStatus object is equal to valid(1).")


class _ChannelEventIndex_Type(Integer32):
    """Custom type channelEventIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_ChannelEventIndex_Type.__name__ = "Integer32"
_ChannelEventIndex_Object = MibTableColumn
channelEventIndex = _ChannelEventIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 2, 1, 7),
    _ChannelEventIndex_Type()
)
channelEventIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    channelEventIndex.setStatus("current")
if mibBuilder.loadTexts:
    channelEventIndex.setDescription("The value of this object identifies the event that is configured to be generated when the associated channelDataControl is on and a packet is matched. The event identified by a particular value of this object is the same event as identified by the same value of the eventIndex object. If there is no corresponding entry in the eventTable, then no association exists. In fact, if no event is intended for this channel, channelEventIndex must be set to zero, a non-existent event index. This object may not be modified if the associated channelStatus object is equal to valid(1).")


class _ChannelEventStatus_Type(Integer32):
    """Custom type channelEventStatus based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("eventReady", 1),
          ("eventFired", 2),
          ("eventAlwaysReady", 3))
    )


_ChannelEventStatus_Type.__name__ = "Integer32"
_ChannelEventStatus_Object = MibTableColumn
channelEventStatus = _ChannelEventStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 2, 1, 8),
    _ChannelEventStatus_Type()
)
channelEventStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    channelEventStatus.setStatus("current")
if mibBuilder.loadTexts:
    channelEventStatus.setDescription("The event status of this channel. If this channel is configured to generate events when packets are matched, a means of controlling the flow of those events is often needed. When this object is equal to eventReady(1), a single event may be generated, after which this object will be set by the probe to eventFired(2). While in the eventFired(2) state, no events will be generated until the object is modified to eventReady(1) (or eventAlwaysReady(3)). The management station can thus easily respond to a notification of an event by re-enabling this object. If the management station wishes to disable this flow control and allow events to be generated at will, this object may be set to eventAlwaysReady(3). Disabling the flow control is discouraged as it can result in high network traffic or other performance problems.")
_ChannelMatches_Type = Counter32
_ChannelMatches_Object = MibTableColumn
channelMatches = _ChannelMatches_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 2, 1, 9),
    _ChannelMatches_Type()
)
channelMatches.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    channelMatches.setStatus("current")
if mibBuilder.loadTexts:
    channelMatches.setUnits("Packets")
if mibBuilder.loadTexts:
    channelMatches.setDescription("The number of times this channel has matched a packet. Note that this object is updated even when channelDataControl is set to off.")


class _ChannelDescription_Type(DisplayString):
    """Custom type channelDescription based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 127),
    )


_ChannelDescription_Type.__name__ = "DisplayString"
_ChannelDescription_Object = MibTableColumn
channelDescription = _ChannelDescription_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 2, 1, 10),
    _ChannelDescription_Type()
)
channelDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    channelDescription.setStatus("current")
if mibBuilder.loadTexts:
    channelDescription.setDescription("A comment describing this channel.")
_ChannelOwner_Type = OwnerString
_ChannelOwner_Object = MibTableColumn
channelOwner = _ChannelOwner_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 2, 1, 11),
    _ChannelOwner_Type()
)
channelOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    channelOwner.setStatus("current")
if mibBuilder.loadTexts:
    channelOwner.setDescription("The entity that configured this entry and is therefore using the resources assigned to it.")
_ChannelStatus_Type = EntryStatus
_ChannelStatus_Object = MibTableColumn
channelStatus = _ChannelStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 7, 2, 1, 12),
    _ChannelStatus_Type()
)
channelStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    channelStatus.setStatus("current")
if mibBuilder.loadTexts:
    channelStatus.setDescription("The status of this channel entry.")
_Capture_ObjectIdentity = ObjectIdentity
capture = _Capture_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 8)
)
_BufferControlTable_Object = MibTable
bufferControlTable = _BufferControlTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 1)
)
if mibBuilder.loadTexts:
    bufferControlTable.setStatus("current")
if mibBuilder.loadTexts:
    bufferControlTable.setDescription("A list of buffers control entries.")
_BufferControlEntry_Object = MibTableRow
bufferControlEntry = _BufferControlEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 1, 1)
)
bufferControlEntry.setIndexNames(
    (0, "RMON-MIB", "bufferControlIndex"),
)
if mibBuilder.loadTexts:
    bufferControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    bufferControlEntry.setDescription("A set of parameters that control the collection of a stream of packets that have matched filters. As an example, an instance of the bufferControlCaptureSliceSize object might be named bufferControlCaptureSliceSize.3")


class _BufferControlIndex_Type(Integer32):
    """Custom type bufferControlIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_BufferControlIndex_Type.__name__ = "Integer32"
_BufferControlIndex_Object = MibTableColumn
bufferControlIndex = _BufferControlIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 1, 1, 1),
    _BufferControlIndex_Type()
)
bufferControlIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bufferControlIndex.setStatus("current")
if mibBuilder.loadTexts:
    bufferControlIndex.setDescription("An index that uniquely identifies an entry in the bufferControl table. The value of this index shall never be zero. Each such entry defines one set of packets that is captured and controlled by one or more filters.")


class _BufferControlChannelIndex_Type(Integer32):
    """Custom type bufferControlChannelIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_BufferControlChannelIndex_Type.__name__ = "Integer32"
_BufferControlChannelIndex_Object = MibTableColumn
bufferControlChannelIndex = _BufferControlChannelIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 1, 1, 2),
    _BufferControlChannelIndex_Type()
)
bufferControlChannelIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    bufferControlChannelIndex.setStatus("current")
if mibBuilder.loadTexts:
    bufferControlChannelIndex.setDescription("An index that identifies the channel that is the source of packets for this bufferControl table. The channel identified by a particular value of this index is the same as identified by the same value of the channelIndex object. This object may not be modified if the associated bufferControlStatus object is equal to valid(1).")


class _BufferControlFullStatus_Type(Integer32):
    """Custom type bufferControlFullStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("spaceAvailable", 1),
          ("full", 2))
    )


_BufferControlFullStatus_Type.__name__ = "Integer32"
_BufferControlFullStatus_Object = MibTableColumn
bufferControlFullStatus = _BufferControlFullStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 1, 1, 3),
    _BufferControlFullStatus_Type()
)
bufferControlFullStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bufferControlFullStatus.setStatus("current")
if mibBuilder.loadTexts:
    bufferControlFullStatus.setDescription("This object shows whether the buffer has room to accept new packets or if it is full. If the status is spaceAvailable(1), the buffer is accepting new packets normally. If the status is full(2) and the associated bufferControlFullAction object is wrapWhenFull, the buffer is accepting new packets by deleting enough of the oldest packets to make room for new ones as they arrive. Otherwise, if the status is full(2) and the bufferControlFullAction object is lockWhenFull, then the buffer has stopped collecting packets. When this object is set to full(2) the probe must not later set it to spaceAvailable(1) except in the case of a significant gain in resources such as an increase of bufferControlOctetsGranted. In particular, the wrap-mode action of deleting old packets to make room for newly arrived packets must not affect the value of this object.")


class _BufferControlFullAction_Type(Integer32):
    """Custom type bufferControlFullAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("lockWhenFull", 1),
          ("wrapWhenFull", 2))
    )


_BufferControlFullAction_Type.__name__ = "Integer32"
_BufferControlFullAction_Object = MibTableColumn
bufferControlFullAction = _BufferControlFullAction_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 1, 1, 4),
    _BufferControlFullAction_Type()
)
bufferControlFullAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    bufferControlFullAction.setStatus("current")
if mibBuilder.loadTexts:
    bufferControlFullAction.setDescription("Controls the action of the buffer when it reaches the full status. When in the lockWhenFull(1) state and a packet is added to the buffer that fills the buffer, the bufferControlFullStatus will be set to full(2) and this buffer will stop capturing packets.")


class _BufferControlCaptureSliceSize_Type(Integer32):
    """Custom type bufferControlCaptureSliceSize based on Integer32"""
    defaultValue = 100


_BufferControlCaptureSliceSize_Type.__name__ = "Integer32"
_BufferControlCaptureSliceSize_Object = MibTableColumn
bufferControlCaptureSliceSize = _BufferControlCaptureSliceSize_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 1, 1, 5),
    _BufferControlCaptureSliceSize_Type()
)
bufferControlCaptureSliceSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    bufferControlCaptureSliceSize.setStatus("current")
if mibBuilder.loadTexts:
    bufferControlCaptureSliceSize.setUnits("Octets")
if mibBuilder.loadTexts:
    bufferControlCaptureSliceSize.setDescription("The maximum number of octets of each packet that will be saved in this capture buffer. For example, if a 1500 octet packet is received by the probe and this object is set to 500, then only 500 octets of the packet will be stored in the associated capture buffer. If this variable is set to 0, the capture buffer will save as many octets as is possible. This object may not be modified if the associated bufferControlStatus object is equal to valid(1).")


class _BufferControlDownloadSliceSize_Type(Integer32):
    """Custom type bufferControlDownloadSliceSize based on Integer32"""
    defaultValue = 100


_BufferControlDownloadSliceSize_Type.__name__ = "Integer32"
_BufferControlDownloadSliceSize_Object = MibTableColumn
bufferControlDownloadSliceSize = _BufferControlDownloadSliceSize_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 1, 1, 6),
    _BufferControlDownloadSliceSize_Type()
)
bufferControlDownloadSliceSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    bufferControlDownloadSliceSize.setStatus("current")
if mibBuilder.loadTexts:
    bufferControlDownloadSliceSize.setUnits("Octets")
if mibBuilder.loadTexts:
    bufferControlDownloadSliceSize.setDescription("The maximum number of octets of each packet in this capture buffer that will be returned in an SNMP retrieval of that packet. For example, if 500 octets of a packet have been stored in the associated capture buffer, the associated bufferControlDownloadOffset is 0, and this object is set to 100, then the captureBufferPacket object that contains the packet will contain only the first 100 octets of the packet. A prudent manager will take into account possible interoperability or fragmentation problems that may occur if the download slice size is set too large. In particular, conformant SNMP implementations are not required to accept messages whose length exceeds 484 octets, although they are encouraged to support larger datagrams whenever feasible.")


class _BufferControlDownloadOffset_Type(Integer32):
    """Custom type bufferControlDownloadOffset based on Integer32"""
    defaultValue = 0


_BufferControlDownloadOffset_Type.__name__ = "Integer32"
_BufferControlDownloadOffset_Object = MibTableColumn
bufferControlDownloadOffset = _BufferControlDownloadOffset_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 1, 1, 7),
    _BufferControlDownloadOffset_Type()
)
bufferControlDownloadOffset.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    bufferControlDownloadOffset.setStatus("current")
if mibBuilder.loadTexts:
    bufferControlDownloadOffset.setUnits("Octets")
if mibBuilder.loadTexts:
    bufferControlDownloadOffset.setDescription("The offset of the first octet of each packet in this capture buffer that will be returned in an SNMP retrieval of that packet. For example, if 500 octets of a packet have been stored in the associated capture buffer and this object is set to 100, then the captureBufferPacket object that contains the packet will contain bytes starting 100 octets into the packet.")


class _BufferControlMaxOctetsRequested_Type(Integer32):
    """Custom type bufferControlMaxOctetsRequested based on Integer32"""
    defaultValue = -1


_BufferControlMaxOctetsRequested_Type.__name__ = "Integer32"
_BufferControlMaxOctetsRequested_Object = MibTableColumn
bufferControlMaxOctetsRequested = _BufferControlMaxOctetsRequested_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 1, 1, 8),
    _BufferControlMaxOctetsRequested_Type()
)
bufferControlMaxOctetsRequested.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    bufferControlMaxOctetsRequested.setStatus("current")
if mibBuilder.loadTexts:
    bufferControlMaxOctetsRequested.setUnits("Octets")
if mibBuilder.loadTexts:
    bufferControlMaxOctetsRequested.setDescription("The requested maximum number of octets to be saved in this captureBuffer, including any implementation-specific overhead. If this variable is set to -1, the capture buffer will save as many octets as is possible. When this object is created or modified, the probe should set bufferControlMaxOctetsGranted as closely to this object as is possible for the particular probe implementation and available resources. However, if the object has the special value of -1, the probe must set bufferControlMaxOctetsGranted to -1.")
_BufferControlMaxOctetsGranted_Type = Integer32
_BufferControlMaxOctetsGranted_Object = MibTableColumn
bufferControlMaxOctetsGranted = _BufferControlMaxOctetsGranted_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 1, 1, 9),
    _BufferControlMaxOctetsGranted_Type()
)
bufferControlMaxOctetsGranted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bufferControlMaxOctetsGranted.setStatus("current")
if mibBuilder.loadTexts:
    bufferControlMaxOctetsGranted.setUnits("Octets")
if mibBuilder.loadTexts:
    bufferControlMaxOctetsGranted.setDescription("The maximum number of octets that can be saved in this captureBuffer, including overhead. If this variable is -1, the capture buffer will save as many octets as possible. When the bufferControlMaxOctetsRequested object is created or modified, the probe should set this object as closely to the requested value as is possible for the particular probe implementation and available resources. However, if the request object has the special value of -1, the probe must set this object to -1. The probe must not lower this value except as a result of a modification to the associated bufferControlMaxOctetsRequested object. When this maximum number of octets is reached and a new packet is to be added to this capture buffer and the corresponding bufferControlFullAction is set to wrapWhenFull(2), enough of the oldest packets associated with this capture buffer shall be deleted by the agent so that the new packet can be added. If the corresponding bufferControlFullAction is set to lockWhenFull(1), the new packet shall be discarded. In either case, the probe must set bufferControlFullStatus to full(2). When the value of this object changes to a value less than the current value, entries are deleted from the captureBufferTable associated with this bufferControlEntry. Enough of the oldest of these captureBufferEntries shall be deleted by the agent so that the number of octets used remains less than or equal to the new value of this object. When the value of this object changes to a value greater than the current value, the number of associated captureBufferEntries may be allowed to grow.")
_BufferControlCapturedPackets_Type = Integer32
_BufferControlCapturedPackets_Object = MibTableColumn
bufferControlCapturedPackets = _BufferControlCapturedPackets_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 1, 1, 10),
    _BufferControlCapturedPackets_Type()
)
bufferControlCapturedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bufferControlCapturedPackets.setStatus("current")
if mibBuilder.loadTexts:
    bufferControlCapturedPackets.setUnits("Packets")
if mibBuilder.loadTexts:
    bufferControlCapturedPackets.setDescription("The number of packets currently in this captureBuffer.")
_BufferControlTurnOnTime_Type = TimeTicks
_BufferControlTurnOnTime_Object = MibTableColumn
bufferControlTurnOnTime = _BufferControlTurnOnTime_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 1, 1, 11),
    _BufferControlTurnOnTime_Type()
)
bufferControlTurnOnTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bufferControlTurnOnTime.setStatus("current")
if mibBuilder.loadTexts:
    bufferControlTurnOnTime.setDescription("The value of sysUpTime when this capture buffer was first turned on.")
_BufferControlOwner_Type = OwnerString
_BufferControlOwner_Object = MibTableColumn
bufferControlOwner = _BufferControlOwner_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 1, 1, 12),
    _BufferControlOwner_Type()
)
bufferControlOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    bufferControlOwner.setStatus("current")
if mibBuilder.loadTexts:
    bufferControlOwner.setDescription("The entity that configured this entry and is therefore using the resources assigned to it.")
_BufferControlStatus_Type = EntryStatus
_BufferControlStatus_Object = MibTableColumn
bufferControlStatus = _BufferControlStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 1, 1, 13),
    _BufferControlStatus_Type()
)
bufferControlStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    bufferControlStatus.setStatus("current")
if mibBuilder.loadTexts:
    bufferControlStatus.setDescription("The status of this buffer Control Entry.")
_CaptureBufferTable_Object = MibTable
captureBufferTable = _CaptureBufferTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 2)
)
if mibBuilder.loadTexts:
    captureBufferTable.setStatus("current")
if mibBuilder.loadTexts:
    captureBufferTable.setDescription("A list of packets captured off of a channel.")
_CaptureBufferEntry_Object = MibTableRow
captureBufferEntry = _CaptureBufferEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 2, 1)
)
captureBufferEntry.setIndexNames(
    (0, "RMON-MIB", "captureBufferControlIndex"),
    (0, "RMON-MIB", "captureBufferIndex"),
)
if mibBuilder.loadTexts:
    captureBufferEntry.setStatus("current")
if mibBuilder.loadTexts:
    captureBufferEntry.setDescription("A packet captured off of an attached network. As an example, an instance of the captureBufferPacketData object might be named captureBufferPacketData.3.1783")


class _CaptureBufferControlIndex_Type(Integer32):
    """Custom type captureBufferControlIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CaptureBufferControlIndex_Type.__name__ = "Integer32"
_CaptureBufferControlIndex_Object = MibTableColumn
captureBufferControlIndex = _CaptureBufferControlIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 2, 1, 1),
    _CaptureBufferControlIndex_Type()
)
captureBufferControlIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    captureBufferControlIndex.setStatus("current")
if mibBuilder.loadTexts:
    captureBufferControlIndex.setDescription("The index of the bufferControlEntry with which this packet is associated.")


class _CaptureBufferIndex_Type(Integer32):
    """Custom type captureBufferIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CaptureBufferIndex_Type.__name__ = "Integer32"
_CaptureBufferIndex_Object = MibTableColumn
captureBufferIndex = _CaptureBufferIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 2, 1, 2),
    _CaptureBufferIndex_Type()
)
captureBufferIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    captureBufferIndex.setStatus("current")
if mibBuilder.loadTexts:
    captureBufferIndex.setDescription("An index that uniquely identifies an entry in the captureBuffer table associated with a particular bufferControlEntry. This index will start at 1 and increase by one for each new packet added with the same captureBufferControlIndex. Should this value reach 2147483647, the next packet added with the same captureBufferControlIndex shall cause this value to wrap around to 1.")
_CaptureBufferPacketID_Type = Integer32
_CaptureBufferPacketID_Object = MibTableColumn
captureBufferPacketID = _CaptureBufferPacketID_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 2, 1, 3),
    _CaptureBufferPacketID_Type()
)
captureBufferPacketID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    captureBufferPacketID.setStatus("current")
if mibBuilder.loadTexts:
    captureBufferPacketID.setDescription("An index that describes the order of packets that are received on a particular interface. The packetID of a packet captured on an interface is defined to be greater than the packetID's of all packets captured previously on the same interface. As the captureBufferPacketID object has a maximum positive value of 2^31 - 1, any captureBufferPacketID object shall have the value of the associated packet's packetID mod 2^31.")
_CaptureBufferPacketData_Type = OctetString
_CaptureBufferPacketData_Object = MibTableColumn
captureBufferPacketData = _CaptureBufferPacketData_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 2, 1, 4),
    _CaptureBufferPacketData_Type()
)
captureBufferPacketData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    captureBufferPacketData.setStatus("current")
if mibBuilder.loadTexts:
    captureBufferPacketData.setDescription("The data inside the packet, starting at the beginning of the packet plus any offset specified in the associated bufferControlDownloadOffset, including any link level headers. The length of the data in this object is the minimum of the length of the captured packet minus the offset, the length of the associated bufferControlCaptureSliceSize minus the offset, and the associated bufferControlDownloadSliceSize. If this minimum is less than zero, this object shall have a length of zero.")
_CaptureBufferPacketLength_Type = Integer32
_CaptureBufferPacketLength_Object = MibTableColumn
captureBufferPacketLength = _CaptureBufferPacketLength_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 2, 1, 5),
    _CaptureBufferPacketLength_Type()
)
captureBufferPacketLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    captureBufferPacketLength.setStatus("current")
if mibBuilder.loadTexts:
    captureBufferPacketLength.setUnits("Octets")
if mibBuilder.loadTexts:
    captureBufferPacketLength.setDescription("The actual length (off the wire) of the packet stored in this entry, including FCS octets.")
_CaptureBufferPacketTime_Type = Integer32
_CaptureBufferPacketTime_Object = MibTableColumn
captureBufferPacketTime = _CaptureBufferPacketTime_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 2, 1, 6),
    _CaptureBufferPacketTime_Type()
)
captureBufferPacketTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    captureBufferPacketTime.setStatus("current")
if mibBuilder.loadTexts:
    captureBufferPacketTime.setUnits("Milliseconds")
if mibBuilder.loadTexts:
    captureBufferPacketTime.setDescription("The number of milliseconds that had passed since this capture buffer was first turned on when this packet was captured.")
_CaptureBufferPacketStatus_Type = Integer32
_CaptureBufferPacketStatus_Object = MibTableColumn
captureBufferPacketStatus = _CaptureBufferPacketStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 8, 2, 1, 7),
    _CaptureBufferPacketStatus_Type()
)
captureBufferPacketStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    captureBufferPacketStatus.setStatus("current")
if mibBuilder.loadTexts:
    captureBufferPacketStatus.setDescription("A value which indicates the error status of this packet. The value of this object is defined in the same way as filterPktStatus. The value is a sum. This sum initially takes the value zero. Then, for each error, E, that has been discovered in this packet, 2 raised to a value representing E is added to the sum. The errors defined for a packet captured off of an Ethernet interface are as follows: bit # Error 0 Packet is longer than 1518 octets 1 Packet is shorter than 64 octets 2 Packet experienced a CRC or Alignment error 3 First packet in this capture buffer after it was detected that some packets were not processed correctly. 4 Packet's order in buffer is only approximate (May only be set for packets sent from the probe) For example, an Ethernet fragment would have a value of 6 (2^1 + 2^2). As this MIB is expanded to new media types, this object will have other media-specific errors defined.")
_Event_ObjectIdentity = ObjectIdentity
event = _Event_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 9)
)
_EventTable_Object = MibTable
eventTable = _EventTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 9, 1)
)
if mibBuilder.loadTexts:
    eventTable.setStatus("current")
if mibBuilder.loadTexts:
    eventTable.setDescription("A list of events to be generated.")
_EventEntry_Object = MibTableRow
eventEntry = _EventEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 9, 1, 1)
)
eventEntry.setIndexNames(
    (0, "RMON-MIB", "eventIndex"),
)
if mibBuilder.loadTexts:
    eventEntry.setStatus("current")
if mibBuilder.loadTexts:
    eventEntry.setDescription("A set of parameters that describe an event to be generated when certain conditions are met. As an example, an instance of the eventLastTimeSent object might be named eventLastTimeSent.6")


class _EventIndex_Type(Integer32):
    """Custom type eventIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_EventIndex_Type.__name__ = "Integer32"
_EventIndex_Object = MibTableColumn
eventIndex = _EventIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 9, 1, 1, 1),
    _EventIndex_Type()
)
eventIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eventIndex.setStatus("current")
if mibBuilder.loadTexts:
    eventIndex.setDescription("An index that uniquely identifies an entry in the event table. Each such entry defines one event that is to be generated when the appropriate conditions occur.")


class _EventDescription_Type(DisplayString):
    """Custom type eventDescription based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 127),
    )


_EventDescription_Type.__name__ = "DisplayString"
_EventDescription_Object = MibTableColumn
eventDescription = _EventDescription_Object(
    (1, 3, 6, 1, 2, 1, 16, 9, 1, 1, 2),
    _EventDescription_Type()
)
eventDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    eventDescription.setStatus("current")
if mibBuilder.loadTexts:
    eventDescription.setDescription("A comment describing this event entry.")


class _EventType_Type(Integer32):
    """Custom type eventType based on Integer32"""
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
        *(("none", 1),
          ("log", 2),
          ("snmptrap", 3),
          ("logandtrap", 4))
    )


_EventType_Type.__name__ = "Integer32"
_EventType_Object = MibTableColumn
eventType = _EventType_Object(
    (1, 3, 6, 1, 2, 1, 16, 9, 1, 1, 3),
    _EventType_Type()
)
eventType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    eventType.setStatus("current")
if mibBuilder.loadTexts:
    eventType.setDescription("The type of notification that the probe will make about this event. In the case of log, an entry is made in the log table for each event. In the case of snmp-trap, an SNMP trap is sent to one or more management stations.")


class _EventCommunity_Type(OctetString):
    """Custom type eventCommunity based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 127),
    )


_EventCommunity_Type.__name__ = "OctetString"
_EventCommunity_Object = MibTableColumn
eventCommunity = _EventCommunity_Object(
    (1, 3, 6, 1, 2, 1, 16, 9, 1, 1, 4),
    _EventCommunity_Type()
)
eventCommunity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    eventCommunity.setStatus("current")
if mibBuilder.loadTexts:
    eventCommunity.setDescription("If an SNMP trap is to be sent, it will be sent to the SNMP community specified by this octet string.")
_EventLastTimeSent_Type = TimeTicks
_EventLastTimeSent_Object = MibTableColumn
eventLastTimeSent = _EventLastTimeSent_Object(
    (1, 3, 6, 1, 2, 1, 16, 9, 1, 1, 5),
    _EventLastTimeSent_Type()
)
eventLastTimeSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eventLastTimeSent.setStatus("current")
if mibBuilder.loadTexts:
    eventLastTimeSent.setDescription("The value of sysUpTime at the time this event entry last generated an event. If this entry has not generated any events, this value will be zero.")
_EventOwner_Type = OwnerString
_EventOwner_Object = MibTableColumn
eventOwner = _EventOwner_Object(
    (1, 3, 6, 1, 2, 1, 16, 9, 1, 1, 6),
    _EventOwner_Type()
)
eventOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    eventOwner.setStatus("current")
if mibBuilder.loadTexts:
    eventOwner.setDescription("The entity that configured this entry and is therefore using the resources assigned to it. If this object contains a string starting with 'monitor' and has associated entries in the log table, all connected management stations should retrieve those log entries, as they may have significance to all management stations connected to this device")
_EventStatus_Type = EntryStatus
_EventStatus_Object = MibTableColumn
eventStatus = _EventStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 9, 1, 1, 7),
    _EventStatus_Type()
)
eventStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    eventStatus.setStatus("current")
if mibBuilder.loadTexts:
    eventStatus.setDescription("The status of this event entry. If this object is not equal to valid(1), all associated log entries shall be deleted by the agent.")
_LogTable_Object = MibTable
logTable = _LogTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 9, 2)
)
if mibBuilder.loadTexts:
    logTable.setStatus("current")
if mibBuilder.loadTexts:
    logTable.setDescription("A list of events that have been logged.")
_LogEntry_Object = MibTableRow
logEntry = _LogEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 9, 2, 1)
)
logEntry.setIndexNames(
    (0, "RMON-MIB", "logEventIndex"),
    (0, "RMON-MIB", "logIndex"),
)
if mibBuilder.loadTexts:
    logEntry.setStatus("current")
if mibBuilder.loadTexts:
    logEntry.setDescription("A set of data describing an event that has been logged. For example, an instance of the logDescription object might be named logDescription.6.47")


class _LogEventIndex_Type(Integer32):
    """Custom type logEventIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_LogEventIndex_Type.__name__ = "Integer32"
_LogEventIndex_Object = MibTableColumn
logEventIndex = _LogEventIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 9, 2, 1, 1),
    _LogEventIndex_Type()
)
logEventIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    logEventIndex.setStatus("current")
if mibBuilder.loadTexts:
    logEventIndex.setDescription("The event entry that generated this log entry. The log identified by a particular value of this index is associated with the same eventEntry as identified by the same value of eventIndex.")


class _LogIndex_Type(Integer32):
    """Custom type logIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_LogIndex_Type.__name__ = "Integer32"
_LogIndex_Object = MibTableColumn
logIndex = _LogIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 9, 2, 1, 2),
    _LogIndex_Type()
)
logIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    logIndex.setStatus("current")
if mibBuilder.loadTexts:
    logIndex.setDescription("An index that uniquely identifies an entry in the log table amongst those generated by the same eventEntries. These indexes are assigned beginning with 1 and increase by one with each new log entry. The association between values of logIndex and logEntries is fixed for the lifetime of each logEntry. The agent may choose to delete the oldest instances of logEntry as required because of lack of memory. It is an implementation-specific matter as to when this deletion may occur.")
_LogTime_Type = TimeTicks
_LogTime_Object = MibTableColumn
logTime = _LogTime_Object(
    (1, 3, 6, 1, 2, 1, 16, 9, 2, 1, 3),
    _LogTime_Type()
)
logTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    logTime.setStatus("current")
if mibBuilder.loadTexts:
    logTime.setDescription("The value of sysUpTime when this log entry was created.")


class _LogDescription_Type(DisplayString):
    """Custom type logDescription based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_LogDescription_Type.__name__ = "DisplayString"
_LogDescription_Object = MibTableColumn
logDescription = _LogDescription_Object(
    (1, 3, 6, 1, 2, 1, 16, 9, 2, 1, 4),
    _LogDescription_Type()
)
logDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    logDescription.setStatus("current")
if mibBuilder.loadTexts:
    logDescription.setDescription("An implementation dependent description of the event that activated this log entry.")
_RmonConformance_ObjectIdentity = ObjectIdentity
rmonConformance = _RmonConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 20)
)
_RmonCompliances_ObjectIdentity = ObjectIdentity
rmonCompliances = _RmonCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 20, 9)
)
_RmonGroups_ObjectIdentity = ObjectIdentity
rmonGroups = _RmonGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 20, 10)
)

# Managed Objects groups

rmonEtherStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 16, 20, 10, 1)
)
rmonEtherStatsGroup.setObjects(
      *(("RMON-MIB", "etherStatsIndex"),
        ("RMON-MIB", "etherStatsDataSource"),
        ("RMON-MIB", "etherStatsDropEvents"),
        ("RMON-MIB", "etherStatsOctets"),
        ("RMON-MIB", "etherStatsPkts"),
        ("RMON-MIB", "etherStatsBroadcastPkts"),
        ("RMON-MIB", "etherStatsMulticastPkts"),
        ("RMON-MIB", "etherStatsCRCAlignErrors"),
        ("RMON-MIB", "etherStatsUndersizePkts"),
        ("RMON-MIB", "etherStatsOversizePkts"),
        ("RMON-MIB", "etherStatsFragments"),
        ("RMON-MIB", "etherStatsJabbers"),
        ("RMON-MIB", "etherStatsCollisions"),
        ("RMON-MIB", "etherStatsPkts64Octets"),
        ("RMON-MIB", "etherStatsPkts65to127Octets"),
        ("RMON-MIB", "etherStatsPkts128to255Octets"),
        ("RMON-MIB", "etherStatsPkts256to511Octets"),
        ("RMON-MIB", "etherStatsPkts512to1023Octets"),
        ("RMON-MIB", "etherStatsPkts1024to1518Octets"),
        ("RMON-MIB", "etherStatsOwner"),
        ("RMON-MIB", "etherStatsStatus"))
)
if mibBuilder.loadTexts:
    rmonEtherStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    rmonEtherStatsGroup.setDescription("The RMON Ethernet Statistics Group.")

rmonHistoryControlGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 16, 20, 10, 2)
)
rmonHistoryControlGroup.setObjects(
      *(("RMON-MIB", "historyControlIndex"),
        ("RMON-MIB", "historyControlDataSource"),
        ("RMON-MIB", "historyControlBucketsRequested"),
        ("RMON-MIB", "historyControlBucketsGranted"),
        ("RMON-MIB", "historyControlInterval"),
        ("RMON-MIB", "historyControlOwner"),
        ("RMON-MIB", "historyControlStatus"))
)
if mibBuilder.loadTexts:
    rmonHistoryControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    rmonHistoryControlGroup.setDescription("The RMON History Control Group.")

rmonEthernetHistoryGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 16, 20, 10, 3)
)
rmonEthernetHistoryGroup.setObjects(
      *(("RMON-MIB", "etherHistoryIndex"),
        ("RMON-MIB", "etherHistorySampleIndex"),
        ("RMON-MIB", "etherHistoryIntervalStart"),
        ("RMON-MIB", "etherHistoryDropEvents"),
        ("RMON-MIB", "etherHistoryOctets"),
        ("RMON-MIB", "etherHistoryPkts"),
        ("RMON-MIB", "etherHistoryBroadcastPkts"),
        ("RMON-MIB", "etherHistoryMulticastPkts"),
        ("RMON-MIB", "etherHistoryCRCAlignErrors"),
        ("RMON-MIB", "etherHistoryUndersizePkts"),
        ("RMON-MIB", "etherHistoryOversizePkts"),
        ("RMON-MIB", "etherHistoryFragments"),
        ("RMON-MIB", "etherHistoryJabbers"),
        ("RMON-MIB", "etherHistoryCollisions"),
        ("RMON-MIB", "etherHistoryUtilization"))
)
if mibBuilder.loadTexts:
    rmonEthernetHistoryGroup.setStatus("current")
if mibBuilder.loadTexts:
    rmonEthernetHistoryGroup.setDescription("The RMON Ethernet History Group.")

rmonAlarmGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 16, 20, 10, 4)
)
rmonAlarmGroup.setObjects(
      *(("RMON-MIB", "alarmIndex"),
        ("RMON-MIB", "alarmInterval"),
        ("RMON-MIB", "alarmVariable"),
        ("RMON-MIB", "alarmSampleType"),
        ("RMON-MIB", "alarmValue"),
        ("RMON-MIB", "alarmStartupAlarm"),
        ("RMON-MIB", "alarmRisingThreshold"),
        ("RMON-MIB", "alarmFallingThreshold"),
        ("RMON-MIB", "alarmRisingEventIndex"),
        ("RMON-MIB", "alarmFallingEventIndex"),
        ("RMON-MIB", "alarmOwner"),
        ("RMON-MIB", "alarmStatus"))
)
if mibBuilder.loadTexts:
    rmonAlarmGroup.setStatus("current")
if mibBuilder.loadTexts:
    rmonAlarmGroup.setDescription("The RMON Alarm Group.")

rmonHostGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 16, 20, 10, 5)
)
rmonHostGroup.setObjects(
      *(("RMON-MIB", "hostControlIndex"),
        ("RMON-MIB", "hostControlDataSource"),
        ("RMON-MIB", "hostControlTableSize"),
        ("RMON-MIB", "hostControlLastDeleteTime"),
        ("RMON-MIB", "hostControlOwner"),
        ("RMON-MIB", "hostControlStatus"),
        ("RMON-MIB", "hostAddress"),
        ("RMON-MIB", "hostCreationOrder"),
        ("RMON-MIB", "hostIndex"),
        ("RMON-MIB", "hostInPkts"),
        ("RMON-MIB", "hostOutPkts"),
        ("RMON-MIB", "hostInOctets"),
        ("RMON-MIB", "hostOutOctets"),
        ("RMON-MIB", "hostOutErrors"),
        ("RMON-MIB", "hostOutBroadcastPkts"),
        ("RMON-MIB", "hostOutMulticastPkts"),
        ("RMON-MIB", "hostTimeAddress"),
        ("RMON-MIB", "hostTimeCreationOrder"),
        ("RMON-MIB", "hostTimeIndex"),
        ("RMON-MIB", "hostTimeInPkts"),
        ("RMON-MIB", "hostTimeOutPkts"),
        ("RMON-MIB", "hostTimeInOctets"),
        ("RMON-MIB", "hostTimeOutOctets"),
        ("RMON-MIB", "hostTimeOutErrors"),
        ("RMON-MIB", "hostTimeOutBroadcastPkts"),
        ("RMON-MIB", "hostTimeOutMulticastPkts"))
)
if mibBuilder.loadTexts:
    rmonHostGroup.setStatus("current")
if mibBuilder.loadTexts:
    rmonHostGroup.setDescription("The RMON Host Group.")

rmonHostTopNGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 16, 20, 10, 6)
)
rmonHostTopNGroup.setObjects(
      *(("RMON-MIB", "hostTopNControlIndex"),
        ("RMON-MIB", "hostTopNHostIndex"),
        ("RMON-MIB", "hostTopNRateBase"),
        ("RMON-MIB", "hostTopNTimeRemaining"),
        ("RMON-MIB", "hostTopNDuration"),
        ("RMON-MIB", "hostTopNRequestedSize"),
        ("RMON-MIB", "hostTopNGrantedSize"),
        ("RMON-MIB", "hostTopNStartTime"),
        ("RMON-MIB", "hostTopNOwner"),
        ("RMON-MIB", "hostTopNStatus"),
        ("RMON-MIB", "hostTopNReport"),
        ("RMON-MIB", "hostTopNIndex"),
        ("RMON-MIB", "hostTopNAddress"),
        ("RMON-MIB", "hostTopNRate"))
)
if mibBuilder.loadTexts:
    rmonHostTopNGroup.setStatus("current")
if mibBuilder.loadTexts:
    rmonHostTopNGroup.setDescription("The RMON Host Top 'N' Group.")

rmonMatrixGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 16, 20, 10, 7)
)
rmonMatrixGroup.setObjects(
      *(("RMON-MIB", "matrixControlIndex"),
        ("RMON-MIB", "matrixControlDataSource"),
        ("RMON-MIB", "matrixControlTableSize"),
        ("RMON-MIB", "matrixControlLastDeleteTime"),
        ("RMON-MIB", "matrixControlOwner"),
        ("RMON-MIB", "matrixControlStatus"),
        ("RMON-MIB", "matrixSDSourceAddress"),
        ("RMON-MIB", "matrixSDDestAddress"),
        ("RMON-MIB", "matrixSDIndex"),
        ("RMON-MIB", "matrixSDPkts"),
        ("RMON-MIB", "matrixSDOctets"),
        ("RMON-MIB", "matrixSDErrors"),
        ("RMON-MIB", "matrixDSSourceAddress"),
        ("RMON-MIB", "matrixDSDestAddress"),
        ("RMON-MIB", "matrixDSIndex"),
        ("RMON-MIB", "matrixDSPkts"),
        ("RMON-MIB", "matrixDSOctets"),
        ("RMON-MIB", "matrixDSErrors"))
)
if mibBuilder.loadTexts:
    rmonMatrixGroup.setStatus("current")
if mibBuilder.loadTexts:
    rmonMatrixGroup.setDescription("The RMON Matrix Group.")

rmonFilterGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 16, 20, 10, 8)
)
rmonFilterGroup.setObjects(
      *(("RMON-MIB", "filterIndex"),
        ("RMON-MIB", "filterChannelIndex"),
        ("RMON-MIB", "filterPktDataOffset"),
        ("RMON-MIB", "filterPktData"),
        ("RMON-MIB", "filterPktDataMask"),
        ("RMON-MIB", "filterPktDataNotMask"),
        ("RMON-MIB", "filterPktStatus"),
        ("RMON-MIB", "filterPktStatusMask"),
        ("RMON-MIB", "filterPktStatusNotMask"),
        ("RMON-MIB", "filterOwner"),
        ("RMON-MIB", "filterStatus"),
        ("RMON-MIB", "channelIndex"),
        ("RMON-MIB", "channelIfIndex"),
        ("RMON-MIB", "channelAcceptType"),
        ("RMON-MIB", "channelDataControl"),
        ("RMON-MIB", "channelTurnOnEventIndex"),
        ("RMON-MIB", "channelTurnOffEventIndex"),
        ("RMON-MIB", "channelEventIndex"),
        ("RMON-MIB", "channelEventStatus"),
        ("RMON-MIB", "channelMatches"),
        ("RMON-MIB", "channelDescription"),
        ("RMON-MIB", "channelOwner"),
        ("RMON-MIB", "channelStatus"))
)
if mibBuilder.loadTexts:
    rmonFilterGroup.setStatus("current")
if mibBuilder.loadTexts:
    rmonFilterGroup.setDescription("The RMON Filter Group.")

rmonPacketCaptureGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 16, 20, 10, 9)
)
rmonPacketCaptureGroup.setObjects(
      *(("RMON-MIB", "bufferControlIndex"),
        ("RMON-MIB", "bufferControlChannelIndex"),
        ("RMON-MIB", "bufferControlFullStatus"),
        ("RMON-MIB", "bufferControlFullAction"),
        ("RMON-MIB", "bufferControlCaptureSliceSize"),
        ("RMON-MIB", "bufferControlDownloadSliceSize"),
        ("RMON-MIB", "bufferControlDownloadOffset"),
        ("RMON-MIB", "bufferControlMaxOctetsRequested"),
        ("RMON-MIB", "bufferControlMaxOctetsGranted"),
        ("RMON-MIB", "bufferControlCapturedPackets"),
        ("RMON-MIB", "bufferControlTurnOnTime"),
        ("RMON-MIB", "bufferControlOwner"),
        ("RMON-MIB", "bufferControlStatus"),
        ("RMON-MIB", "captureBufferControlIndex"),
        ("RMON-MIB", "captureBufferIndex"),
        ("RMON-MIB", "captureBufferPacketID"),
        ("RMON-MIB", "captureBufferPacketData"),
        ("RMON-MIB", "captureBufferPacketLength"),
        ("RMON-MIB", "captureBufferPacketTime"),
        ("RMON-MIB", "captureBufferPacketStatus"))
)
if mibBuilder.loadTexts:
    rmonPacketCaptureGroup.setStatus("current")
if mibBuilder.loadTexts:
    rmonPacketCaptureGroup.setDescription("The RMON Packet Capture Group.")

rmonEventGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 16, 20, 10, 10)
)
rmonEventGroup.setObjects(
      *(("RMON-MIB", "eventIndex"),
        ("RMON-MIB", "eventDescription"),
        ("RMON-MIB", "eventType"),
        ("RMON-MIB", "eventCommunity"),
        ("RMON-MIB", "eventLastTimeSent"),
        ("RMON-MIB", "eventOwner"),
        ("RMON-MIB", "eventStatus"),
        ("RMON-MIB", "logEventIndex"),
        ("RMON-MIB", "logIndex"),
        ("RMON-MIB", "logTime"),
        ("RMON-MIB", "logDescription"))
)
if mibBuilder.loadTexts:
    rmonEventGroup.setStatus("current")
if mibBuilder.loadTexts:
    rmonEventGroup.setDescription("The RMON Event Group.")


# Notification objects

risingAlarm = NotificationType(
    (1, 3, 6, 1, 2, 1, 16, 0, 1)
)
risingAlarm.setObjects(
      *(("RMON-MIB", "alarmIndex"),
        ("RMON-MIB", "alarmVariable"),
        ("RMON-MIB", "alarmSampleType"),
        ("RMON-MIB", "alarmValue"),
        ("RMON-MIB", "alarmRisingThreshold"))
)
if mibBuilder.loadTexts:
    risingAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    risingAlarm.setDescription("The SNMP trap that is generated when an alarm entry crosses its rising threshold and generates an event that is configured for sending SNMP traps.")

fallingAlarm = NotificationType(
    (1, 3, 6, 1, 2, 1, 16, 0, 2)
)
fallingAlarm.setObjects(
      *(("RMON-MIB", "alarmIndex"),
        ("RMON-MIB", "alarmVariable"),
        ("RMON-MIB", "alarmSampleType"),
        ("RMON-MIB", "alarmValue"),
        ("RMON-MIB", "alarmFallingThreshold"))
)
if mibBuilder.loadTexts:
    fallingAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    fallingAlarm.setDescription("The SNMP trap that is generated when an alarm entry crosses its falling threshold and generates an event that is configured for sending SNMP traps.")


# Notifications groups

rmonNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 16, 20, 10, 11)
)
rmonNotificationGroup.setObjects(
      *(("RMON-MIB", "risingAlarm"),
        ("RMON-MIB", "fallingAlarm"))
)
if mibBuilder.loadTexts:
    rmonNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    rmonNotificationGroup.setDescription("The RMON Notification Group.")


# Agent capabilities


# Module compliance

rmonCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 16, 20, 9, 1)
)
rmonCompliance.setObjects(
      *(("RMON-MIB", "rmonEtherStatsGroup"),
        ("RMON-MIB", "rmonHistoryControlGroup"),
        ("RMON-MIB", "rmonEthernetHistoryGroup"),
        ("RMON-MIB", "rmonAlarmGroup"),
        ("RMON-MIB", "rmonHostGroup"),
        ("RMON-MIB", "rmonHostTopNGroup"),
        ("RMON-MIB", "rmonMatrixGroup"),
        ("RMON-MIB", "rmonFilterGroup"),
        ("RMON-MIB", "rmonPacketCaptureGroup"),
        ("RMON-MIB", "rmonEventGroup"))
)
if mibBuilder.loadTexts:
    rmonCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    rmonCompliance.setDescription("The requirements for conformance to the RMON MIB. At least one of the groups in this module must be implemented to conform to the RMON MIB. Implementations of this MIB must also implement the system group of MIB-II [16] and the IF-MIB [17].")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "RMON-MIB",
    **{"OwnerString": OwnerString,
       "EntryStatus": EntryStatus,
       "rmon": rmon,
       "rmonEventsV2": rmonEventsV2,
       "risingAlarm": risingAlarm,
       "fallingAlarm": fallingAlarm,
       "statistics": statistics,
       "etherStatsTable": etherStatsTable,
       "etherStatsEntry": etherStatsEntry,
       "etherStatsIndex": etherStatsIndex,
       "etherStatsDataSource": etherStatsDataSource,
       "etherStatsDropEvents": etherStatsDropEvents,
       "etherStatsOctets": etherStatsOctets,
       "etherStatsPkts": etherStatsPkts,
       "etherStatsBroadcastPkts": etherStatsBroadcastPkts,
       "etherStatsMulticastPkts": etherStatsMulticastPkts,
       "etherStatsCRCAlignErrors": etherStatsCRCAlignErrors,
       "etherStatsUndersizePkts": etherStatsUndersizePkts,
       "etherStatsOversizePkts": etherStatsOversizePkts,
       "etherStatsFragments": etherStatsFragments,
       "etherStatsJabbers": etherStatsJabbers,
       "etherStatsCollisions": etherStatsCollisions,
       "etherStatsPkts64Octets": etherStatsPkts64Octets,
       "etherStatsPkts65to127Octets": etherStatsPkts65to127Octets,
       "etherStatsPkts128to255Octets": etherStatsPkts128to255Octets,
       "etherStatsPkts256to511Octets": etherStatsPkts256to511Octets,
       "etherStatsPkts512to1023Octets": etherStatsPkts512to1023Octets,
       "etherStatsPkts1024to1518Octets": etherStatsPkts1024to1518Octets,
       "etherStatsOwner": etherStatsOwner,
       "etherStatsStatus": etherStatsStatus,
       "history": history,
       "historyControlTable": historyControlTable,
       "historyControlEntry": historyControlEntry,
       "historyControlIndex": historyControlIndex,
       "historyControlDataSource": historyControlDataSource,
       "historyControlBucketsRequested": historyControlBucketsRequested,
       "historyControlBucketsGranted": historyControlBucketsGranted,
       "historyControlInterval": historyControlInterval,
       "historyControlOwner": historyControlOwner,
       "historyControlStatus": historyControlStatus,
       "etherHistoryTable": etherHistoryTable,
       "etherHistoryEntry": etherHistoryEntry,
       "etherHistoryIndex": etherHistoryIndex,
       "etherHistorySampleIndex": etherHistorySampleIndex,
       "etherHistoryIntervalStart": etherHistoryIntervalStart,
       "etherHistoryDropEvents": etherHistoryDropEvents,
       "etherHistoryOctets": etherHistoryOctets,
       "etherHistoryPkts": etherHistoryPkts,
       "etherHistoryBroadcastPkts": etherHistoryBroadcastPkts,
       "etherHistoryMulticastPkts": etherHistoryMulticastPkts,
       "etherHistoryCRCAlignErrors": etherHistoryCRCAlignErrors,
       "etherHistoryUndersizePkts": etherHistoryUndersizePkts,
       "etherHistoryOversizePkts": etherHistoryOversizePkts,
       "etherHistoryFragments": etherHistoryFragments,
       "etherHistoryJabbers": etherHistoryJabbers,
       "etherHistoryCollisions": etherHistoryCollisions,
       "etherHistoryUtilization": etherHistoryUtilization,
       "alarm": alarm,
       "alarmTable": alarmTable,
       "alarmEntry": alarmEntry,
       "alarmIndex": alarmIndex,
       "alarmInterval": alarmInterval,
       "alarmVariable": alarmVariable,
       "alarmSampleType": alarmSampleType,
       "alarmValue": alarmValue,
       "alarmStartupAlarm": alarmStartupAlarm,
       "alarmRisingThreshold": alarmRisingThreshold,
       "alarmFallingThreshold": alarmFallingThreshold,
       "alarmRisingEventIndex": alarmRisingEventIndex,
       "alarmFallingEventIndex": alarmFallingEventIndex,
       "alarmOwner": alarmOwner,
       "alarmStatus": alarmStatus,
       "hosts": hosts,
       "hostControlTable": hostControlTable,
       "hostControlEntry": hostControlEntry,
       "hostControlIndex": hostControlIndex,
       "hostControlDataSource": hostControlDataSource,
       "hostControlTableSize": hostControlTableSize,
       "hostControlLastDeleteTime": hostControlLastDeleteTime,
       "hostControlOwner": hostControlOwner,
       "hostControlStatus": hostControlStatus,
       "hostTable": hostTable,
       "hostEntry": hostEntry,
       "hostAddress": hostAddress,
       "hostCreationOrder": hostCreationOrder,
       "hostIndex": hostIndex,
       "hostInPkts": hostInPkts,
       "hostOutPkts": hostOutPkts,
       "hostInOctets": hostInOctets,
       "hostOutOctets": hostOutOctets,
       "hostOutErrors": hostOutErrors,
       "hostOutBroadcastPkts": hostOutBroadcastPkts,
       "hostOutMulticastPkts": hostOutMulticastPkts,
       "hostTimeTable": hostTimeTable,
       "hostTimeEntry": hostTimeEntry,
       "hostTimeAddress": hostTimeAddress,
       "hostTimeCreationOrder": hostTimeCreationOrder,
       "hostTimeIndex": hostTimeIndex,
       "hostTimeInPkts": hostTimeInPkts,
       "hostTimeOutPkts": hostTimeOutPkts,
       "hostTimeInOctets": hostTimeInOctets,
       "hostTimeOutOctets": hostTimeOutOctets,
       "hostTimeOutErrors": hostTimeOutErrors,
       "hostTimeOutBroadcastPkts": hostTimeOutBroadcastPkts,
       "hostTimeOutMulticastPkts": hostTimeOutMulticastPkts,
       "hostTopN": hostTopN,
       "hostTopNControlTable": hostTopNControlTable,
       "hostTopNControlEntry": hostTopNControlEntry,
       "hostTopNControlIndex": hostTopNControlIndex,
       "hostTopNHostIndex": hostTopNHostIndex,
       "hostTopNRateBase": hostTopNRateBase,
       "hostTopNTimeRemaining": hostTopNTimeRemaining,
       "hostTopNDuration": hostTopNDuration,
       "hostTopNRequestedSize": hostTopNRequestedSize,
       "hostTopNGrantedSize": hostTopNGrantedSize,
       "hostTopNStartTime": hostTopNStartTime,
       "hostTopNOwner": hostTopNOwner,
       "hostTopNStatus": hostTopNStatus,
       "hostTopNTable": hostTopNTable,
       "hostTopNEntry": hostTopNEntry,
       "hostTopNReport": hostTopNReport,
       "hostTopNIndex": hostTopNIndex,
       "hostTopNAddress": hostTopNAddress,
       "hostTopNRate": hostTopNRate,
       "matrix": matrix,
       "matrixControlTable": matrixControlTable,
       "matrixControlEntry": matrixControlEntry,
       "matrixControlIndex": matrixControlIndex,
       "matrixControlDataSource": matrixControlDataSource,
       "matrixControlTableSize": matrixControlTableSize,
       "matrixControlLastDeleteTime": matrixControlLastDeleteTime,
       "matrixControlOwner": matrixControlOwner,
       "matrixControlStatus": matrixControlStatus,
       "matrixSDTable": matrixSDTable,
       "matrixSDEntry": matrixSDEntry,
       "matrixSDSourceAddress": matrixSDSourceAddress,
       "matrixSDDestAddress": matrixSDDestAddress,
       "matrixSDIndex": matrixSDIndex,
       "matrixSDPkts": matrixSDPkts,
       "matrixSDOctets": matrixSDOctets,
       "matrixSDErrors": matrixSDErrors,
       "matrixDSTable": matrixDSTable,
       "matrixDSEntry": matrixDSEntry,
       "matrixDSSourceAddress": matrixDSSourceAddress,
       "matrixDSDestAddress": matrixDSDestAddress,
       "matrixDSIndex": matrixDSIndex,
       "matrixDSPkts": matrixDSPkts,
       "matrixDSOctets": matrixDSOctets,
       "matrixDSErrors": matrixDSErrors,
       "filter": filter,
       "filterTable": filterTable,
       "filterEntry": filterEntry,
       "filterIndex": filterIndex,
       "filterChannelIndex": filterChannelIndex,
       "filterPktDataOffset": filterPktDataOffset,
       "filterPktData": filterPktData,
       "filterPktDataMask": filterPktDataMask,
       "filterPktDataNotMask": filterPktDataNotMask,
       "filterPktStatus": filterPktStatus,
       "filterPktStatusMask": filterPktStatusMask,
       "filterPktStatusNotMask": filterPktStatusNotMask,
       "filterOwner": filterOwner,
       "filterStatus": filterStatus,
       "channelTable": channelTable,
       "channelEntry": channelEntry,
       "channelIndex": channelIndex,
       "channelIfIndex": channelIfIndex,
       "channelAcceptType": channelAcceptType,
       "channelDataControl": channelDataControl,
       "channelTurnOnEventIndex": channelTurnOnEventIndex,
       "channelTurnOffEventIndex": channelTurnOffEventIndex,
       "channelEventIndex": channelEventIndex,
       "channelEventStatus": channelEventStatus,
       "channelMatches": channelMatches,
       "channelDescription": channelDescription,
       "channelOwner": channelOwner,
       "channelStatus": channelStatus,
       "capture": capture,
       "bufferControlTable": bufferControlTable,
       "bufferControlEntry": bufferControlEntry,
       "bufferControlIndex": bufferControlIndex,
       "bufferControlChannelIndex": bufferControlChannelIndex,
       "bufferControlFullStatus": bufferControlFullStatus,
       "bufferControlFullAction": bufferControlFullAction,
       "bufferControlCaptureSliceSize": bufferControlCaptureSliceSize,
       "bufferControlDownloadSliceSize": bufferControlDownloadSliceSize,
       "bufferControlDownloadOffset": bufferControlDownloadOffset,
       "bufferControlMaxOctetsRequested": bufferControlMaxOctetsRequested,
       "bufferControlMaxOctetsGranted": bufferControlMaxOctetsGranted,
       "bufferControlCapturedPackets": bufferControlCapturedPackets,
       "bufferControlTurnOnTime": bufferControlTurnOnTime,
       "bufferControlOwner": bufferControlOwner,
       "bufferControlStatus": bufferControlStatus,
       "captureBufferTable": captureBufferTable,
       "captureBufferEntry": captureBufferEntry,
       "captureBufferControlIndex": captureBufferControlIndex,
       "captureBufferIndex": captureBufferIndex,
       "captureBufferPacketID": captureBufferPacketID,
       "captureBufferPacketData": captureBufferPacketData,
       "captureBufferPacketLength": captureBufferPacketLength,
       "captureBufferPacketTime": captureBufferPacketTime,
       "captureBufferPacketStatus": captureBufferPacketStatus,
       "event": event,
       "eventTable": eventTable,
       "eventEntry": eventEntry,
       "eventIndex": eventIndex,
       "eventDescription": eventDescription,
       "eventType": eventType,
       "eventCommunity": eventCommunity,
       "eventLastTimeSent": eventLastTimeSent,
       "eventOwner": eventOwner,
       "eventStatus": eventStatus,
       "logTable": logTable,
       "logEntry": logEntry,
       "logEventIndex": logEventIndex,
       "logIndex": logIndex,
       "logTime": logTime,
       "logDescription": logDescription,
       "rmonConformance": rmonConformance,
       "rmonMibModule": rmonMibModule,
       "rmonCompliances": rmonCompliances,
       "rmonCompliance": rmonCompliance,
       "rmonGroups": rmonGroups,
       "rmonEtherStatsGroup": rmonEtherStatsGroup,
       "rmonHistoryControlGroup": rmonHistoryControlGroup,
       "rmonEthernetHistoryGroup": rmonEthernetHistoryGroup,
       "rmonAlarmGroup": rmonAlarmGroup,
       "rmonHostGroup": rmonHostGroup,
       "rmonHostTopNGroup": rmonHostTopNGroup,
       "rmonMatrixGroup": rmonMatrixGroup,
       "rmonFilterGroup": rmonFilterGroup,
       "rmonPacketCaptureGroup": rmonPacketCaptureGroup,
       "rmonEventGroup": rmonEventGroup,
       "rmonNotificationGroup": rmonNotificationGroup}
)
