# SNMP MIB module (CISCO-IETF-DOT11-QOS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-DOT11-QOS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:32:18 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoIetfDot11QosMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 89)
)
if mibBuilder.loadTexts:
    ciscoIetfDot11QosMIB.setRevisions(
        ("2002-03-28 00:00",
         "2002-01-29 00:00")
    )
if mibBuilder.loadTexts:
    ciscoIetfDot11QosMIB.setLastUpdated("200203280000Z")
if mibBuilder.loadTexts:
    ciscoIetfDot11QosMIB.setOrganization("Cisco System Inc.")
if mibBuilder.loadTexts:
    ciscoIetfDot11QosMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive, San Jose CA 95134-1706. USA Tel: +1 800 553-NETS E-mail: cs-dot11@cisco.com")
if mibBuilder.loadTexts:
    ciscoIetfDot11QosMIB.setDescription("This MIB module provides network management support for QoS on wireless LAN devices. All objects defined in this MIB are listed (object names have been modified to adopt Cisco MIB object naming convention) in the IEEE 802.11E November 2001 draft. The original names of the objects in the standard are included in the REFERENCE clauses. The standard is still under development. The standard IEEE 802.11E MIB can replace some of the MIB objects in this MIB once the standard is finalized. GLOSSARY and ACRONYMS Access point (AP) Transmitter/receiver (transceiver) device that commonly connects and transports data between a wireless network and a wired network. AIFS Arbitration Interframe Space. It is one of the five different IFSs defined to provide priority levels for access to the wireless media. It shall be used by QSTAs to transmit data type frames (MPDUs) and management type frames (MMPDUs). BSS IEEE 802.11 Basic Service Set (Radio Cell). The BSS of an AP comprises of the stations directly associating with the AP. CW Contention Window. It is the time period between radio signal collisions caused by simultaneous broadcast from multiple wireless stations. The contention window is used to compute the random backoff of the radio broadcast. The IEEE 802.11b does not specify the unit for the time period. CWP Factor Contention Window Persistence Factor. It indicates the factor used in computing new CW values on every 15 unsuccessful attempt to transmit an MPDU or an MMPDU of a traffic category. It is a scaling factor in units of 1/16 ths. IFS Inter-Frame Space is the time interval between frames. A STA shall determine that the medium is idle through the use of the carrier sense function for the interval specified. In other words, the size of the IFS determines the length of the backoff time interval of a device to the medium. In this case, the medium is the radio wave spectrum. The IEEE 802.11b standard does not specify any unit for the time interval. BSS IEEE 802.11 Basic Service Set (Radio Cell). The MAC Medium Access Control. Layer 2 in the network model. MPDU MAC protocol data unit. The unit of data exchanged between two peer MAC entities using the services of the physical layer (PHY). MMPDU Management type MAC protocol data unit. MSDU MAC service data unit. Information that is delivered as a unit between MAC service access points. QBSS Quality of service basic service set. QSTA QoS station. STA (WSTA) A non-AP IEEE 802.11 wireless station.")


# Types definitions


# TEXTUAL-CONVENTIONS



class Cid11QosTrafficCategory(TextualConvention, Integer32):
    status = "current"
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
        *(("bestEffort", 0),
          ("background", 1),
          ("spare", 2),
          ("excellentEffort", 3),
          ("controlledLoad", 4),
          ("interactiveVideo", 5),
          ("interactiveVoice", 6),
          ("networkControl", 7))
    )

    if mibBuilder.loadTexts:
        description = "This is the 802.1D IP traffic category. There are a total of 8 categories. Each category can be mapped to a 802.1P priority level of IP packets. The priority levels are implemented using the Precedence Bits in the IP packets. The default priority levels start from 'background', the lowest, to the highest, 'networkControl': background(1) - background traffic (lowest priority) spare(2) - spare traffic (2nd lowest) bestEffort(0) - best effort delivery (this is the default type for all traffic) excellentEffort(3) - execellent effect controlledLoad(4) - controlled load interactiveVideo(5) - video traffic interactiveVoice(6) - voice traffic networkControl(7) - network control packets (highest)."
    if mibBuilder.loadTexts:
        reference = "IEEE 802.1D-1998, Annex H.2.10 and IEEE 802.11E-2001, section 7.5.1."


# MIB Managed Objects in the order of their OIDs

