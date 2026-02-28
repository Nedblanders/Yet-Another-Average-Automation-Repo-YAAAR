# SNMP MIB module (CISCO-WIRELESS-DOCS-IF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WIRELESS-DOCS-IF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:21:39 2026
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

(CwrdBm,) = mibBuilder.importSymbols(
    "CISCO-WIRELESS-TC-MIB",
    "CwrdBm")

(InterfaceIndex,
 InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "InterfaceIndexOrZero",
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
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoWirelessDocsIfMib = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 167)
)
if mibBuilder.loadTexts:
    ciscoWirelessDocsIfMib.setRevisions(
        ("2005-12-27 10:03",
         "2000-06-07 10:03")
    )
if mibBuilder.loadTexts:
    ciscoWirelessDocsIfMib.setLastUpdated("200512271003Z")
if mibBuilder.loadTexts:
    ciscoWirelessDocsIfMib.setOrganization("Cisco Systems - Wireless Engineering")
if mibBuilder.loadTexts:
    ciscoWirelessDocsIfMib.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: wireless-nms@cisco.com")
if mibBuilder.loadTexts:
    ciscoWirelessDocsIfMib.setDescription("This is the MIB Module for MCNS compliant Radio Frequency (RF) interfaces in wireless point-to-multipoint subscriber units (SU) and wireless Head-end (HE). Glossary : The following terms are used in the MIB definitions below. MCNS : Multimedia Cable Network System P2MP : Point-Multipoint wireless system consisting of Headend (HE) and Subscriber-units (SU). HE : Head-end SU : Subscriber-unit. Attached US channel : The upstream channel on which the SU is transmitting. codeword : Data unit in a FEC (forward error correction) process. OFDM : Orthogonal Frequency Division Multiplexing. ODU : Outdoor unit (antenna). UCD : Upstream Change Descriptor. Cisco Wireless DOCSIS MIB Organization: The Cisco Wireless DOCSIS MIB provides the following categories : * Groups/Tables that are common between HE and SU * Groups/Tables that apply to SU only * Groups/Tables that apply to HE only Groups/Tables that are common between HE and SU o. cwdIfChannelTable This represents the RF channel within which upstream and downstream sub-channels operate. There will one such RF channel per point-to-multipoint interface. A RF channel identifies the portion of the RF spectrum that will be used to create a broadcast domain that will be used for communication. This channel deploys a sub-channel plan, which is used by the upstreams and downstreams. The sub-channel number for a channel is determined based on the number of sub-channels allowed and sub-channel plan version. If the maximum number of sub-channels allowed is 4 and the sub-channel plan version is 1 the spectrum can be sub divided as shown below. reference center frequency of a channel | | v +===============+ | sub 1 | The whole spectrum is used +=======+=======+ so only one sub-channel. +===============+ | 2 | 3 | The spectrum is divided into +===============+ two sub-channels. +===============+ | 2 | 6 | 7 | The spectrum is divided into +===============+ three sub-channels. +===============+ | 4 | 5 | 3 | The spectrum is divided into +===============+ three sub-channels. +===+===+===+===+ | 4 | 5 | 6 | 7 | The spectrum is divided into +===+===+===+===+ 4 sub-channels The above sub-channel planning can be extended to allow maximum number of sub-channels to be 8, 26 etc. The objects in this group are configurable only at the head-end and are read-only at the subscriber end. o. cwdIfDownstreamChannelTable This table contains the configuration information and attributes of downstream channel. The objects in this group are configurable only at the head-end and are read-only at the subscriber end. o. cwdIfUpstreamChannelTable This table contains the configuration information and attributes of upstream channel. Parameters in this table are configurable only at the Head-end, and are read-only at the SU. Only the rows that pertain to the upstream used by the subscriber unit will be available at the SU. o. cwdIfQosProfileTable This table describes the attributes of each class of service. The entries in this table are referenced from the cwdIfHeServiceEntries or cwdIfSuServiceEntries. This table is implemented at both the SU and the HE. The SU need only maintain entries for the classes of service referenced by its cwdIfSuServiceTable. o. cwdIfSignalQualityTable At the SU, this table describes the PHY signal quality of downstream channels. At the HE, it describes the PHY signal quality of upstream channels. o. cwdIfModulationTable Describes modulation parameters associated with one or more Upstream or downstream channels. Groups/Tables that apply to SU only o. cwdIfSuMacTable This table describes the attributes of each SU MAC interface, extending the information available from ifEntry. An entry in this table exists for each ifEntry with an ifType of propDocsWirelessMacLayer(nnn). o. cwdIfSuStatusTable This table maintains a number of status objects and counters for Subscriber Units. An entry in this table exists for each ifEntry with an ifType of propDocsWirelessMacLayer(nnn). o. cwdIfSuServiceTable This table describes the attributes of each upstream service queue on a SU. Groups/Tables that apply to HE only o. cwdIfHeMacTable Describes the attributes of each HE MAC interface, extending the information available from ifEntry. An entry in this table exists for each ifEntry with an ifType of propDocsWirelessMacLayer(nnn). o. cwdIfHeStatusTable For the MAC layer, this group maintains a number of status objects and counters. An entry in this table exists for each ifEntry with an ifType of propDocsWirelessMacLayer(nnn). o. cwdIfHeServiceTable This table describes the attributes of upstream service queues in a Head-end System. Entries in this table exist for each ifEntry with an ifType of propDocsWirelessMacLayer(nnn), and for each service queue (Service ID) within this MAC layer. Entries in this table are created with the creation of individual Service IDs by the MAC layer and removed when a Service ID is removed.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CwdIfMibObjects_ObjectIdentity = ObjectIdentity
cwdIfMibObjects = _CwdIfMibObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1)
)
_CwdIfBaseObjects_ObjectIdentity = ObjectIdentity
cwdIfBaseObjects = _CwdIfBaseObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1)
)
_CwdIfChannelTable_Object = MibTable
cwdIfChannelTable = _CwdIfChannelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cwdIfChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfChannelTable.setDescription("This table describes the attributes of a channel group which consists of one or more downstream and upstream channels. ")
_CwdIfChannelEntry_Object = MibTableRow
cwdIfChannelEntry = _CwdIfChannelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 1, 1)
)
cwdIfChannelEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwdIfChannelEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfChannelEntry.setDescription("List of attributes for a single Channel. There is one per Point-to-multipoint card. An entry in this table exists for each ifEntry with an ifType of propDocsWirelessMacLayer(nnn).")


class _CwdIfChannelUpFrequency_Type(Integer32):
    """Custom type cwdIfChannelUpFrequency based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 60000000),
    )


_CwdIfChannelUpFrequency_Type.__name__ = "Integer32"
_CwdIfChannelUpFrequency_Object = MibTableColumn
cwdIfChannelUpFrequency = _CwdIfChannelUpFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 1, 1, 1),
    _CwdIfChannelUpFrequency_Type()
)
cwdIfChannelUpFrequency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfChannelUpFrequency.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfChannelUpFrequency.setUnits("kHz")
if mibBuilder.loadTexts:
    cwdIfChannelUpFrequency.setDescription("The reference center frequency used by the upstream channels in this channel.")


class _CwdIfChannelUpWidth_Type(Integer32):
    """Custom type cwdIfChannelUpWidth based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500000),
    )


_CwdIfChannelUpWidth_Type.__name__ = "Integer32"
_CwdIfChannelUpWidth_Object = MibTableColumn
cwdIfChannelUpWidth = _CwdIfChannelUpWidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 1, 1, 2),
    _CwdIfChannelUpWidth_Type()
)
cwdIfChannelUpWidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfChannelUpWidth.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfChannelUpWidth.setUnits("kHz")
if mibBuilder.loadTexts:
    cwdIfChannelUpWidth.setDescription("The maximum bandwidth that can be used by any upstream channel. The sum of the bandwidths used by all upstream channels created within this channel cannot exceed this value.")


class _CwdIfChannelDownFrequency_Type(Integer32):
    """Custom type cwdIfChannelDownFrequency based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 60000000),
    )


_CwdIfChannelDownFrequency_Type.__name__ = "Integer32"
_CwdIfChannelDownFrequency_Object = MibTableColumn
cwdIfChannelDownFrequency = _CwdIfChannelDownFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 1, 1, 3),
    _CwdIfChannelDownFrequency_Type()
)
cwdIfChannelDownFrequency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfChannelDownFrequency.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfChannelDownFrequency.setUnits("kHz")
if mibBuilder.loadTexts:
    cwdIfChannelDownFrequency.setDescription("The reference center frequency used by the downstream channels in this channel.")


class _CwdIfChannelDownWidth_Type(Integer32):
    """Custom type cwdIfChannelDownWidth based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500000),
    )


_CwdIfChannelDownWidth_Type.__name__ = "Integer32"
_CwdIfChannelDownWidth_Object = MibTableColumn
cwdIfChannelDownWidth = _CwdIfChannelDownWidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 1, 1, 4),
    _CwdIfChannelDownWidth_Type()
)
cwdIfChannelDownWidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfChannelDownWidth.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfChannelDownWidth.setUnits("kHz")
if mibBuilder.loadTexts:
    cwdIfChannelDownWidth.setDescription("The maximum bandwidth that can be used by any downstream channel. The sum of the bandwidths used by all downstream channels created within this channel cannot exceed this value.")


class _CwdIfChannelMiniSlotTimeBaseTick_Type(Integer32):
    """Custom type cwdIfChannelMiniSlotTimeBaseTick based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 102400000),
    )


_CwdIfChannelMiniSlotTimeBaseTick_Type.__name__ = "Integer32"
_CwdIfChannelMiniSlotTimeBaseTick_Object = MibTableColumn
cwdIfChannelMiniSlotTimeBaseTick = _CwdIfChannelMiniSlotTimeBaseTick_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 1, 1, 5),
    _CwdIfChannelMiniSlotTimeBaseTick_Type()
)
cwdIfChannelMiniSlotTimeBaseTick.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfChannelMiniSlotTimeBaseTick.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfChannelMiniSlotTimeBaseTick.setUnits("Microseconds")
if mibBuilder.loadTexts:
    cwdIfChannelMiniSlotTimeBaseTick.setDescription("This object represents a unit of measurement of mini-slots. Upstream mini-slots and bandwidth allocations are done in multiples of this unit of time.")
_CwdIfChannelSubChannelPlanVer_Type = Unsigned32
_CwdIfChannelSubChannelPlanVer_Object = MibTableColumn
cwdIfChannelSubChannelPlanVer = _CwdIfChannelSubChannelPlanVer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 1, 1, 6),
    _CwdIfChannelSubChannelPlanVer_Type()
)
cwdIfChannelSubChannelPlanVer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfChannelSubChannelPlanVer.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfChannelSubChannelPlanVer.setReference("Firestorm(P2MP) Sub-Channel Plan Specification - ENG-51192")
if mibBuilder.loadTexts:
    cwdIfChannelSubChannelPlanVer.setDescription("This object represents the sub-channel plan version number common to both upstream and downstream supported by the hardware.")
_CwdIfDownstreamChannelTable_Object = MibTable
cwdIfDownstreamChannelTable = _CwdIfDownstreamChannelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cwdIfDownstreamChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfDownstreamChannelTable.setDescription("This table describes the attributes of downstream channels (frequency bands).")
_CwdIfDownstreamChannelEntry_Object = MibTableRow
cwdIfDownstreamChannelEntry = _CwdIfDownstreamChannelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 2, 1)
)
cwdIfDownstreamChannelEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwdIfDownstreamChannelEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfDownstreamChannelEntry.setDescription("List of attributes for a single downstream channel. The index to this table is an ifIndex with an ifType of propDocsWirelessDownStream(nnn). ")


class _CwdIfDownChannelSubChannelNumber_Type(Integer32):
    """Custom type cwdIfDownChannelSubChannelNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_CwdIfDownChannelSubChannelNumber_Type.__name__ = "Integer32"
_CwdIfDownChannelSubChannelNumber_Object = MibTableColumn
cwdIfDownChannelSubChannelNumber = _CwdIfDownChannelSubChannelNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 2, 1, 1),
    _CwdIfDownChannelSubChannelNumber_Type()
)
cwdIfDownChannelSubChannelNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfDownChannelSubChannelNumber.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfDownChannelSubChannelNumber.setDescription("This identifies the sub-channel used by this downstream. The value of this object determines the usability of the other downstream channels.")