_CiscoIetfDot11QosMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIetfDot11QosMIBObjects = _CiscoIetfDot11QosMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1)
)
_CiscoIetfDot11QosConfig_ObjectIdentity = ObjectIdentity
ciscoIetfDot11QosConfig = _CiscoIetfDot11QosConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 1)
)
_Cid11QosConfigTable_Object = MibTable
cid11QosConfigTable = _Cid11QosConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cid11QosConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosConfigTable.setDescription("This table contains the basic set of attributes to configure QoS for a wireless LAN device. This table has a sparse dependent relationship with the ifTable. Each IEEE 802.11 wireless interface has a set of configuration parameters for each IP network traffic category. For each entry in this table, there exists an entry in the ifTable of ifType ieee80211(71).")
_Cid11QosConfigEntry_Object = MibTableRow
cid11QosConfigEntry = _Cid11QosConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 1, 1, 1)
)
cid11QosConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IETF-DOT11-QOS-MIB", "cid11TrafficCategory"),
)
if mibBuilder.loadTexts:
    cid11QosConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosConfigEntry.setDescription("Each entry contains parameters to configure traffic contention window, AIFS, priority and MSDU lifetime for each traffic category on an IEEE 802.11 interface.")
_Cid11TrafficCategory_Type = Cid11QosTrafficCategory
_Cid11TrafficCategory_Object = MibTableColumn
cid11TrafficCategory = _Cid11TrafficCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 1, 1, 1, 1),
    _Cid11TrafficCategory_Type()
)
cid11TrafficCategory.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cid11TrafficCategory.setStatus("current")
if mibBuilder.loadTexts:
    cid11TrafficCategory.setDescription("This object specifies the traffic category.")


class _Cid11CWmin_Type(Unsigned32):
    """Custom type cid11CWmin based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1023),
    )


_Cid11CWmin_Type.__name__ = "Unsigned32"
_Cid11CWmin_Object = MibTableColumn
cid11CWmin = _Cid11CWmin_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 1, 1, 1, 2),
    _Cid11CWmin_Type()
)
cid11CWmin.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cid11CWmin.setStatus("current")
if mibBuilder.loadTexts:
    cid11CWmin.setReference("dot11CWmin, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11CWmin.setDescription("This specifies the minimum contention window value for a traffic category. The backoff interval of a radio is calculated from a pseudo random integer drawn from a uniform distribution over the interval [1, CW+1], where CW is an integer within the range of values of the cid11CWmin and cid11CWmax.")


class _Cid11CWmax_Type(Unsigned32):
    """Custom type cid11CWmax based on Unsigned32"""
    defaultValue = 1023

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1023),
    )


_Cid11CWmax_Type.__name__ = "Unsigned32"
_Cid11CWmax_Object = MibTableColumn
cid11CWmax = _Cid11CWmax_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 1, 1, 1, 3),
    _Cid11CWmax_Type()
)
cid11CWmax.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cid11CWmax.setStatus("current")
if mibBuilder.loadTexts:
    cid11CWmax.setReference("dot11CWmax, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11CWmax.setDescription("This object specifies the maximum contention window value for a traffic category. The backoff interval of a radio is calculated from a pseudo random integer drawn from a uniform distribution over the interval [1, CW+1], where CW is an integer within the range of values of the cid11CWmin and cid11CWmax.")


class _Cid11CWPFactor_Type(Unsigned32):
    """Custom type cid11CWPFactor based on Unsigned32"""
    defaultValue = 32

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_Cid11CWPFactor_Type.__name__ = "Unsigned32"
_Cid11CWPFactor_Object = MibTableColumn
cid11CWPFactor = _Cid11CWPFactor_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 1, 1, 1, 4),
    _Cid11CWPFactor_Type()
)
cid11CWPFactor.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cid11CWPFactor.setStatus("current")
if mibBuilder.loadTexts:
    cid11CWPFactor.setReference("dot11CWPFactor, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11CWPFactor.setDescription("This object specifies the contention window persistence factor for a traffic category.")


class _Cid11AIFS_Type(Unsigned32):
    """Custom type cid11AIFS based on Unsigned32"""
    defaultValue = 2

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 10),
    )


_Cid11AIFS_Type.__name__ = "Unsigned32"
_Cid11AIFS_Object = MibTableColumn
cid11AIFS = _Cid11AIFS_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 1, 1, 1, 5),
    _Cid11AIFS_Type()
)
cid11AIFS.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cid11AIFS.setStatus("current")
if mibBuilder.loadTexts:
    cid11AIFS.setReference("dot11AIFS, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11AIFS.setDescription("This object specifies the AIFS for a traffic category.")


class _Cid11TrafficPriority_Type(Unsigned32):
    """Custom type cid11TrafficPriority based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_Cid11TrafficPriority_Type.__name__ = "Unsigned32"
_Cid11TrafficPriority_Object = MibTableColumn
cid11TrafficPriority = _Cid11TrafficPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 1, 1, 1, 6),
    _Cid11TrafficPriority_Type()
)
cid11TrafficPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cid11TrafficPriority.setStatus("current")
if mibBuilder.loadTexts:
    cid11TrafficPriority.setReference("dot11PriorityMap, IEEE 802.11E-2001/D1 and IEEE 802.1D-1998, Annex H.2.10.")
if mibBuilder.loadTexts:
    cid11TrafficPriority.setDescription("This object specifies the actual priority this agent is going to use to delivery packets for a traffic category. This allows multiple traffic categories to map to the same priority level. The priority 7 is the highest priority and priority 1 is the lowest priority, with priority 0, which is used for best effort traffic, ordered between priority 3 and priority 2. The resulting default ordering is {7,6,5,4,3,0,2,1}. The default value is same as the traffic category value.")


class _Cid11MSDULifetime_Type(Unsigned32):
    """Custom type cid11MSDULifetime based on Unsigned32"""
    defaultValue = 65535

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Cid11MSDULifetime_Type.__name__ = "Unsigned32"
_Cid11MSDULifetime_Object = MibTableColumn
cid11MSDULifetime = _Cid11MSDULifetime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 1, 1, 1, 7),
    _Cid11MSDULifetime_Type()
)
cid11MSDULifetime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cid11MSDULifetime.setStatus("current")
if mibBuilder.loadTexts:
    cid11MSDULifetime.setReference("dot11MSDULifetime, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11MSDULifetime.setDescription("This object specifies the MSDU lifetime for a traffic category.")
_Cid11QosSupportTable_Object = MibTable
cid11QosSupportTable = _Cid11QosSupportTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cid11QosSupportTable.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosSupportTable.setDescription("This table contains the attributes indicating QoS support information on the IEEE 802.11 interfaces of the device. This table has a sparse dependent relationship with the ifTable. For each entry in this table, there exists an entry in the ifTable of ifType ieee80211(71).")
_Cid11QosSupportEntry_Object = MibTableRow
cid11QosSupportEntry = _Cid11QosSupportEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 1, 2, 1)
)
cid11QosSupportEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cid11QosSupportEntry.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosSupportEntry.setDescription("Each entry contains attributes to indicate if Qos and priority queue are supported for an IEEE 802.11 interface.")
_Cid11QosOptionImplemented_Type = TruthValue
_Cid11QosOptionImplemented_Object = MibTableColumn
cid11QosOptionImplemented = _Cid11QosOptionImplemented_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 1, 2, 1, 1),
    _Cid11QosOptionImplemented_Type()
)
cid11QosOptionImplemented.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cid11QosOptionImplemented.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosOptionImplemented.setReference("dot11QosOptionImplemented, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11QosOptionImplemented.setDescription("This object indicates if QoS is supported on this IEEE 802.11 network interface.")


class _Cid11QueuesAvailable_Type(Unsigned32):
    """Custom type cid11QueuesAvailable based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(4, 8),
    )


_Cid11QueuesAvailable_Type.__name__ = "Unsigned32"
_Cid11QueuesAvailable_Object = MibTableColumn
cid11QueuesAvailable = _Cid11QueuesAvailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 1, 2, 1, 2),
    _Cid11QueuesAvailable_Type()
)
cid11QueuesAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cid11QueuesAvailable.setStatus("current")
if mibBuilder.loadTexts:
    cid11QueuesAvailable.setReference("dot11QueuesAvailable, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11QueuesAvailable.setDescription("This object shows the number of QoS priority queues are available on this IEEE 802.11 network interface.")
_CiscoIetfDot11QosQueue_ObjectIdentity = ObjectIdentity
ciscoIetfDot11QosQueue = _CiscoIetfDot11QosQueue_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 2)
)
_Cid11QueueTable_Object = MibTable
cid11QueueTable = _Cid11QueueTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cid11QueueTable.setStatus("current")
if mibBuilder.loadTexts:
    cid11QueueTable.setDescription("This table contains the queue weight and size information and statistics for each traffic category on each the IEEE 802.11 interface. This table has a sparse dependent relationship with the ifTable. For each entry in this table, there exists an entry in the ifTable of ifType ieee80211(71).")
_Cid11QueueEntry_Object = MibTableRow
cid11QueueEntry = _Cid11QueueEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 2, 1, 1)
)
cid11QueueEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IETF-DOT11-QOS-MIB", "cid11TrafficCategory"),
)
if mibBuilder.loadTexts:
    cid11QueueEntry.setStatus("current")
if mibBuilder.loadTexts:
    cid11QueueEntry.setDescription("Each entry contains the current queue weight, size, and peak size information for each traffic category on an IEEE 802.11 interface.")


class _Cid11QueueSize_Type(Unsigned32):
    """Custom type cid11QueueSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 511),
    )