class _CwdIfDownChannelId_Type(Integer32):
    """Custom type cwdIfDownChannelId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CwdIfDownChannelId_Type.__name__ = "Integer32"
_CwdIfDownChannelId_Object = MibTableColumn
cwdIfDownChannelId = _CwdIfDownChannelId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 2, 1, 2),
    _CwdIfDownChannelId_Type()
)
cwdIfDownChannelId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfDownChannelId.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfDownChannelId.setDescription("The internal (DOCSIS) identification of the downstream channel within this particular MAC interface. If the interface is down, the object returns the last assigned value. If the downstream channel ID is unknown, this object returns a value of 0.")


class _CwdIfDownChannelFrequency_Type(Integer32):
    """Custom type cwdIfDownChannelFrequency based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 60000000),
    )


_CwdIfDownChannelFrequency_Type.__name__ = "Integer32"
_CwdIfDownChannelFrequency_Object = MibTableColumn
cwdIfDownChannelFrequency = _CwdIfDownChannelFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 2, 1, 3),
    _CwdIfDownChannelFrequency_Type()
)
cwdIfDownChannelFrequency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfDownChannelFrequency.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfDownChannelFrequency.setUnits("kHz")
if mibBuilder.loadTexts:
    cwdIfDownChannelFrequency.setDescription("The downstream center frequency associated with this channel. The channel settings determine this value.")


class _CwdIfDownChannelWidth_Type(Integer32):
    """Custom type cwdIfDownChannelWidth based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500000),
    )


_CwdIfDownChannelWidth_Type.__name__ = "Integer32"
_CwdIfDownChannelWidth_Object = MibTableColumn
cwdIfDownChannelWidth = _CwdIfDownChannelWidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 2, 1, 4),
    _CwdIfDownChannelWidth_Type()
)
cwdIfDownChannelWidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfDownChannelWidth.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfDownChannelWidth.setUnits("kHz")
if mibBuilder.loadTexts:
    cwdIfDownChannelWidth.setDescription("The bandwidth of this downstream channel. The channel settings determine this value.")


class _CwdIfDownChannelPower_Type(Integer32):
    """Custom type cwdIfDownChannelPower based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-80, 50),
    )


_CwdIfDownChannelPower_Type.__name__ = "Integer32"
_CwdIfDownChannelPower_Object = MibTableColumn
cwdIfDownChannelPower = _CwdIfDownChannelPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 2, 1, 5),
    _CwdIfDownChannelPower_Type()
)
cwdIfDownChannelPower.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfDownChannelPower.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfDownChannelPower.setUnits("dBm - decibel milliwatts")
if mibBuilder.loadTexts:
    cwdIfDownChannelPower.setDescription("At the HE, the operational transmit power. At the SU, the received power level. May be set to zero at the SU if power level measurement is not supported. If the interface is down, this object returns the configured value (if at HE), the most current value (if at SU) or zero (if not supported by the implementation).")
_CwdIfDownChannelModProfileIndex_Type = Unsigned32
_CwdIfDownChannelModProfileIndex_Object = MibTableColumn
cwdIfDownChannelModProfileIndex = _CwdIfDownChannelModProfileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 2, 1, 6),
    _CwdIfDownChannelModProfileIndex_Type()
)
cwdIfDownChannelModProfileIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfDownChannelModProfileIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfDownChannelModProfileIndex.setDescription("An index into cwdIfModulationTable that describes modulation characteristics of this channel. This object returns 0 if the cwdIfModulationTable does not exist, or there is no corresponding row in that table that describes modulation characteristics of this channel.")
_CwdIfUpstreamChannelTable_Object = MibTable
cwdIfUpstreamChannelTable = _CwdIfUpstreamChannelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cwdIfUpstreamChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfUpstreamChannelTable.setDescription("Describes the attributes of attached upstream channels.")
_CwdIfUpstreamChannelEntry_Object = MibTableRow
cwdIfUpstreamChannelEntry = _CwdIfUpstreamChannelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 4, 1)
)
cwdIfUpstreamChannelEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwdIfUpstreamChannelEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfUpstreamChannelEntry.setDescription("List of attributes for a single upstream channel. The primary index is an ifIndex with an ifType of propDocsWirelessUpstream(nnn).")


class _CwdIfUpChannelSubChannelNumber_Type(Integer32):
    """Custom type cwdIfUpChannelSubChannelNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_CwdIfUpChannelSubChannelNumber_Type.__name__ = "Integer32"
_CwdIfUpChannelSubChannelNumber_Object = MibTableColumn
cwdIfUpChannelSubChannelNumber = _CwdIfUpChannelSubChannelNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 4, 1, 1),
    _CwdIfUpChannelSubChannelNumber_Type()
)
cwdIfUpChannelSubChannelNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfUpChannelSubChannelNumber.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfUpChannelSubChannelNumber.setDescription("This identifies the sub-channel used by this upstream.")


class _CwdIfUpChannelId_Type(Integer32):
    """Custom type cwdIfUpChannelId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CwdIfUpChannelId_Type.__name__ = "Integer32"
_CwdIfUpChannelId_Object = MibTableColumn
cwdIfUpChannelId = _CwdIfUpChannelId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 4, 1, 2),
    _CwdIfUpChannelId_Type()
)
cwdIfUpChannelId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfUpChannelId.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfUpChannelId.setDescription("The internal (DOCSIS) identification of the upstream channel within this particular MAC interface. If the interface is down, the object returns the most current value. If the upstream channel ID is unknown, this object returns a value of 0.")


class _CwdIfUpChannelFrequency_Type(Integer32):
    """Custom type cwdIfUpChannelFrequency based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 60000000),
    )


_CwdIfUpChannelFrequency_Type.__name__ = "Integer32"
_CwdIfUpChannelFrequency_Object = MibTableColumn
cwdIfUpChannelFrequency = _CwdIfUpChannelFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 4, 1, 3),
    _CwdIfUpChannelFrequency_Type()
)
cwdIfUpChannelFrequency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfUpChannelFrequency.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfUpChannelFrequency.setUnits("kHz")
if mibBuilder.loadTexts:
    cwdIfUpChannelFrequency.setDescription("The center of the upstream frequency associated with this channel. The channel settings determine this value.")


class _CwdIfUpChannelWidth_Type(Integer32):
    """Custom type cwdIfUpChannelWidth based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500000),
    )


_CwdIfUpChannelWidth_Type.__name__ = "Integer32"
_CwdIfUpChannelWidth_Object = MibTableColumn
cwdIfUpChannelWidth = _CwdIfUpChannelWidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 4, 1, 4),
    _CwdIfUpChannelWidth_Type()
)
cwdIfUpChannelWidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfUpChannelWidth.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfUpChannelWidth.setUnits("kHz")
if mibBuilder.loadTexts:
    cwdIfUpChannelWidth.setDescription("The bandwidth of this upstream channel. The channel settings determine this value.")


class _CwdIfUpChannelTargetPower_Type(Integer32):
    """Custom type cwdIfUpChannelTargetPower based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-80, 50),
    )


_CwdIfUpChannelTargetPower_Type.__name__ = "Integer32"
_CwdIfUpChannelTargetPower_Object = MibTableColumn
cwdIfUpChannelTargetPower = _CwdIfUpChannelTargetPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 4, 1, 5),
    _CwdIfUpChannelTargetPower_Type()
)
cwdIfUpChannelTargetPower.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfUpChannelTargetPower.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfUpChannelTargetPower.setUnits("dBm - decibel milliwatts")
if mibBuilder.loadTexts:
    cwdIfUpChannelTargetPower.setDescription("The target receive power of this upstream channel at the headend and the transmit power of the channel at the subscriber end.")
_CwdIfUpChannelModProfileIndex_Type = Unsigned32
_CwdIfUpChannelModProfileIndex_Object = MibTableColumn
cwdIfUpChannelModProfileIndex = _CwdIfUpChannelModProfileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 4, 1, 6),
    _CwdIfUpChannelModProfileIndex_Type()
)
cwdIfUpChannelModProfileIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfUpChannelModProfileIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfUpChannelModProfileIndex.setDescription("An index into cwdIfModulationTable that describes modulation characteristics of this channel. This object returns 0 if the cwdIfModulationTable does not exist or is empty.")
_CwdIfUpChannelSlotSize_Type = Unsigned32
_CwdIfUpChannelSlotSize_Object = MibTableColumn
cwdIfUpChannelSlotSize = _CwdIfUpChannelSlotSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 4, 1, 7),
    _CwdIfUpChannelSlotSize_Type()
)
cwdIfUpChannelSlotSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfUpChannelSlotSize.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfUpChannelSlotSize.setDescription("The number of units of time-slot (measured by cwdIfChannelMiniSlotTimeBaseTick) in each upstream mini-slot. Returns zero if the value is undefined or unknown.")
_CwdIfUpChannelTxTimingOffset_Type = Unsigned32
_CwdIfUpChannelTxTimingOffset_Object = MibTableColumn
cwdIfUpChannelTxTimingOffset = _CwdIfUpChannelTxTimingOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 4, 1, 8),
    _CwdIfUpChannelTxTimingOffset_Type()
)
cwdIfUpChannelTxTimingOffset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfUpChannelTxTimingOffset.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfUpChannelTxTimingOffset.setDescription("A measure of the current round trip time at the SU, or the maximum round trip time seen by the HE. Used for timing of SU upstream transmissions to ensure synchronized arrivals at the HE. Units are in terms of (cwdIfChannelMiniSlotTimeBaseTick/64).")


class _CwdIfUpChannelRangBackoffStart_Type(Integer32):
    """Custom type cwdIfUpChannelRangBackoffStart based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16),
    )


_CwdIfUpChannelRangBackoffStart_Type.__name__ = "Integer32"
_CwdIfUpChannelRangBackoffStart_Object = MibTableColumn
cwdIfUpChannelRangBackoffStart = _CwdIfUpChannelRangBackoffStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 4, 1, 9),
    _CwdIfUpChannelRangBackoffStart_Type()
)
cwdIfUpChannelRangBackoffStart.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfUpChannelRangBackoffStart.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfUpChannelRangBackoffStart.setDescription("This value determines the initial contention resolution back-off window used by the SU when attempting to transmit an initial ranging request. The SU randomly selects a number within the back-off window defined by this parameter then defers this number of contention transmit opportunities before actually attempting the transmission. Expressed as a power of 2. A value of 16 at the HE indicates that a proprietary adaptive retry mechanism is to be used.")


class _CwdIfUpChannelRangBackoffEnd_Type(Integer32):
    """Custom type cwdIfUpChannelRangBackoffEnd based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16),
    )


_CwdIfUpChannelRangBackoffEnd_Type.__name__ = "Integer32"
_CwdIfUpChannelRangBackoffEnd_Object = MibTableColumn
cwdIfUpChannelRangBackoffEnd = _CwdIfUpChannelRangBackoffEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 4, 1, 10),
    _CwdIfUpChannelRangBackoffEnd_Type()
)
cwdIfUpChannelRangBackoffEnd.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfUpChannelRangBackoffEnd.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfUpChannelRangBackoffEnd.setDescription("This value determines the final contention resolution back-off window used by the SU when attempting to transmit an initial ranging request. The SU randomly selects a number within the back-off window defined by this parameter then defers this number of contention transmit opportunities before actually attempting the transmission. Expressed as a power of 2. A value of 16 at the HE indicates that a proprietary adaptive retry mechanism is to be used.")


class _CwdIfUpChannelTxBackoffStart_Type(Integer32):
    """Custom type cwdIfUpChannelTxBackoffStart based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16),
    )


_CwdIfUpChannelTxBackoffStart_Type.__name__ = "Integer32"
_CwdIfUpChannelTxBackoffStart_Object = MibTableColumn
cwdIfUpChannelTxBackoffStart = _CwdIfUpChannelTxBackoffStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 4, 1, 11),
    _CwdIfUpChannelTxBackoffStart_Type()
)
cwdIfUpChannelTxBackoffStart.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfUpChannelTxBackoffStart.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfUpChannelTxBackoffStart.setDescription("This value determines the initial contention resolution back-off window used by the SU when attempting to transmit data packets. The SU randomly selects a number within the back-off window defined by this parameter then defers this number of contention transmit opportunities before actually attempting the transmission. Expressed as a power of 2. A value of 16 at the HE indicates that a proprietary adaptive retry mechanism is to be used.")