_Cid11QueueSize_Type.__name__ = "Unsigned32"
_Cid11QueueSize_Object = MibTableColumn
cid11QueueSize = _Cid11QueueSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 2, 1, 1, 1),
    _Cid11QueueSize_Type()
)
cid11QueueSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cid11QueueSize.setStatus("current")
if mibBuilder.loadTexts:
    cid11QueueSize.setReference("dot11QueueSizeTC, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11QueueSize.setDescription("This is the current QoS priority queue size for the traffic category.")
_Cid11QueuePeakSize_Type = Counter32
_Cid11QueuePeakSize_Object = MibTableColumn
cid11QueuePeakSize = _Cid11QueuePeakSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 2, 1, 1, 2),
    _Cid11QueuePeakSize_Type()
)
cid11QueuePeakSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cid11QueuePeakSize.setStatus("current")
if mibBuilder.loadTexts:
    cid11QueuePeakSize.setReference("dot11QueuePeakSizeTC, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11QueuePeakSize.setDescription("This is the peak QoS priority queue size for the traffic category.")
_CiscoIetfDot11QosStatistics_ObjectIdentity = ObjectIdentity
ciscoIetfDot11QosStatistics = _CiscoIetfDot11QosStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 3)
)
_Cid11QosStatisticsTable_Object = MibTable
cid11QosStatisticsTable = _Cid11QosStatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cid11QosStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosStatisticsTable.setDescription("This table contains the QoS statistics by traffic category on each the IEEE 802.11 network interface. This table has a sparse dependent relationship with the ifTable. For each entry in this table, there exists an entry in the ifTable of ifType ieee80211(71).")
_Cid11QosStatisticsEntry_Object = MibTableRow
cid11QosStatisticsEntry = _Cid11QosStatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 3, 1, 1)
)
cid11QosStatisticsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IETF-DOT11-QOS-MIB", "cid11TrafficCategory"),
)
if mibBuilder.loadTexts:
    cid11QosStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosStatisticsEntry.setDescription("Each entry contain QoS statistics for data transmission and receive for each traffic category on an IEEE 802.11 interface.")
_Cid11QosReceivedMPDUs_Type = Counter32
_Cid11QosReceivedMPDUs_Object = MibTableColumn
cid11QosReceivedMPDUs = _Cid11QosReceivedMPDUs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 3, 1, 1, 1),
    _Cid11QosReceivedMPDUs_Type()
)
cid11QosReceivedMPDUs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cid11QosReceivedMPDUs.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosReceivedMPDUs.setReference("dot11QoSMPDUsReceivedCountTC, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11QosReceivedMPDUs.setDescription("This is the counter for QoS MPDUs received on this IEEE 802.11 interface for the traffic category.")
_Cid11QosReceivedRetries_Type = Counter32
_Cid11QosReceivedRetries_Object = MibTableColumn
cid11QosReceivedRetries = _Cid11QosReceivedRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 3, 1, 1, 2),
    _Cid11QosReceivedRetries_Type()
)
cid11QosReceivedRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cid11QosReceivedRetries.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosReceivedRetries.setReference("dot11QoSRetriesReceivedCountTC, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11QosReceivedRetries.setDescription("This is the counter for Qos retries received on this IEEE 802.11 interface for the traffic category.")
_Cid11QosDiscardedFrames_Type = Counter32
_Cid11QosDiscardedFrames_Object = MibTableColumn
cid11QosDiscardedFrames = _Cid11QosDiscardedFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 3, 1, 1, 3),
    _Cid11QosDiscardedFrames_Type()
)
cid11QosDiscardedFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cid11QosDiscardedFrames.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosDiscardedFrames.setReference("dot11QosDiscardedFrameCountTC, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11QosDiscardedFrames.setDescription("This is the counter for Qos discarded frames transmitting from this IEEE 802.11 interface for the traffic category.")
_Cid11QosTransmittedFragments_Type = Counter32
_Cid11QosTransmittedFragments_Object = MibTableColumn
cid11QosTransmittedFragments = _Cid11QosTransmittedFragments_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 3, 1, 1, 4),
    _Cid11QosTransmittedFragments_Type()
)
cid11QosTransmittedFragments.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cid11QosTransmittedFragments.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosTransmittedFragments.setReference("dot11QosTransmittedFragmentCountTC, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11QosTransmittedFragments.setDescription("This is the counter for Qos fragments transmitted this IEEE 802.11 interface for the traffic category.")
_Cid11QosFails_Type = Counter32
_Cid11QosFails_Object = MibTableColumn
cid11QosFails = _Cid11QosFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 3, 1, 1, 5),
    _Cid11QosFails_Type()
)
cid11QosFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cid11QosFails.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosFails.setReference("dot11QosFailedCountTC, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11QosFails.setDescription("This is the counter for Qos failures on this IEEE 802.11 interface for the traffic category.")
_Cid11QosRetries_Type = Counter32
_Cid11QosRetries_Object = MibTableColumn
cid11QosRetries = _Cid11QosRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 3, 1, 1, 6),
    _Cid11QosRetries_Type()
)
cid11QosRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cid11QosRetries.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosRetries.setReference("dot11QosRetryCountTC, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11QosRetries.setDescription("This is the counter for Qos retries performed on this IEEE 802.11 interface for the traffic category.")
_Cid11QosMutipleRetries_Type = Counter32
_Cid11QosMutipleRetries_Object = MibTableColumn
cid11QosMutipleRetries = _Cid11QosMutipleRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 3, 1, 1, 7),
    _Cid11QosMutipleRetries_Type()
)
cid11QosMutipleRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cid11QosMutipleRetries.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosMutipleRetries.setReference("dot11QosMutipleRetryCountTC, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11QosMutipleRetries.setDescription("This is the counter for Qos multiple retries performed on this IEEE 802.11 interface for the traffic category.")
_Cid11QosFrameDuplicates_Type = Counter32
_Cid11QosFrameDuplicates_Object = MibTableColumn
cid11QosFrameDuplicates = _Cid11QosFrameDuplicates_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 3, 1, 1, 8),
    _Cid11QosFrameDuplicates_Type()
)
cid11QosFrameDuplicates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cid11QosFrameDuplicates.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosFrameDuplicates.setReference("dot11QosFrameDuplicateCountTC, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11QosFrameDuplicates.setDescription("This is the counter for Qos frame duplications performed on this IEEE 802.11 interface for the traffic category.")
_Cid11QosReceivedFragments_Type = Counter32
_Cid11QosReceivedFragments_Object = MibTableColumn
cid11QosReceivedFragments = _Cid11QosReceivedFragments_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 3, 1, 1, 9),
    _Cid11QosReceivedFragments_Type()
)
cid11QosReceivedFragments.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cid11QosReceivedFragments.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosReceivedFragments.setReference("dot11QosReceivedFragmentCountTC, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11QosReceivedFragments.setDescription("This is the counter for Qos fragments received on this IEEE 802.11 interface for the traffic category.")
_Cid11QosTransmittedFrames_Type = Counter32
_Cid11QosTransmittedFrames_Object = MibTableColumn
cid11QosTransmittedFrames = _Cid11QosTransmittedFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 3, 1, 1, 10),
    _Cid11QosTransmittedFrames_Type()
)
cid11QosTransmittedFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cid11QosTransmittedFrames.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosTransmittedFrames.setReference("dot11QosTransmittedFrameCountTC, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11QosTransmittedFrames.setDescription("This is the counter for Qos frames transmitted from this IEEE 802.11 interface for the traffic category.")
_Cid11QosIfStatisticsTable_Object = MibTable
cid11QosIfStatisticsTable = _Cid11QosIfStatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cid11QosIfStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosIfStatisticsTable.setDescription("This table contains the attributes indicating QoS statistics on the IEEE 802.11 interfaces of the device. This table has a sparse dependent relationship with the ifTable. For each entry in this table, there exists an entry in the ifTable of ifType ieee80211(71).")
_Cid11QosIfStatisticsEntry_Object = MibTableRow
cid11QosIfStatisticsEntry = _Cid11QosIfStatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 3, 2, 1)
)
cid11QosIfStatisticsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cid11QosIfStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosIfStatisticsEntry.setDescription("Each entry contains attributes to support QoS statistics on an IEEE 802.11 interface.")
_Cid11QosIfDiscardedFragments_Type = Counter32
_Cid11QosIfDiscardedFragments_Object = MibTableColumn
cid11QosIfDiscardedFragments = _Cid11QosIfDiscardedFragments_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 1, 3, 2, 1, 1),
    _Cid11QosIfDiscardedFragments_Type()
)
cid11QosIfDiscardedFragments.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cid11QosIfDiscardedFragments.setStatus("current")
if mibBuilder.loadTexts:
    cid11QosIfDiscardedFragments.setReference("dot11QosDiscardedFragments, IEEE 802.11E-2001/D1.")