class _CwdIfUpChannelTxBackoffEnd_Type(Integer32):
    """Custom type cwdIfUpChannelTxBackoffEnd based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16),
    )


_CwdIfUpChannelTxBackoffEnd_Type.__name__ = "Integer32"
_CwdIfUpChannelTxBackoffEnd_Object = MibTableColumn
cwdIfUpChannelTxBackoffEnd = _CwdIfUpChannelTxBackoffEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 4, 1, 12),
    _CwdIfUpChannelTxBackoffEnd_Type()
)
cwdIfUpChannelTxBackoffEnd.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfUpChannelTxBackoffEnd.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfUpChannelTxBackoffEnd.setDescription("This value determines the final contention resolution back-off window used by the SU when attempting to transmit data packets. The SU randomly selects a number within the back-off window defined by this parameter then defers this number of contention transmit opportunities before actually attempting the transmission. Expressed as a power of 2. A value of 16 at the HE indicates that a proprietary adaptive retry mechanism is to be used.")
_CwdIfQosProfileTable_Object = MibTable
cwdIfQosProfileTable = _CwdIfQosProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cwdIfQosProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfQosProfileTable.setDescription("Describes the attributes for each class of service.")
_CwdIfQosProfileEntry_Object = MibTableRow
cwdIfQosProfileEntry = _CwdIfQosProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 5, 1)
)
cwdIfQosProfileEntry.setIndexNames(
    (0, "CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfQosProfIndex"),
)
if mibBuilder.loadTexts:
    cwdIfQosProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfQosProfileEntry.setDescription("Describes the attributes for a single class of service. The row operation for this table is as follows: 1. This table will be implemented as read-only at the SU. SU entries are created by the agent based on information in REG-REQ MAC messages received at the SU from HE or based on information extracted from the TFTP option file 2. Creation of entries in this table is controlled by the value of cwdIfHeQosProfilePermissions. 3. There can be default entries created by the agent at the initialization time. 3. If a table is created by agent, there should only be a single entry for each Class of Service. Multiple entries with the same Class of Service parameters are not recommended as it doesn't add any extra benefit and creates extra processing of a row in the table. 4. You CAN modify a row when it is active provided you have the right cwdIfHeQosProfilePermissions. You can also change the row to notInService and change the values. An entry in this table cannot be removed while it is referenced by an entry in cwdIfSuServiceTable (Subscriber Unit) or cwdIfHeServiceTable (Head-end System). An entry in this table cannot be modified while it is referenced by an entry in cwdIfHeServiceTable. 5. If the cwdIfHeQosProfilePermissions is createBySubscriberUnits(2) then that row cannot be modified by the management system. 6. Any arbitrary integer within the range can be used as index to create a row.")


class _CwdIfQosProfIndex_Type(Integer32):
    """Custom type cwdIfQosProfIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16383),
    )


_CwdIfQosProfIndex_Type.__name__ = "Integer32"
_CwdIfQosProfIndex_Object = MibTableColumn
cwdIfQosProfIndex = _CwdIfQosProfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 5, 1, 1),
    _CwdIfQosProfIndex_Type()
)
cwdIfQosProfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwdIfQosProfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfQosProfIndex.setDescription("The index value which uniquely identifies an entry in the cwdIfQosProfileTable. Any arbitrary integer within the range can be used as index to create a row.")


class _CwdIfQosProfPriority_Type(Integer32):
    """Custom type cwdIfQosProfPriority based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_CwdIfQosProfPriority_Type.__name__ = "Integer32"
_CwdIfQosProfPriority_Object = MibTableColumn
cwdIfQosProfPriority = _CwdIfQosProfPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 5, 1, 2),
    _CwdIfQosProfPriority_Type()
)
cwdIfQosProfPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwdIfQosProfPriority.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfQosProfPriority.setDescription("A relative priority assigned to this service when allocating bandwidth. Zero indicates lowest priority. seven highest. Interpretation of priority is device-specific.")


class _CwdIfQosProfMaxUpBandwidth_Type(Integer32):
    """Custom type cwdIfQosProfMaxUpBandwidth based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000000),
    )


_CwdIfQosProfMaxUpBandwidth_Type.__name__ = "Integer32"
_CwdIfQosProfMaxUpBandwidth_Object = MibTableColumn
cwdIfQosProfMaxUpBandwidth = _CwdIfQosProfMaxUpBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 5, 1, 3),
    _CwdIfQosProfMaxUpBandwidth_Type()
)
cwdIfQosProfMaxUpBandwidth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwdIfQosProfMaxUpBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfQosProfMaxUpBandwidth.setDescription("The maximum upstream bandwidth, in bits per second, allowed for a service with this service class. Zero if there is no restriction of upstream bandwidth.")


class _CwdIfQosProfGuarUpBandwidth_Type(Integer32):
    """Custom type cwdIfQosProfGuarUpBandwidth based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000000),
    )


_CwdIfQosProfGuarUpBandwidth_Type.__name__ = "Integer32"
_CwdIfQosProfGuarUpBandwidth_Object = MibTableColumn
cwdIfQosProfGuarUpBandwidth = _CwdIfQosProfGuarUpBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 5, 1, 4),
    _CwdIfQosProfGuarUpBandwidth_Type()
)
cwdIfQosProfGuarUpBandwidth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwdIfQosProfGuarUpBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfQosProfGuarUpBandwidth.setDescription("Minimum guaranteed upstream bandwidth, in bits per second, allowed for a service with this service class.")


class _CwdIfQosProfMaxDownBandwidth_Type(Integer32):
    """Custom type cwdIfQosProfMaxDownBandwidth based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000000),
    )


_CwdIfQosProfMaxDownBandwidth_Type.__name__ = "Integer32"
_CwdIfQosProfMaxDownBandwidth_Object = MibTableColumn
cwdIfQosProfMaxDownBandwidth = _CwdIfQosProfMaxDownBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 5, 1, 5),
    _CwdIfQosProfMaxDownBandwidth_Type()
)
cwdIfQosProfMaxDownBandwidth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwdIfQosProfMaxDownBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfQosProfMaxDownBandwidth.setDescription("The maximum downstream bandwidth, in bits per second, allowed for a service with this service class. Zero if there is no restriction of downstream bandwidth.")


class _CwdIfQosProfMaxTxBurst_Type(Integer32):
    """Custom type cwdIfQosProfMaxTxBurst based on Integer32"""
    defaultValue = 0


_CwdIfQosProfMaxTxBurst_Type.__name__ = "Integer32"
_CwdIfQosProfMaxTxBurst_Object = MibTableColumn
cwdIfQosProfMaxTxBurst = _CwdIfQosProfMaxTxBurst_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 5, 1, 6),
    _CwdIfQosProfMaxTxBurst_Type()
)
cwdIfQosProfMaxTxBurst.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwdIfQosProfMaxTxBurst.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfQosProfMaxTxBurst.setDescription("The maximum number of mini-slots that may be requested for a single upstream transmission. A value of zero means there is no limit.")


class _CwdIfQosProfBaselinePrivacy_Type(TruthValue):
    """Custom type cwdIfQosProfBaselinePrivacy based on TruthValue"""
    defaultValue = 2


_CwdIfQosProfBaselinePrivacy_Type.__name__ = "TruthValue"
_CwdIfQosProfBaselinePrivacy_Object = MibTableColumn
cwdIfQosProfBaselinePrivacy = _CwdIfQosProfBaselinePrivacy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 5, 1, 7),
    _CwdIfQosProfBaselinePrivacy_Type()
)
cwdIfQosProfBaselinePrivacy.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwdIfQosProfBaselinePrivacy.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfQosProfBaselinePrivacy.setDescription("Indicates whether Baseline Privacy is enabled for this service class.")
_CwdIfQosProfStatus_Type = RowStatus
_CwdIfQosProfStatus_Object = MibTableColumn
cwdIfQosProfStatus = _CwdIfQosProfStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 5, 1, 8),
    _CwdIfQosProfStatus_Type()
)
cwdIfQosProfStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwdIfQosProfStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfQosProfStatus.setDescription("Controls and reflects the status of rows in this table.")
_CwdIfSignalQualityTable_Object = MibTable
cwdIfSignalQualityTable = _CwdIfSignalQualityTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 6)
)
if mibBuilder.loadTexts:
    cwdIfSignalQualityTable.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSignalQualityTable.setDescription("At the SU, this table describes the PHY signal quality of downstream channels. At the HE, this table describes the PHY signal quality of upstream channels.")
_CwdIfSignalQualityEntry_Object = MibTableRow
cwdIfSignalQualityEntry = _CwdIfSignalQualityEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 6, 1)
)
cwdIfSignalQualityEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwdIfSignalQualityEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSignalQualityEntry.setDescription("At the SU, describes the PHY signal quality of a downstream channel. At the HE, describes the PHY signal quality of an upstream channel. An entry in this table exists for each ifEntry with an ifType of propDocsWirelessUpstream(nnn) for Head-End Systems and propDocsWirelessDownstream(nnn) for Subscriber units.")
_CwdIfSigQIncludesContention_Type = TruthValue
_CwdIfSigQIncludesContention_Object = MibTableColumn
cwdIfSigQIncludesContention = _CwdIfSigQIncludesContention_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 6, 1, 1),
    _CwdIfSigQIncludesContention_Type()
)
cwdIfSigQIncludesContention.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSigQIncludesContention.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSigQIncludesContention.setDescription("true(1) if this HE includes contention intervals in the counters in this table. Always false(2) for SUs.")
_CwdIfSigQUnerroreds_Type = Counter32
_CwdIfSigQUnerroreds_Object = MibTableColumn
cwdIfSigQUnerroreds = _CwdIfSigQUnerroreds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 6, 1, 2),
    _CwdIfSigQUnerroreds_Type()
)
cwdIfSigQUnerroreds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSigQUnerroreds.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSigQUnerroreds.setDescription("Codewords received on this channel without error. This includes all codewords, whether or not they were part of frames destined for this device.")
_CwdIfSigQCorrecteds_Type = Counter32
_CwdIfSigQCorrecteds_Object = MibTableColumn
cwdIfSigQCorrecteds = _CwdIfSigQCorrecteds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 6, 1, 3),
    _CwdIfSigQCorrecteds_Type()
)
cwdIfSigQCorrecteds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSigQCorrecteds.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSigQCorrecteds.setDescription("Codewords received on this channel with correctable errors. This includes all codewords, whether or not they were part of frames destined for this device.")
_CwdIfSigQUncorrectables_Type = Counter32
_CwdIfSigQUncorrectables_Object = MibTableColumn
cwdIfSigQUncorrectables = _CwdIfSigQUncorrectables_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 6, 1, 4),
    _CwdIfSigQUncorrectables_Type()
)
cwdIfSigQUncorrectables.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSigQUncorrectables.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSigQUncorrectables.setDescription("Codewords received on this channel with uncorrectable errors. This includes all codewords, whether or not they were part of frames destined for this device.")
_CwdIfSigQSignalNoise_Type = CwrdBm
_CwdIfSigQSignalNoise_Object = MibTableColumn
cwdIfSigQSignalNoise = _CwdIfSigQSignalNoise_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 6, 1, 5),
    _CwdIfSigQSignalNoise_Type()
)
cwdIfSigQSignalNoise.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSigQSignalNoise.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSigQSignalNoise.setDescription("Signal to Interference plus Noise ratio as perceived for this channel.")
_CwdIfModulationTable_Object = MibTable
cwdIfModulationTable = _CwdIfModulationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 7)
)
if mibBuilder.loadTexts:
    cwdIfModulationTable.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfModulationTable.setDescription("Describes modulation parameters associated with one or more upstream and/or downstream channels.")
_CwdIfModulationEntry_Object = MibTableRow
cwdIfModulationEntry = _CwdIfModulationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 7, 1)
)
cwdIfModulationEntry.setIndexNames(
    (0, "CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfModIndex"),
)
if mibBuilder.loadTexts:
    cwdIfModulationEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfModulationEntry.setDescription("Describes a modulation profile for one or more upstream and downstream channels. Initial default entries may be created at system initialization time by the agent. The row operation for this table is as follows : 1. Any arbitrary index within the range can be used to create a row. 2. No individual non-index objects have to be specified in order to create an entry in this table. 3. CreateAndWait is not supported. 4. You can update/change the values in a row when the row is active. 5. The rows can be destroyed any time. ")


class _CwdIfModIndex_Type(Integer32):
    """Custom type cwdIfModIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwdIfModIndex_Type.__name__ = "Integer32"
_CwdIfModIndex_Object = MibTableColumn
cwdIfModIndex = _CwdIfModIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 7, 1, 1),
    _CwdIfModIndex_Type()
)
cwdIfModIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwdIfModIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfModIndex.setDescription("An index into the Channel Modulation table (cwdIfModulationTable) representing modulation parameters of a channel.")
_CwdIfModRowStatus_Type = RowStatus
_CwdIfModRowStatus_Object = MibTableColumn
cwdIfModRowStatus = _CwdIfModRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 7, 1, 2),
    _CwdIfModRowStatus_Type()
)
cwdIfModRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwdIfModRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfModRowStatus.setDescription("Controls and reflects the status of rows in this table.")


class _CwdIfModBandwidth_Type(Integer32):
    """Custom type cwdIfModBandwidth based on Integer32"""
    defaultValue = 6000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500000),
    )


_CwdIfModBandwidth_Type.__name__ = "Integer32"
_CwdIfModBandwidth_Object = MibTableColumn
cwdIfModBandwidth = _CwdIfModBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 7, 1, 3),
    _CwdIfModBandwidth_Type()
)
cwdIfModBandwidth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwdIfModBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfModBandwidth.setUnits("kHz")
if mibBuilder.loadTexts:
    cwdIfModBandwidth.setDescription("The maximum bandwidth that can be used by a channel with using this modulation profile.")


class _CwdIfModThroughput_Type(Integer32):
    """Custom type cwdIfModThroughput based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 50000000),
    )


_CwdIfModThroughput_Type.__name__ = "Integer32"
_CwdIfModThroughput_Object = MibTableColumn
cwdIfModThroughput = _CwdIfModThroughput_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 7, 1, 4),
    _CwdIfModThroughput_Type()
)
cwdIfModThroughput.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwdIfModThroughput.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfModThroughput.setUnits("bps")
if mibBuilder.loadTexts:
    cwdIfModThroughput.setDescription("This represents the throughput expected of the identified radio link.")


class _CwdIfModBurstLength_Type(Integer32):
    """Custom type cwdIfModBurstLength based on Integer32"""
    defaultValue = 3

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
        *(("veryShort", 1),
          ("short", 2),
          ("medium", 3),
          ("long", 4))
    )


_CwdIfModBurstLength_Type.__name__ = "Integer32"
_CwdIfModBurstLength_Object = MibTableColumn
cwdIfModBurstLength = _CwdIfModBurstLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 7, 1, 5),
    _CwdIfModBurstLength_Type()
)
cwdIfModBurstLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwdIfModBurstLength.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfModBurstLength.setDescription("The duration of the OFDM burst used by the physical layer. This is also the duration of the MAC minislot. Not all the settings will be supported by a particular ODU. Consult the capabilities of the ODU to determine the best burst length setting to use. The exact durations are hardware and implementation dependent.")


class _CwdIfModMultipathRobustness_Type(Integer32):
    """Custom type cwdIfModMultipathRobustness based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("standard", 1),
          ("high", 2))
    )


_CwdIfModMultipathRobustness_Type.__name__ = "Integer32"
_CwdIfModMultipathRobustness_Object = MibTableColumn
cwdIfModMultipathRobustness = _CwdIfModMultipathRobustness_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 1, 7, 1, 6),
    _CwdIfModMultipathRobustness_Type()
)
cwdIfModMultipathRobustness.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwdIfModMultipathRobustness.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfModMultipathRobustness.setDescription("The quantitative level of robustness to multipath (also known as delay spread tolerance). The degree of multipath in the environment will vary with deployment. Consult installation and deployment documentation to determine the best setting to use.")
_CwdIfSuObjects_ObjectIdentity = ObjectIdentity
cwdIfSuObjects = _CwdIfSuObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2)
)
_CwdIfSuMacTable_Object = MibTable
cwdIfSuMacTable = _CwdIfSuMacTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cwdIfSuMacTable.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuMacTable.setDescription("Describes the attributes of each SU MAC interface, extending the information available from ifEntry.")
_CwdIfSuMacEntry_Object = MibTableRow
cwdIfSuMacEntry = _CwdIfSuMacEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 1, 1)
)
cwdIfSuMacEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwdIfSuMacEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuMacEntry.setDescription("An entry containing objects describing attributes of each MAC entry, extending the information in ifEntry. An entry in this table exists for each ifEntry with an ifType of propDocsWirelessMacLayer(nnn).")
_CwdIfSuHeAddress_Type = MacAddress
_CwdIfSuHeAddress_Object = MibTableColumn
cwdIfSuHeAddress = _CwdIfSuHeAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 1, 1, 1),
    _CwdIfSuHeAddress_Type()
)
cwdIfSuHeAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuHeAddress.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuHeAddress.setDescription("Identifies the HE that controls this MAC domain. At the SU, this will be the source address from SYNC, MAP, and other MAC-layer messages. If the HE is unknown, returns 00-00-00-00-00-00.")


class _CwdIfSuCapabilities_Type(Bits):
    """Custom type cwdIfSuCapabilities based on Bits"""
    namedValues = NamedValues(
        *(("atmCells", 0),
          ("concatenation", 1))
    )

_CwdIfSuCapabilities_Type.__name__ = "Bits"
_CwdIfSuCapabilities_Object = MibTableColumn
cwdIfSuCapabilities = _CwdIfSuCapabilities_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 1, 1, 2),
    _CwdIfSuCapabilities_Type()
)
cwdIfSuCapabilities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuCapabilities.setDescription("Identifies the capabilities of the MAC implementation at this interface. Note that packet transmission is always supported. Therefore, there is no specific bit required to explicitly indicate this capability.")


class _CwdIfSuRangingRespTimeout_Type(TimeInterval):
    """Custom type cwdIfSuRangingRespTimeout based on TimeInterval"""
    defaultValue = 20


_CwdIfSuRangingRespTimeout_Type.__name__ = "TimeInterval"
_CwdIfSuRangingRespTimeout_Object = MibTableColumn
cwdIfSuRangingRespTimeout = _CwdIfSuRangingRespTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 1, 1, 3),
    _CwdIfSuRangingRespTimeout_Type()
)
cwdIfSuRangingRespTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfSuRangingRespTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuRangingRespTimeout.setReference("Data over Cable Radio Frequency Interface specification, Section 7, timer T3")
if mibBuilder.loadTexts:
    cwdIfSuRangingRespTimeout.setDescription("Waiting time for a Ranging Response packet.")
_CwdIfSuStatusTable_Object = MibTable
cwdIfSuStatusTable = _CwdIfSuStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cwdIfSuStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuStatusTable.setDescription("This table maintains a number of status objects and counters for Subscriber Units.")
_CwdIfSuStatusEntry_Object = MibTableRow
cwdIfSuStatusEntry = _CwdIfSuStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 2, 1)
)
cwdIfSuStatusEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwdIfSuStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuStatusEntry.setDescription("A set of status objects and counters for a single MAC layer instance in a Subscriber unit. An entry in this table exists for each ifEntry with an ifType of propDocsWirelessMacLayer(nnn).")


class _CwdIfSuStatusValue_Type(Integer32):
    """Custom type cwdIfSuStatusValue based on Integer32"""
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
              13)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("notReady", 2),
          ("notSynchronized", 3),
          ("phySynchronized", 4),
          ("usParametersAcquired", 5),
          ("rangingComplete", 6),
          ("ipComplete", 7),
          ("todEstablished", 8),
          ("securityEstablished", 9),
          ("paramTransferComplete", 10),
          ("registrationComplete", 11),
          ("operational", 12),
          ("accessDenied", 13))
    )


_CwdIfSuStatusValue_Type.__name__ = "Integer32"
_CwdIfSuStatusValue_Object = MibTableColumn
cwdIfSuStatusValue = _CwdIfSuStatusValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 2, 1, 1),
    _CwdIfSuStatusValue_Type()
)
cwdIfSuStatusValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuStatusValue.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuStatusValue.setReference("Data over Cable Radio Frequency Interface Specification, Chapter 7.2.")
if mibBuilder.loadTexts:
    cwdIfSuStatusValue.setDescription("Current Subscriber unit connectivity state, as specified in the RF Interface Specification.")
_CwdIfSuStatusCode_Type = OctetString
_CwdIfSuStatusCode_Object = MibTableColumn
cwdIfSuStatusCode = _CwdIfSuStatusCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 2, 1, 2),
    _CwdIfSuStatusCode_Type()
)
cwdIfSuStatusCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuStatusCode.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuStatusCode.setReference("Data over Cable Radio Frequency Interface Specification, Subscriber unit status codes.")
if mibBuilder.loadTexts:
    cwdIfSuStatusCode.setDescription("Status code for this Subscriber unit as defined in the RF Interface Specification. The status code consists of a single character indicating error groups, followed by a two- or three-digit number indicating the status condition.")


class _CwdIfSuStatusTxPower_Type(Integer32):
    """Custom type cwdIfSuStatusTxPower based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-80, 50),
    )


_CwdIfSuStatusTxPower_Type.__name__ = "Integer32"
_CwdIfSuStatusTxPower_Object = MibTableColumn
cwdIfSuStatusTxPower = _CwdIfSuStatusTxPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 2, 1, 3),
    _CwdIfSuStatusTxPower_Type()
)
cwdIfSuStatusTxPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuStatusTxPower.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuStatusTxPower.setUnits("dBm - decibel milliwatts")
if mibBuilder.loadTexts:
    cwdIfSuStatusTxPower.setDescription("The operational transmit power for the attached upstream channel.")