if mibBuilder.loadTexts:
    cid11QosIfDiscardedFragments.setDescription("This object counts the number of QoS discarded transmitting fragments.")
_CiscoIetfDot11QosMIBConformance_ObjectIdentity = ObjectIdentity
ciscoIetfDot11QosMIBConformance = _CiscoIetfDot11QosMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 2)
)
_CiscoIetfDot11QosMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIetfDot11QosMIBCompliances = _CiscoIetfDot11QosMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 2, 1)
)
_CiscoIetfDot11QosMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIetfDot11QosMIBGroups = _CiscoIetfDot11QosMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 2, 2)
)

# Managed Objects groups

ciscoIetfDot11QosConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 2, 2, 1)
)
ciscoIetfDot11QosConfigGroup.setObjects(
      *(("CISCO-IETF-DOT11-QOS-MIB", "cid11CWmin"),
        ("CISCO-IETF-DOT11-QOS-MIB", "cid11CWmax"),
        ("CISCO-IETF-DOT11-QOS-MIB", "cid11CWPFactor"),
        ("CISCO-IETF-DOT11-QOS-MIB", "cid11AIFS"),
        ("CISCO-IETF-DOT11-QOS-MIB", "cid11TrafficPriority"),
        ("CISCO-IETF-DOT11-QOS-MIB", "cid11MSDULifetime"),
        ("CISCO-IETF-DOT11-QOS-MIB", "cid11QosOptionImplemented"),
        ("CISCO-IETF-DOT11-QOS-MIB", "cid11QueuesAvailable"))
)
if mibBuilder.loadTexts:
    ciscoIetfDot11QosConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIetfDot11QosConfigGroup.setDescription("Configurations for IEEE 802.11 QoS.")

ciscoIetfDot11QosQueueGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 2, 2, 2)
)
ciscoIetfDot11QosQueueGroup.setObjects(
      *(("CISCO-IETF-DOT11-QOS-MIB", "cid11QueueSize"),
        ("CISCO-IETF-DOT11-QOS-MIB", "cid11QueuePeakSize"))
)
if mibBuilder.loadTexts:
    ciscoIetfDot11QosQueueGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIetfDot11QosQueueGroup.setDescription("Configurations and statistics for IEEE 802.11 QoS queue.")