_CwdIfSuStatusResets_Type = Counter32
_CwdIfSuStatusResets_Object = MibTableColumn
cwdIfSuStatusResets = _CwdIfSuStatusResets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 2, 1, 4),
    _CwdIfSuStatusResets_Type()
)
cwdIfSuStatusResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuStatusResets.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuStatusResets.setDescription("Number of times the SU reset or initialized this interface.")
_CwdIfSuStatusLostSyncs_Type = Counter32
_CwdIfSuStatusLostSyncs_Object = MibTableColumn
cwdIfSuStatusLostSyncs = _CwdIfSuStatusLostSyncs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 2, 1, 5),
    _CwdIfSuStatusLostSyncs_Type()
)
cwdIfSuStatusLostSyncs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuStatusLostSyncs.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuStatusLostSyncs.setDescription("Number of times the SU lost synchronization with the downstream channel.")
_CwdIfSuStatusInvalidMaps_Type = Counter32
_CwdIfSuStatusInvalidMaps_Object = MibTableColumn
cwdIfSuStatusInvalidMaps = _CwdIfSuStatusInvalidMaps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 2, 1, 6),
    _CwdIfSuStatusInvalidMaps_Type()
)
cwdIfSuStatusInvalidMaps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuStatusInvalidMaps.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuStatusInvalidMaps.setDescription("Number of times the SU received invalid MAP messages.")
_CwdIfSuStatusInvalidUcds_Type = Counter32
_CwdIfSuStatusInvalidUcds_Object = MibTableColumn
cwdIfSuStatusInvalidUcds = _CwdIfSuStatusInvalidUcds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 2, 1, 7),
    _CwdIfSuStatusInvalidUcds_Type()
)
cwdIfSuStatusInvalidUcds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuStatusInvalidUcds.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuStatusInvalidUcds.setDescription("Number of times the SU received invalid UCD messages.")
_CwdIfSuStatusInvalidRangingResp_Type = Counter32
_CwdIfSuStatusInvalidRangingResp_Object = MibTableColumn
cwdIfSuStatusInvalidRangingResp = _CwdIfSuStatusInvalidRangingResp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 2, 1, 8),
    _CwdIfSuStatusInvalidRangingResp_Type()
)
cwdIfSuStatusInvalidRangingResp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuStatusInvalidRangingResp.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuStatusInvalidRangingResp.setDescription("Number of times the SU received invalid ranging response messages.")
_CwdIfSuStatusInvalidRegResp_Type = Counter32
_CwdIfSuStatusInvalidRegResp_Object = MibTableColumn
cwdIfSuStatusInvalidRegResp = _CwdIfSuStatusInvalidRegResp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 2, 1, 9),
    _CwdIfSuStatusInvalidRegResp_Type()
)
cwdIfSuStatusInvalidRegResp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuStatusInvalidRegResp.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuStatusInvalidRegResp.setDescription("Number of times the SU received invalid registration response messages.")
_CwdIfSuStatusT1Timeouts_Type = Counter32
_CwdIfSuStatusT1Timeouts_Object = MibTableColumn
cwdIfSuStatusT1Timeouts = _CwdIfSuStatusT1Timeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 2, 1, 10),
    _CwdIfSuStatusT1Timeouts_Type()
)
cwdIfSuStatusT1Timeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuStatusT1Timeouts.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuStatusT1Timeouts.setDescription("Number of times counter T1 expired in the SU.")
_CwdIfSuStatusT2Timeouts_Type = Counter32
_CwdIfSuStatusT2Timeouts_Object = MibTableColumn
cwdIfSuStatusT2Timeouts = _CwdIfSuStatusT2Timeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 2, 1, 11),
    _CwdIfSuStatusT2Timeouts_Type()
)
cwdIfSuStatusT2Timeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuStatusT2Timeouts.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuStatusT2Timeouts.setDescription("Number of times counter T2 expired in the SU.")
_CwdIfSuStatusT3Timeouts_Type = Counter32
_CwdIfSuStatusT3Timeouts_Object = MibTableColumn
cwdIfSuStatusT3Timeouts = _CwdIfSuStatusT3Timeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 2, 1, 12),
    _CwdIfSuStatusT3Timeouts_Type()
)
cwdIfSuStatusT3Timeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuStatusT3Timeouts.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuStatusT3Timeouts.setDescription("Number of times counter T3 expired in the SU.")
_CwdIfSuStatusT4Timeouts_Type = Counter32
_CwdIfSuStatusT4Timeouts_Object = MibTableColumn
cwdIfSuStatusT4Timeouts = _CwdIfSuStatusT4Timeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 2, 1, 13),
    _CwdIfSuStatusT4Timeouts_Type()
)
cwdIfSuStatusT4Timeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuStatusT4Timeouts.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuStatusT4Timeouts.setDescription("Number of times counter T4 expired in the SU.")
_CwdIfSuStatusRangingAborteds_Type = Counter32
_CwdIfSuStatusRangingAborteds_Object = MibTableColumn
cwdIfSuStatusRangingAborteds = _CwdIfSuStatusRangingAborteds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 2, 1, 14),
    _CwdIfSuStatusRangingAborteds_Type()
)
cwdIfSuStatusRangingAborteds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuStatusRangingAborteds.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuStatusRangingAborteds.setDescription("Number of times the ranging process was aborted by the HE.")
_CwdIfSuServiceTable_Object = MibTable
cwdIfSuServiceTable = _CwdIfSuServiceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cwdIfSuServiceTable.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuServiceTable.setDescription("Describes the attributes of each upstream service queue on a SU.")
_CwdIfSuServiceEntry_Object = MibTableRow
cwdIfSuServiceEntry = _CwdIfSuServiceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 3, 1)
)
cwdIfSuServiceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuServiceId"),
)
if mibBuilder.loadTexts:
    cwdIfSuServiceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuServiceEntry.setDescription("Describes the attributes of an upstream bandwidth service queue. An entry in this table exists for each Service ID. The primary index is an ifIndex with an ifType of propDocsWirelessMacLayer(nnn).")


class _CwdIfSuServiceId_Type(Integer32):
    """Custom type cwdIfSuServiceId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16383),
    )


_CwdIfSuServiceId_Type.__name__ = "Integer32"
_CwdIfSuServiceId_Object = MibTableColumn
cwdIfSuServiceId = _CwdIfSuServiceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 3, 1, 1),
    _CwdIfSuServiceId_Type()
)
cwdIfSuServiceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwdIfSuServiceId.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuServiceId.setDescription("Identifies a service queue for upstream bandwidth. The attributes of this service queue are shared between the SU and the HE. The HE allocates upstream bandwidth to this service queue based on requests from the SU and on the class of service associated with this queue.")


class _CwdIfSuServiceQosProfile_Type(Integer32):
    """Custom type cwdIfSuServiceQosProfile based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16383),
    )


_CwdIfSuServiceQosProfile_Type.__name__ = "Integer32"
_CwdIfSuServiceQosProfile_Object = MibTableColumn
cwdIfSuServiceQosProfile = _CwdIfSuServiceQosProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 3, 1, 2),
    _CwdIfSuServiceQosProfile_Type()
)
cwdIfSuServiceQosProfile.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuServiceQosProfile.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuServiceQosProfile.setDescription("The index in cwdIfQosProfileTable describing the quality of service attributes associated with this particular service. If cwdIfQosProfileTable is not supported or doesn't exist, this object returns the value of zero.")
_CwdIfSuServiceTxSlotsImmed_Type = Counter32
_CwdIfSuServiceTxSlotsImmed_Object = MibTableColumn
cwdIfSuServiceTxSlotsImmed = _CwdIfSuServiceTxSlotsImmed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 3, 1, 3),
    _CwdIfSuServiceTxSlotsImmed_Type()
)
cwdIfSuServiceTxSlotsImmed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuServiceTxSlotsImmed.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuServiceTxSlotsImmed.setDescription("The number of upstream mini-slots which have been used to transmit data PDUs in immediate (contention) mode. This includes only those PDUs which are presumed to have arrived at the headend (i.e., those which were explicitly acknowledged.) It does not include retransmission attempts or mini-slots used by requests.")
_CwdIfSuServiceTxSlotsDed_Type = Counter32
_CwdIfSuServiceTxSlotsDed_Object = MibTableColumn
cwdIfSuServiceTxSlotsDed = _CwdIfSuServiceTxSlotsDed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 3, 1, 4),
    _CwdIfSuServiceTxSlotsDed_Type()
)
cwdIfSuServiceTxSlotsDed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuServiceTxSlotsDed.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuServiceTxSlotsDed.setDescription("The number of upstream mini-slots which have been used to transmit data PDUs in dedicated mode (i.e., as a result of a unicast Data Grant).")
_CwdIfSuServiceTxRetries_Type = Counter32
_CwdIfSuServiceTxRetries_Object = MibTableColumn
cwdIfSuServiceTxRetries = _CwdIfSuServiceTxRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 3, 1, 5),
    _CwdIfSuServiceTxRetries_Type()
)
cwdIfSuServiceTxRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuServiceTxRetries.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuServiceTxRetries.setDescription("The data PDUs transmitted directly in contention data slots expects explicit acknowledgement from the Headend. If the acknowledgement is not received the PDUs are transmitted again. This object is the number of attempts to transmit data PDUs which didn't receive acknowledgement.")
_CwdIfSuServiceTxExceeded_Type = Counter32
_CwdIfSuServiceTxExceeded_Object = MibTableColumn
cwdIfSuServiceTxExceeded = _CwdIfSuServiceTxExceeded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 3, 1, 6),
    _CwdIfSuServiceTxExceeded_Type()
)
cwdIfSuServiceTxExceeded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuServiceTxExceeded.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuServiceTxExceeded.setDescription("The data PDUs transmitted directly in contention data slots expects explicit acknowledgement from the Headend. If the acknowledgement is not received the PDUs are transmitted again. After excessive retries the data PDUs are dropped. This object represents the number of data PDU transmission failures due to excessive retries without acknowledgment.")
_CwdIfSuServiceRqRetries_Type = Counter32
_CwdIfSuServiceRqRetries_Object = MibTableColumn
cwdIfSuServiceRqRetries = _CwdIfSuServiceRqRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 3, 1, 7),
    _CwdIfSuServiceRqRetries_Type()
)
cwdIfSuServiceRqRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuServiceRqRetries.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuServiceRqRetries.setDescription("The number of attempts to transmit bandwidth requests which did not result in acknowledgment.")
_CwdIfSuServiceRqExceeded_Type = Counter32
_CwdIfSuServiceRqExceeded_Object = MibTableColumn
cwdIfSuServiceRqExceeded = _CwdIfSuServiceRqExceeded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 2, 3, 1, 8),
    _CwdIfSuServiceRqExceeded_Type()
)
cwdIfSuServiceRqExceeded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfSuServiceRqExceeded.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuServiceRqExceeded.setDescription("The number of requests for bandwidth which failed due to excessive retries without acknowledgment.")
_CwdIfHeObjects_ObjectIdentity = ObjectIdentity
cwdIfHeObjects = _CwdIfHeObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3)
)
_CwdIfHeMacTable_Object = MibTable
cwdIfHeMacTable = _CwdIfHeMacTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cwdIfHeMacTable.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeMacTable.setDescription("Describes the attributes of each HE MAC interface, extending the information available from ifEntry.")
_CwdIfHeMacEntry_Object = MibTableRow
cwdIfHeMacEntry = _CwdIfHeMacEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 1, 1)
)
cwdIfHeMacEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwdIfHeMacEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeMacEntry.setDescription("An entry containing objects describing attributes of each MAC entry, extending the information in ifEntry. An entry in this table exists for each ifEntry with an ifType of propDocsWirelessMacLayer(nnn).")


class _CwdIfHeCapabilities_Type(Bits):
    """Custom type cwdIfHeCapabilities based on Bits"""
    namedValues = NamedValues(
        *(("atmCells", 0),
          ("concatenation", 1))
    )

_CwdIfHeCapabilities_Type.__name__ = "Bits"
_CwdIfHeCapabilities_Object = MibTableColumn
cwdIfHeCapabilities = _CwdIfHeCapabilities_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 1, 1, 1),
    _CwdIfHeCapabilities_Type()
)
cwdIfHeCapabilities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeCapabilities.setDescription("Identifies the capabilities of the HE MAC implementation at this interface. Note that packet transmission is always supported. Therefore, there is no specific bit required to explicitly indicate this capability.")


class _CwdIfHeSyncInterval_Type(Integer32):
    """Custom type cwdIfHeSyncInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 200),
    )


_CwdIfHeSyncInterval_Type.__name__ = "Integer32"
_CwdIfHeSyncInterval_Object = MibTableColumn
cwdIfHeSyncInterval = _CwdIfHeSyncInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 1, 1, 2),
    _CwdIfHeSyncInterval_Type()
)
cwdIfHeSyncInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfHeSyncInterval.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeSyncInterval.setUnits("Milliseconds")
if mibBuilder.loadTexts:
    cwdIfHeSyncInterval.setReference("Data Over Cable Radio Frequency Interface Specification, Sync Interval.")
if mibBuilder.loadTexts:
    cwdIfHeSyncInterval.setDescription("The interval between HE transmission of successive SYNC messages at this interface.")


class _CwdIfHeUcdInterval_Type(Integer32):
    """Custom type cwdIfHeUcdInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2000),
    )


_CwdIfHeUcdInterval_Type.__name__ = "Integer32"
_CwdIfHeUcdInterval_Object = MibTableColumn
cwdIfHeUcdInterval = _CwdIfHeUcdInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 1, 1, 3),
    _CwdIfHeUcdInterval_Type()
)
cwdIfHeUcdInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfHeUcdInterval.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeUcdInterval.setUnits("Milliseconds")
if mibBuilder.loadTexts:
    cwdIfHeUcdInterval.setReference("Data Over Cable Radio Frequency Interface Specification, UCD Interval.")
if mibBuilder.loadTexts:
    cwdIfHeUcdInterval.setDescription("The interval between HE transmission of successive Upstream Channel Descriptor messages for each upstream channel at this interface.")


class _CwdIfHeMaxServiceIds_Type(Integer32):
    """Custom type cwdIfHeMaxServiceIds based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16383),
    )


_CwdIfHeMaxServiceIds_Type.__name__ = "Integer32"
_CwdIfHeMaxServiceIds_Object = MibTableColumn
cwdIfHeMaxServiceIds = _CwdIfHeMaxServiceIds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 1, 1, 4),
    _CwdIfHeMaxServiceIds_Type()
)
cwdIfHeMaxServiceIds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeMaxServiceIds.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeMaxServiceIds.setReference("Data Over Cable Radio Frequency Interface Specification, Appendix A. Well-Known Addresses. A.2 MAC Service IDs.")
if mibBuilder.loadTexts:
    cwdIfHeMaxServiceIds.setDescription("The maximum number of service IDs that may be simultaneously active.")
_CwdIfHeInsertionInterval_Type = TimeInterval
_CwdIfHeInsertionInterval_Object = MibTableColumn
cwdIfHeInsertionInterval = _CwdIfHeInsertionInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 1, 1, 5),
    _CwdIfHeInsertionInterval_Type()
)
cwdIfHeInsertionInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfHeInsertionInterval.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeInsertionInterval.setReference("Data Over Cable Radio Frequency Interface Specification, Ranging Interval.")
if mibBuilder.loadTexts:
    cwdIfHeInsertionInterval.setDescription("The amount of time between each broadcast station maintenance grant. Broadcast station maintenance grants are used to allow new subscriber units to join the network. Zero indicates that a vendor-specific algorithm is used instead of a fixed time. Maximum amount of time permitted by the DOCSIS specification is 2 seconds.")


class _CwdIfHeInvitedRangingAttempts_Type(Integer32):
    """Custom type cwdIfHeInvitedRangingAttempts based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_CwdIfHeInvitedRangingAttempts_Type.__name__ = "Integer32"
_CwdIfHeInvitedRangingAttempts_Object = MibTableColumn
cwdIfHeInvitedRangingAttempts = _CwdIfHeInvitedRangingAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 1, 1, 6),
    _CwdIfHeInvitedRangingAttempts_Type()
)
cwdIfHeInvitedRangingAttempts.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfHeInvitedRangingAttempts.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeInvitedRangingAttempts.setDescription("The maximum number of attempts to make on invitations for ranging requests. A value of zero means the system should attempt to range forever.")
_CwdIfHeStatusTable_Object = MibTable
cwdIfHeStatusTable = _CwdIfHeStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cwdIfHeStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeStatusTable.setDescription("For the MAC layer, this group maintains a number of status objects and counters.")
_CwdIfHeStatusEntry_Object = MibTableRow
cwdIfHeStatusEntry = _CwdIfHeStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 2, 1)
)
cwdIfHeStatusEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwdIfHeStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeStatusEntry.setDescription("Status entry for a single MAC layer. An entry in this table exists for each ifEntry with an ifType of propDocsWirelessMacLayer(nnn).")
_CwdIfHeStatusInvalidRangeReqs_Type = Counter32
_CwdIfHeStatusInvalidRangeReqs_Object = MibTableColumn
cwdIfHeStatusInvalidRangeReqs = _CwdIfHeStatusInvalidRangeReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 2, 1, 1),
    _CwdIfHeStatusInvalidRangeReqs_Type()
)
cwdIfHeStatusInvalidRangeReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeStatusInvalidRangeReqs.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeStatusInvalidRangeReqs.setDescription("This object counts invalid RNG-REQ messages received on this interface.")
_CwdIfHeStatusRangingAborteds_Type = Counter32
_CwdIfHeStatusRangingAborteds_Object = MibTableColumn
cwdIfHeStatusRangingAborteds = _CwdIfHeStatusRangingAborteds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 2, 1, 2),
    _CwdIfHeStatusRangingAborteds_Type()
)
cwdIfHeStatusRangingAborteds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeStatusRangingAborteds.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeStatusRangingAborteds.setDescription("This object counts ranging attempts that were explicitly aborted by the HE.")
_CwdIfHeStatusInvalidRegReqs_Type = Counter32
_CwdIfHeStatusInvalidRegReqs_Object = MibTableColumn
cwdIfHeStatusInvalidRegReqs = _CwdIfHeStatusInvalidRegReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 2, 1, 3),
    _CwdIfHeStatusInvalidRegReqs_Type()
)
cwdIfHeStatusInvalidRegReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeStatusInvalidRegReqs.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeStatusInvalidRegReqs.setDescription("This object counts invalid REG-REQ messages received on this interface.")
_CwdIfHeStatusFailedRegReqs_Type = Counter32
_CwdIfHeStatusFailedRegReqs_Object = MibTableColumn
cwdIfHeStatusFailedRegReqs = _CwdIfHeStatusFailedRegReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 2, 1, 4),
    _CwdIfHeStatusFailedRegReqs_Type()
)
cwdIfHeStatusFailedRegReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeStatusFailedRegReqs.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeStatusFailedRegReqs.setDescription("This object counts failed registration attempts, i.e., authentication failures and class of service failures, on this interface.")
_CwdIfHeStatusInvalidDataReqs_Type = Counter32
_CwdIfHeStatusInvalidDataReqs_Object = MibTableColumn
cwdIfHeStatusInvalidDataReqs = _CwdIfHeStatusInvalidDataReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 2, 1, 5),
    _CwdIfHeStatusInvalidDataReqs_Type()
)
cwdIfHeStatusInvalidDataReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeStatusInvalidDataReqs.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeStatusInvalidDataReqs.setDescription("This object counts invalid data request messages received on this interface.")
_CwdIfHeStatusT5Timeouts_Type = Counter32
_CwdIfHeStatusT5Timeouts_Object = MibTableColumn
cwdIfHeStatusT5Timeouts = _CwdIfHeStatusT5Timeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 2, 1, 6),
    _CwdIfHeStatusT5Timeouts_Type()
)
cwdIfHeStatusT5Timeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeStatusT5Timeouts.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeStatusT5Timeouts.setReference("Data Over Cable Radio Frequency Interface Specification, Sync Interval. Appendix B")
if mibBuilder.loadTexts:
    cwdIfHeStatusT5Timeouts.setDescription("This object counts the number of times counter T5 expired on this interface. The T5 timer is the 'Wait for Upstream Channel Change Response Timer' on the Head end.")
_CwdIfHeSuStatusTable_Object = MibTable
cwdIfHeSuStatusTable = _CwdIfHeSuStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cwdIfHeSuStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusTable.setDescription("A set of objects in the HE, maintained for each Subscriber unit connected to this HE.")
_CwdIfHeSuStatusEntry_Object = MibTableRow
cwdIfHeSuStatusEntry = _CwdIfHeSuStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 3, 1)
)
cwdIfHeSuStatusEntry.setIndexNames(
    (0, "CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeSuStatusIndex"),
)
if mibBuilder.loadTexts:
    cwdIfHeSuStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusEntry.setDescription("Status information for a single Subscriber unit. An entry in this table exists for each Subscriber unit that is connected to the HE implementing this table.")


class _CwdIfHeSuStatusIndex_Type(Integer32):
    """Custom type cwdIfHeSuStatusIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwdIfHeSuStatusIndex_Type.__name__ = "Integer32"
_CwdIfHeSuStatusIndex_Object = MibTableColumn
cwdIfHeSuStatusIndex = _CwdIfHeSuStatusIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 3, 1, 1),
    _CwdIfHeSuStatusIndex_Type()
)
cwdIfHeSuStatusIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusIndex.setDescription("Index value to uniquely identify an entry in this table. For an individual Subscriber Unit, this index value should not change during HE uptime.")
_CwdIfHeSuStatusMacAddress_Type = MacAddress
_CwdIfHeSuStatusMacAddress_Object = MibTableColumn
cwdIfHeSuStatusMacAddress = _CwdIfHeSuStatusMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 3, 1, 2),
    _CwdIfHeSuStatusMacAddress_Type()
)
cwdIfHeSuStatusMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusMacAddress.setDescription("MAC address of this Subscriber Unit. If the Subscriber Unit has multiple MAC addresses, this is the MAC address associated with the Wireless interface. Each SU has only one wireless MAC interface.")
_CwdIfHeSuStatusIpAddress_Type = IpAddress
_CwdIfHeSuStatusIpAddress_Object = MibTableColumn
cwdIfHeSuStatusIpAddress = _CwdIfHeSuStatusIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 3, 1, 3),
    _CwdIfHeSuStatusIpAddress_Type()
)
cwdIfHeSuStatusIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusIpAddress.setDescription("IP address of this Subscriber Unit. If the Subscriber Unit has no IP address assigned, or the IP address is unknown, this object returns a value of 0.0.0.0. If the Subscriber Unit has multiple IP addresses, this object returns the IP address associated with the Wireless interface. Each SU has only one wireless MAC interface.")
_CwdIfHeSuStatusDownChanIfIndex_Type = InterfaceIndexOrZero
_CwdIfHeSuStatusDownChanIfIndex_Object = MibTableColumn
cwdIfHeSuStatusDownChanIfIndex = _CwdIfHeSuStatusDownChanIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 3, 1, 4),
    _CwdIfHeSuStatusDownChanIfIndex_Type()
)
cwdIfHeSuStatusDownChanIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusDownChanIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusDownChanIfIndex.setDescription("IfIndex of the downstream channel this Subscriber Unit is connected to. If the downstream channel is unknown, this object returns a value of zero.")
_CwdIfHeSuStatusUpChanIfIndex_Type = InterfaceIndexOrZero
_CwdIfHeSuStatusUpChanIfIndex_Object = MibTableColumn
cwdIfHeSuStatusUpChanIfIndex = _CwdIfHeSuStatusUpChanIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 3, 1, 5),
    _CwdIfHeSuStatusUpChanIfIndex_Type()
)
cwdIfHeSuStatusUpChanIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusUpChanIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusUpChanIfIndex.setDescription("IfIndex of the upstream channel this Subscriber Unit is connected to. If the upstream channel is unknown, this object returns a value of zero.")


class _CwdIfHeSuStatusRxPower_Type(Integer32):
    """Custom type cwdIfHeSuStatusRxPower based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-80, 33),
    )


_CwdIfHeSuStatusRxPower_Type.__name__ = "Integer32"
_CwdIfHeSuStatusRxPower_Object = MibTableColumn
cwdIfHeSuStatusRxPower = _CwdIfHeSuStatusRxPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 3, 1, 6),
    _CwdIfHeSuStatusRxPower_Type()
)
cwdIfHeSuStatusRxPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusRxPower.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusRxPower.setUnits("dBm Decibel milliwatts")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusRxPower.setDescription("The receive power as perceived for upstream data from this subscriber unit. If the receive power is unknown, this object returns a value of zero.")
_CwdIfHeSuStatusTimingOffset_Type = Unsigned32
_CwdIfHeSuStatusTimingOffset_Object = MibTableColumn
cwdIfHeSuStatusTimingOffset = _CwdIfHeSuStatusTimingOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 3, 1, 7),
    _CwdIfHeSuStatusTimingOffset_Type()
)
cwdIfHeSuStatusTimingOffset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusTimingOffset.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusTimingOffset.setDescription("A measure of the current round trip time for this SU. Used for timing of SU upstream transmissions to ensure synchronized arrivals at the HE. Units are in terms of (cwdIfUpstreamMiniSlotTimeBaseTick/64). Returns zero if the value is unknown.")


class _CwdIfHeSuStatusValue_Type(Integer32):
    """Custom type cwdIfHeSuStatusValue based on Integer32"""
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
        *(("other", 1),
          ("ranging", 2),
          ("rangingAborted", 3),
          ("rangingComplete", 4),
          ("ipComplete", 5),
          ("registrationComplete", 6),
          ("accessDenied", 7))
    )


_CwdIfHeSuStatusValue_Type.__name__ = "Integer32"
_CwdIfHeSuStatusValue_Object = MibTableColumn
cwdIfHeSuStatusValue = _CwdIfHeSuStatusValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 3, 1, 8),
    _CwdIfHeSuStatusValue_Type()
)
cwdIfHeSuStatusValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusValue.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusValue.setReference("Data over Cable Radio Frequency Interface Specification, Chapter 7.2.")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusValue.setDescription("Current subscriber unit connectivity state, as specified in the RF Interface Specification. Returned status information is the SU status as assumed by the HE, and indicates the following events: other(1) Any state other than below. ranging(2) The HE has received an Initial Ranging Request message from the SU, and the ranging process is not yet complete. rangingAborted(3) The HE has sent a Ranging Abort message to the SU. rangingComplete(4) The HE has sent a Ranging Complete message to the SU. ipComplete(5) The HE has received a DHCP reply message and forwarded it to the SU. registrationComplete(6) The HE has sent a Registration Response message to the SU. accessDenied(7) The HE has sent a Registration Aborted message to the SU. The HE only needs to report states it is able to detect.")
_CwdIfHeSuStatusIfIndex_Type = InterfaceIndex
_CwdIfHeSuStatusIfIndex_Object = MibTableColumn
cwdIfHeSuStatusIfIndex = _CwdIfHeSuStatusIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 3, 1, 9),
    _CwdIfHeSuStatusIfIndex_Type()
)
cwdIfHeSuStatusIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusIfIndex.setDescription("The HE MAC interface index (ifType of propDocsWirelessMacLayer(nnn)) that SU connects to.")