ciscoIetfDot11QosStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 2, 2, 3)
)
ciscoIetfDot11QosStatsGroup.setObjects(
      *(("CISCO-IETF-DOT11-QOS-MIB", "cid11QosIfDiscardedFragments"),
        ("CISCO-IETF-DOT11-QOS-MIB", "cid11QosReceivedMPDUs"),
        ("CISCO-IETF-DOT11-QOS-MIB", "cid11QosReceivedRetries"),
        ("CISCO-IETF-DOT11-QOS-MIB", "cid11QosDiscardedFrames"),
        ("CISCO-IETF-DOT11-QOS-MIB", "cid11QosTransmittedFragments"),
        ("CISCO-IETF-DOT11-QOS-MIB", "cid11QosFails"),
        ("CISCO-IETF-DOT11-QOS-MIB", "cid11QosRetries"),
        ("CISCO-IETF-DOT11-QOS-MIB", "cid11QosMutipleRetries"),
        ("CISCO-IETF-DOT11-QOS-MIB", "cid11QosFrameDuplicates"),
        ("CISCO-IETF-DOT11-QOS-MIB", "cid11QosReceivedFragments"),
        ("CISCO-IETF-DOT11-QOS-MIB", "cid11QosTransmittedFrames"))
)
if mibBuilder.loadTexts:
    ciscoIetfDot11QosStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIetfDot11QosStatsGroup.setDescription("Status and statistics for IEEE 802.11 QoS.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoIetfDot11QosMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 89, 2, 1, 1)
)
ciscoIetfDot11QosMIBCompliance.setObjects(
      *(("CISCO-IETF-DOT11-QOS-MIB", "ciscoIetfDot11QosConfigGroup"),
        ("CISCO-IETF-DOT11-QOS-MIB", "ciscoIetfDot11QosQueueGroup"),
        ("CISCO-IETF-DOT11-QOS-MIB", "ciscoIetfDot11QosStatsGroup"))
)
if mibBuilder.loadTexts:
    ciscoIetfDot11QosMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIetfDot11QosMIBCompliance.setDescription("The compliance statement for the configuration and status groups.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-DOT11-QOS-MIB",
    **{"Cid11QosTrafficCategory": Cid11QosTrafficCategory,
       "ciscoIetfDot11QosMIB": ciscoIetfDot11QosMIB,
       "ciscoIetfDot11QosMIBObjects": ciscoIetfDot11QosMIBObjects,
       "ciscoIetfDot11QosConfig": ciscoIetfDot11QosConfig,
       "cid11QosConfigTable": cid11QosConfigTable,
       "cid11QosConfigEntry": cid11QosConfigEntry,
       "cid11TrafficCategory": cid11TrafficCategory,
       "cid11CWmin": cid11CWmin,
       "cid11CWmax": cid11CWmax,
       "cid11CWPFactor": cid11CWPFactor,
       "cid11AIFS": cid11AIFS,
       "cid11TrafficPriority": cid11TrafficPriority,
       "cid11MSDULifetime": cid11MSDULifetime,
       "cid11QosSupportTable": cid11QosSupportTable,
       "cid11QosSupportEntry": cid11QosSupportEntry,
       "cid11QosOptionImplemented": cid11QosOptionImplemented,
       "cid11QueuesAvailable": cid11QueuesAvailable,
       "ciscoIetfDot11QosQueue": ciscoIetfDot11QosQueue,
       "cid11QueueTable": cid11QueueTable,
       "cid11QueueEntry": cid11QueueEntry,
       "cid11QueueSize": cid11QueueSize,
       "cid11QueuePeakSize": cid11QueuePeakSize,
       "ciscoIetfDot11QosStatistics": ciscoIetfDot11QosStatistics,
       "cid11QosStatisticsTable": cid11QosStatisticsTable,
       "cid11QosStatisticsEntry": cid11QosStatisticsEntry,
       "cid11QosReceivedMPDUs": cid11QosReceivedMPDUs,
       "cid11QosReceivedRetries": cid11QosReceivedRetries,
       "cid11QosDiscardedFrames": cid11QosDiscardedFrames,
       "cid11QosTransmittedFragments": cid11QosTransmittedFragments,
       "cid11QosFails": cid11QosFails,
       "cid11QosRetries": cid11QosRetries,
       "cid11QosMutipleRetries": cid11QosMutipleRetries,
       "cid11QosFrameDuplicates": cid11QosFrameDuplicates,
       "cid11QosReceivedFragments": cid11QosReceivedFragments,
       "cid11QosTransmittedFrames": cid11QosTransmittedFrames,
       "cid11QosIfStatisticsTable": cid11QosIfStatisticsTable,
       "cid11QosIfStatisticsEntry": cid11QosIfStatisticsEntry,
       "cid11QosIfDiscardedFragments": cid11QosIfDiscardedFragments,
       "ciscoIetfDot11QosMIBConformance": ciscoIetfDot11QosMIBConformance,
       "ciscoIetfDot11QosMIBCompliances": ciscoIetfDot11QosMIBCompliances,
       "ciscoIetfDot11QosMIBCompliance": ciscoIetfDot11QosMIBCompliance,
       "ciscoIetfDot11QosMIBGroups": ciscoIetfDot11QosMIBGroups,
       "ciscoIetfDot11QosConfigGroup": ciscoIetfDot11QosConfigGroup,
       "ciscoIetfDot11QosQueueGroup": ciscoIetfDot11QosQueueGroup,
       "ciscoIetfDot11QosStatsGroup": ciscoIetfDot11QosStatsGroup}
)