class _CwdIfHeSuStatusServiceId_Type(Integer32):
    """Custom type cwdIfHeSuStatusServiceId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16383),
    )


_CwdIfHeSuStatusServiceId_Type.__name__ = "Integer32"
_CwdIfHeSuStatusServiceId_Object = MibTableColumn
cwdIfHeSuStatusServiceId = _CwdIfHeSuStatusServiceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 3, 1, 10),
    _CwdIfHeSuStatusServiceId_Type()
)
cwdIfHeSuStatusServiceId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusServiceId.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeSuStatusServiceId.setDescription("The SU's primary Service ID.")
_CwdIfHeServiceTable_Object = MibTable
cwdIfHeServiceTable = _CwdIfHeServiceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 4)
)
if mibBuilder.loadTexts:
    cwdIfHeServiceTable.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeServiceTable.setDescription("Describes the attributes of upstream service queues in a Head-end System.")
_CwdIfHeServiceEntry_Object = MibTableRow
cwdIfHeServiceEntry = _CwdIfHeServiceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 4, 1)
)
cwdIfHeServiceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeServiceId"),
)
if mibBuilder.loadTexts:
    cwdIfHeServiceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeServiceEntry.setDescription("Describes the attributes of a single upstream bandwidth service queue. Entries in this table exist for each ifEntry with an ifType of propDocsWirelessMacLayer(nnn), and for each service queue (Service ID) within this MAC layer. Entries in this table are created with the creation of individual Service IDs by the MAC layer and removed when a Service ID is removed.")


class _CwdIfHeServiceId_Type(Integer32):
    """Custom type cwdIfHeServiceId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16383),
    )


_CwdIfHeServiceId_Type.__name__ = "Integer32"
_CwdIfHeServiceId_Object = MibTableColumn
cwdIfHeServiceId = _CwdIfHeServiceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 4, 1, 1),
    _CwdIfHeServiceId_Type()
)
cwdIfHeServiceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwdIfHeServiceId.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeServiceId.setDescription("Identifies a service queue for upstream bandwidth. The attributes of this service queue are shared between the Subscriber unit and the Head-end System. The HE allocates upstream bandwidth to this service queue based on requests from the SU and on the class of service associated with this queue.")


class _CwdIfHeServiceSuStatusIndex_Type(Integer32):
    """Custom type cwdIfHeServiceSuStatusIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CwdIfHeServiceSuStatusIndex_Type.__name__ = "Integer32"
_CwdIfHeServiceSuStatusIndex_Object = MibTableColumn
cwdIfHeServiceSuStatusIndex = _CwdIfHeServiceSuStatusIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 4, 1, 2),
    _CwdIfHeServiceSuStatusIndex_Type()
)
cwdIfHeServiceSuStatusIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeServiceSuStatusIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeServiceSuStatusIndex.setDescription("Pointer to an entry in cwdIfHeSuStatusTable identifying the Subscriber unit using this Service Queue.")


class _CwdIfHeServiceAdminStatus_Type(Integer32):
    """Custom type cwdIfHeServiceAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2),
          ("destroyed", 3))
    )


_CwdIfHeServiceAdminStatus_Type.__name__ = "Integer32"
_CwdIfHeServiceAdminStatus_Object = MibTableColumn
cwdIfHeServiceAdminStatus = _CwdIfHeServiceAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 4, 1, 3),
    _CwdIfHeServiceAdminStatus_Type()
)
cwdIfHeServiceAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfHeServiceAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeServiceAdminStatus.setDescription("Allows a service class for a particular modem to be suppressed, (re-)enabled, or deleted altogether.")


class _CwdIfHeServiceQosProfile_Type(Integer32):
    """Custom type cwdIfHeServiceQosProfile based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16383),
    )


_CwdIfHeServiceQosProfile_Type.__name__ = "Integer32"
_CwdIfHeServiceQosProfile_Object = MibTableColumn
cwdIfHeServiceQosProfile = _CwdIfHeServiceQosProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 4, 1, 4),
    _CwdIfHeServiceQosProfile_Type()
)
cwdIfHeServiceQosProfile.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeServiceQosProfile.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeServiceQosProfile.setDescription("The index in cwdIfQosProfileTable describing the quality of service attributes associated with this particular service. If cwdIfQosProfileTable is not supported, this object returns the value of zero.")
_CwdIfHeServiceCreateTime_Type = TimeStamp
_CwdIfHeServiceCreateTime_Object = MibTableColumn
cwdIfHeServiceCreateTime = _CwdIfHeServiceCreateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 4, 1, 5),
    _CwdIfHeServiceCreateTime_Type()
)
cwdIfHeServiceCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeServiceCreateTime.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeServiceCreateTime.setDescription("The value of sysUpTime when this entry was created.")
_CwdIfHeServiceInOctets_Type = Counter32
_CwdIfHeServiceInOctets_Object = MibTableColumn
cwdIfHeServiceInOctets = _CwdIfHeServiceInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 4, 1, 6),
    _CwdIfHeServiceInOctets_Type()
)
cwdIfHeServiceInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeServiceInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeServiceInOctets.setDescription("The cumulative number of Packet Data octets received on this Service ID. The count does not include the size of the Wireless MAC header")
_CwdIfHeServiceInPackets_Type = Counter32
_CwdIfHeServiceInPackets_Object = MibTableColumn
cwdIfHeServiceInPackets = _CwdIfHeServiceInPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 4, 1, 7),
    _CwdIfHeServiceInPackets_Type()
)
cwdIfHeServiceInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwdIfHeServiceInPackets.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeServiceInPackets.setDescription("The cumulative number of Packet Data packets received on this Service ID.")


class _CwdIfHeQosProfilePermissions_Type(Bits):
    """Custom type cwdIfHeQosProfilePermissions based on Bits"""
    namedValues = NamedValues(
        *(("createByManagement", 0),
          ("updateByManagement", 1),
          ("createBySubscriberUnits", 2))
    )

_CwdIfHeQosProfilePermissions_Type.__name__ = "Bits"
_CwdIfHeQosProfilePermissions_Object = MibScalar
cwdIfHeQosProfilePermissions = _CwdIfHeQosProfilePermissions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 1, 3, 6),
    _CwdIfHeQosProfilePermissions_Type()
)
cwdIfHeQosProfilePermissions.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwdIfHeQosProfilePermissions.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeQosProfilePermissions.setDescription("This object specifies permitted methods of creating entries in cwdIfQosProfileTable. CreateByManagement(0) is set if entries can be created using SNMP. UpdateByManagement(1) is set if updating entries using SNMP is permitted. CreateBySubscriberUnits(2) is set if entries can be created based on information in REG-REQ MAC messages received from Subscriber units. Information in this object is only applicable if cwdIfQosProfileTable is implemented as read-create. Otherwise, this object is implemented as read-only and returns CreateBySubscriberUnits(2). Either CreateByManagement(0) or CreateBySubscriberUnits(2) must be set when writing to this object. If this object has a value of createByManagement(2) the qos entries can be created and modified by the management. If this object has a value of UpdateByManagement(1) the qos entries can be updated my management irrespective of who created it. But the management cannot create new entry in the cwdIfQosProfileTable.")
_CwdIfNotification_ObjectIdentity = ObjectIdentity
cwdIfNotification = _CwdIfNotification_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 2)
)
_CwdIfConformance_ObjectIdentity = ObjectIdentity
cwdIfConformance = _CwdIfConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 3)
)
_CwdIfCompliances_ObjectIdentity = ObjectIdentity
cwdIfCompliances = _CwdIfCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 3, 1)
)
_CwdIfGroups_ObjectIdentity = ObjectIdentity
cwdIfGroups = _CwdIfGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 3, 2)
)

# Managed Objects groups

cwdIfBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 3, 2, 1)
)
cwdIfBasicGroup.setObjects(
      *(("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfChannelUpFrequency"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfChannelUpWidth"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfChannelDownFrequency"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfChannelDownWidth"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfChannelMiniSlotTimeBaseTick"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfChannelSubChannelPlanVer"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfDownChannelSubChannelNumber"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfDownChannelId"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfDownChannelFrequency"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfDownChannelWidth"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfDownChannelPower"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfDownChannelModProfileIndex"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfUpChannelSubChannelNumber"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfUpChannelId"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfUpChannelFrequency"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfUpChannelWidth"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfUpChannelTargetPower"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfUpChannelModProfileIndex"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfUpChannelSlotSize"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfUpChannelTxTimingOffset"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfUpChannelRangBackoffStart"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfUpChannelRangBackoffEnd"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfUpChannelTxBackoffStart"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfUpChannelTxBackoffEnd"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSigQIncludesContention"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSigQUnerroreds"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSigQCorrecteds"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSigQUncorrectables"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSigQSignalNoise"))
)
if mibBuilder.loadTexts:
    cwdIfBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfBasicGroup.setDescription("Group of objects implemented in both Subscriber Units and Head-end Systems.")

cwdIfSuGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 3, 2, 2)
)
cwdIfSuGroup.setObjects(
      *(("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuHeAddress"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuCapabilities"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuRangingRespTimeout"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuStatusValue"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuStatusCode"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuStatusTxPower"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuStatusResets"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuStatusLostSyncs"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuStatusInvalidMaps"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuStatusInvalidUcds"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuStatusInvalidRangingResp"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuStatusInvalidRegResp"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuStatusT1Timeouts"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuStatusT2Timeouts"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuStatusT3Timeouts"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuStatusT4Timeouts"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuStatusRangingAborteds"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuServiceQosProfile"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuServiceTxSlotsImmed"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuServiceTxSlotsDed"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuServiceTxRetries"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuServiceTxExceeded"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuServiceRqRetries"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuServiceRqExceeded"))
)
if mibBuilder.loadTexts:
    cwdIfSuGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfSuGroup.setDescription("Group of objects implemented in Subscriber Units.")

cwdIfQosGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 3, 2, 3)
)
cwdIfQosGroup.setObjects(
      *(("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfQosProfPriority"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfQosProfMaxUpBandwidth"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfQosProfGuarUpBandwidth"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfQosProfMaxDownBandwidth"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfQosProfMaxTxBurst"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfQosProfBaselinePrivacy"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfQosProfStatus"))
)
if mibBuilder.loadTexts:
    cwdIfQosGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfQosGroup.setDescription("Quality of Service related group of objects. This group is implemented in both Subscriber Units and Head-end Systems.")

cwdIfQosHeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 3, 2, 4)
)
cwdIfQosHeGroup.setObjects(
    ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeQosProfilePermissions")
)
if mibBuilder.loadTexts:
    cwdIfQosHeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfQosHeGroup.setDescription("Quality of Service related group of objects. This group is implemented in Head-end Systems only.")

cwdIfModGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 3, 2, 5)
)
cwdIfModGroup.setObjects(
      *(("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfModRowStatus"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfModBandwidth"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfModThroughput"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfModBurstLength"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfModMultipathRobustness"))
)
if mibBuilder.loadTexts:
    cwdIfModGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfModGroup.setDescription("Objects that describe modulation characteristics of a channel. This group is implemented in both Subscriber Units and Head-end Systems.")

cwdIfHeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 3, 2, 7)
)
cwdIfHeGroup.setObjects(
      *(("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeCapabilities"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeSyncInterval"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeUcdInterval"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeMaxServiceIds"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeInsertionInterval"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeInvitedRangingAttempts"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeStatusInvalidRangeReqs"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeStatusRangingAborteds"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeStatusInvalidRegReqs"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeStatusFailedRegReqs"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeStatusInvalidDataReqs"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeStatusT5Timeouts"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeSuStatusMacAddress"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeSuStatusIpAddress"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeSuStatusDownChanIfIndex"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeSuStatusUpChanIfIndex"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeSuStatusRxPower"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeSuStatusTimingOffset"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeSuStatusValue"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeSuStatusIfIndex"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeSuStatusServiceId"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeServiceSuStatusIndex"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeServiceAdminStatus"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeServiceQosProfile"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeServiceCreateTime"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeServiceInOctets"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeServiceInPackets"))
)
if mibBuilder.loadTexts:
    cwdIfHeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwdIfHeGroup.setDescription("Group of objects implemented in Head-end Systems.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cwdIfBasicCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 167, 3, 1, 2)
)
cwdIfBasicCompliance.setObjects(
      *(("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfBasicGroup"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfSuGroup"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfHeGroup"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfQosGroup"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfQosHeGroup"),
        ("CISCO-WIRELESS-DOCS-IF-MIB", "cwdIfModGroup"))
)
if mibBuilder.loadTexts:
    cwdIfBasicCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwdIfBasicCompliance.setDescription("The compliance statement for wireless devices that implement MCNS compliant Radio Frequency Interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WIRELESS-DOCS-IF-MIB",
    **{"ciscoWirelessDocsIfMib": ciscoWirelessDocsIfMib,
       "cwdIfMibObjects": cwdIfMibObjects,
       "cwdIfBaseObjects": cwdIfBaseObjects,
       "cwdIfChannelTable": cwdIfChannelTable,
       "cwdIfChannelEntry": cwdIfChannelEntry,
       "cwdIfChannelUpFrequency": cwdIfChannelUpFrequency,
       "cwdIfChannelUpWidth": cwdIfChannelUpWidth,
       "cwdIfChannelDownFrequency": cwdIfChannelDownFrequency,
       "cwdIfChannelDownWidth": cwdIfChannelDownWidth,
       "cwdIfChannelMiniSlotTimeBaseTick": cwdIfChannelMiniSlotTimeBaseTick,
       "cwdIfChannelSubChannelPlanVer": cwdIfChannelSubChannelPlanVer,
       "cwdIfDownstreamChannelTable": cwdIfDownstreamChannelTable,
       "cwdIfDownstreamChannelEntry": cwdIfDownstreamChannelEntry,
       "cwdIfDownChannelSubChannelNumber": cwdIfDownChannelSubChannelNumber,
       "cwdIfDownChannelId": cwdIfDownChannelId,
       "cwdIfDownChannelFrequency": cwdIfDownChannelFrequency,
       "cwdIfDownChannelWidth": cwdIfDownChannelWidth,
       "cwdIfDownChannelPower": cwdIfDownChannelPower,
       "cwdIfDownChannelModProfileIndex": cwdIfDownChannelModProfileIndex,
       "cwdIfUpstreamChannelTable": cwdIfUpstreamChannelTable,
       "cwdIfUpstreamChannelEntry": cwdIfUpstreamChannelEntry,
       "cwdIfUpChannelSubChannelNumber": cwdIfUpChannelSubChannelNumber,
       "cwdIfUpChannelId": cwdIfUpChannelId,
       "cwdIfUpChannelFrequency": cwdIfUpChannelFrequency,
       "cwdIfUpChannelWidth": cwdIfUpChannelWidth,
       "cwdIfUpChannelTargetPower": cwdIfUpChannelTargetPower,
       "cwdIfUpChannelModProfileIndex": cwdIfUpChannelModProfileIndex,
       "cwdIfUpChannelSlotSize": cwdIfUpChannelSlotSize,
       "cwdIfUpChannelTxTimingOffset": cwdIfUpChannelTxTimingOffset,
       "cwdIfUpChannelRangBackoffStart": cwdIfUpChannelRangBackoffStart,
       "cwdIfUpChannelRangBackoffEnd": cwdIfUpChannelRangBackoffEnd,
       "cwdIfUpChannelTxBackoffStart": cwdIfUpChannelTxBackoffStart,
       "cwdIfUpChannelTxBackoffEnd": cwdIfUpChannelTxBackoffEnd,
       "cwdIfQosProfileTable": cwdIfQosProfileTable,
       "cwdIfQosProfileEntry": cwdIfQosProfileEntry,
       "cwdIfQosProfIndex": cwdIfQosProfIndex,
       "cwdIfQosProfPriority": cwdIfQosProfPriority,
       "cwdIfQosProfMaxUpBandwidth": cwdIfQosProfMaxUpBandwidth,
       "cwdIfQosProfGuarUpBandwidth": cwdIfQosProfGuarUpBandwidth,
       "cwdIfQosProfMaxDownBandwidth": cwdIfQosProfMaxDownBandwidth,
       "cwdIfQosProfMaxTxBurst": cwdIfQosProfMaxTxBurst,
       "cwdIfQosProfBaselinePrivacy": cwdIfQosProfBaselinePrivacy,
       "cwdIfQosProfStatus": cwdIfQosProfStatus,
       "cwdIfSignalQualityTable": cwdIfSignalQualityTable,
       "cwdIfSignalQualityEntry": cwdIfSignalQualityEntry,
       "cwdIfSigQIncludesContention": cwdIfSigQIncludesContention,
       "cwdIfSigQUnerroreds": cwdIfSigQUnerroreds,
       "cwdIfSigQCorrecteds": cwdIfSigQCorrecteds,
       "cwdIfSigQUncorrectables": cwdIfSigQUncorrectables,
       "cwdIfSigQSignalNoise": cwdIfSigQSignalNoise,
       "cwdIfModulationTable": cwdIfModulationTable,
       "cwdIfModulationEntry": cwdIfModulationEntry,
       "cwdIfModIndex": cwdIfModIndex,
       "cwdIfModRowStatus": cwdIfModRowStatus,
       "cwdIfModBandwidth": cwdIfModBandwidth,
       "cwdIfModThroughput": cwdIfModThroughput,
       "cwdIfModBurstLength": cwdIfModBurstLength,
       "cwdIfModMultipathRobustness": cwdIfModMultipathRobustness,
       "cwdIfSuObjects": cwdIfSuObjects,
       "cwdIfSuMacTable": cwdIfSuMacTable,
       "cwdIfSuMacEntry": cwdIfSuMacEntry,
       "cwdIfSuHeAddress": cwdIfSuHeAddress,
       "cwdIfSuCapabilities": cwdIfSuCapabilities,
       "cwdIfSuRangingRespTimeout": cwdIfSuRangingRespTimeout,
       "cwdIfSuStatusTable": cwdIfSuStatusTable,
       "cwdIfSuStatusEntry": cwdIfSuStatusEntry,
       "cwdIfSuStatusValue": cwdIfSuStatusValue,
       "cwdIfSuStatusCode": cwdIfSuStatusCode,
       "cwdIfSuStatusTxPower": cwdIfSuStatusTxPower,
       "cwdIfSuStatusResets": cwdIfSuStatusResets,
       "cwdIfSuStatusLostSyncs": cwdIfSuStatusLostSyncs,
       "cwdIfSuStatusInvalidMaps": cwdIfSuStatusInvalidMaps,
       "cwdIfSuStatusInvalidUcds": cwdIfSuStatusInvalidUcds,
       "cwdIfSuStatusInvalidRangingResp": cwdIfSuStatusInvalidRangingResp,
       "cwdIfSuStatusInvalidRegResp": cwdIfSuStatusInvalidRegResp,
       "cwdIfSuStatusT1Timeouts": cwdIfSuStatusT1Timeouts,
       "cwdIfSuStatusT2Timeouts": cwdIfSuStatusT2Timeouts,
       "cwdIfSuStatusT3Timeouts": cwdIfSuStatusT3Timeouts,
       "cwdIfSuStatusT4Timeouts": cwdIfSuStatusT4Timeouts,
       "cwdIfSuStatusRangingAborteds": cwdIfSuStatusRangingAborteds,
       "cwdIfSuServiceTable": cwdIfSuServiceTable,
       "cwdIfSuServiceEntry": cwdIfSuServiceEntry,
       "cwdIfSuServiceId": cwdIfSuServiceId,
       "cwdIfSuServiceQosProfile": cwdIfSuServiceQosProfile,
       "cwdIfSuServiceTxSlotsImmed": cwdIfSuServiceTxSlotsImmed,
       "cwdIfSuServiceTxSlotsDed": cwdIfSuServiceTxSlotsDed,
       "cwdIfSuServiceTxRetries": cwdIfSuServiceTxRetries,
       "cwdIfSuServiceTxExceeded": cwdIfSuServiceTxExceeded,
       "cwdIfSuServiceRqRetries": cwdIfSuServiceRqRetries,
       "cwdIfSuServiceRqExceeded": cwdIfSuServiceRqExceeded,
       "cwdIfHeObjects": cwdIfHeObjects,
       "cwdIfHeMacTable": cwdIfHeMacTable,
       "cwdIfHeMacEntry": cwdIfHeMacEntry,
       "cwdIfHeCapabilities": cwdIfHeCapabilities,
       "cwdIfHeSyncInterval": cwdIfHeSyncInterval,
       "cwdIfHeUcdInterval": cwdIfHeUcdInterval,
       "cwdIfHeMaxServiceIds": cwdIfHeMaxServiceIds,
       "cwdIfHeInsertionInterval": cwdIfHeInsertionInterval,
       "cwdIfHeInvitedRangingAttempts": cwdIfHeInvitedRangingAttempts,
       "cwdIfHeStatusTable": cwdIfHeStatusTable,
       "cwdIfHeStatusEntry": cwdIfHeStatusEntry,
       "cwdIfHeStatusInvalidRangeReqs": cwdIfHeStatusInvalidRangeReqs,
       "cwdIfHeStatusRangingAborteds": cwdIfHeStatusRangingAborteds,
       "cwdIfHeStatusInvalidRegReqs": cwdIfHeStatusInvalidRegReqs,
       "cwdIfHeStatusFailedRegReqs": cwdIfHeStatusFailedRegReqs,
       "cwdIfHeStatusInvalidDataReqs": cwdIfHeStatusInvalidDataReqs,
       "cwdIfHeStatusT5Timeouts": cwdIfHeStatusT5Timeouts,
       "cwdIfHeSuStatusTable": cwdIfHeSuStatusTable,
       "cwdIfHeSuStatusEntry": cwdIfHeSuStatusEntry,
       "cwdIfHeSuStatusIndex": cwdIfHeSuStatusIndex,
       "cwdIfHeSuStatusMacAddress": cwdIfHeSuStatusMacAddress,
       "cwdIfHeSuStatusIpAddress": cwdIfHeSuStatusIpAddress,
       "cwdIfHeSuStatusDownChanIfIndex": cwdIfHeSuStatusDownChanIfIndex,
       "cwdIfHeSuStatusUpChanIfIndex": cwdIfHeSuStatusUpChanIfIndex,
       "cwdIfHeSuStatusRxPower": cwdIfHeSuStatusRxPower,
       "cwdIfHeSuStatusTimingOffset": cwdIfHeSuStatusTimingOffset,
       "cwdIfHeSuStatusValue": cwdIfHeSuStatusValue,
       "cwdIfHeSuStatusIfIndex": cwdIfHeSuStatusIfIndex,
       "cwdIfHeSuStatusServiceId": cwdIfHeSuStatusServiceId,
       "cwdIfHeServiceTable": cwdIfHeServiceTable,
       "cwdIfHeServiceEntry": cwdIfHeServiceEntry,
       "cwdIfHeServiceId": cwdIfHeServiceId,
       "cwdIfHeServiceSuStatusIndex": cwdIfHeServiceSuStatusIndex,
       "cwdIfHeServiceAdminStatus": cwdIfHeServiceAdminStatus,
       "cwdIfHeServiceQosProfile": cwdIfHeServiceQosProfile,
       "cwdIfHeServiceCreateTime": cwdIfHeServiceCreateTime,
       "cwdIfHeServiceInOctets": cwdIfHeServiceInOctets,
       "cwdIfHeServiceInPackets": cwdIfHeServiceInPackets,
       "cwdIfHeQosProfilePermissions": cwdIfHeQosProfilePermissions,
       "cwdIfNotification": cwdIfNotification,
       "cwdIfConformance": cwdIfConformance,
       "cwdIfCompliances": cwdIfCompliances,
       "cwdIfBasicCompliance": cwdIfBasicCompliance,
       "cwdIfGroups": cwdIfGroups,
       "cwdIfBasicGroup": cwdIfBasicGroup,
       "cwdIfSuGroup": cwdIfSuGroup,
       "cwdIfQosGroup": cwdIfQosGroup,
       "cwdIfQosHeGroup": cwdIfQosHeGroup,
       "cwdIfModGroup": cwdIfModGroup,
       "cwdIfHeGroup": cwdIfHeGroup}
)
