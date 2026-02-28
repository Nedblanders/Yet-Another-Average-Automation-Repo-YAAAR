# SNMP MIB module (EtherLike-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\EtherLike-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:16:55 2026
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

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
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
 iso,
 mib_2,
 transmission) = mibBuilder.importSymbols(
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
    "mib-2",
    "transmission")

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

etherMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 35)
)
if mibBuilder.loadTexts:
    etherMIB.setRevisions(
        ("2003-09-19 00:00",
         "1999-08-24 04:00",
         "1998-06-03 21:50",
         "1994-02-03 04:00")
    )
if mibBuilder.loadTexts:
    etherMIB.setLastUpdated("200309190000Z")
if mibBuilder.loadTexts:
    etherMIB.setOrganization("IETF Ethernet Interfaces and Hub MIB Working Group")
if mibBuilder.loadTexts:
    etherMIB.setContactInfo("WG E-mail: hubmib@ietf.org To subscribe: hubmib-request@ietf.org Chair: Dan Romascanu Postal: Avaya Inc. Atidum Technology Park, Bldg. 3 Tel Aviv 61131 Israel Tel: +972 3 645 8414 E-mail: dromasca@avaya.com Editor: John Flick Postal: Hewlett-Packard Company 8000 Foothills Blvd. M/S 5557 Roseville, CA 95747-5557 USA Tel: +1 916 785 4018 Fax: +1 916 785 1199 E-mail: johnf@rose.hp.com")
if mibBuilder.loadTexts:
    etherMIB.setDescription("The MIB module to describe generic objects for ethernet-like network interfaces. The following reference is used throughout this MIB module: [IEEE 802.3 Std] refers to: IEEE Std 802.3, 2002 Edition: 'IEEE Standard for Information technology - Telecommunications and information exchange between systems - Local and metropolitan area networks - Specific requirements - Part 3: Carrier sense multiple access with collision detection (CSMA/CD) access method and physical layer specifications', as amended by IEEE Std 802.3ae-2002: 'Amendment: Media Access Control (MAC) Parameters, Physical Layer, and Management Parameters for 10 Gb/s Operation', August, 2002. Of particular interest is Clause 30, '10 Mb/s, 100 Mb/s, 1000 Mb/s, and 10 Gb/s Management'. Copyright (C) The Internet Society (2003). This version of this MIB module is part of RFC 3635; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_Dot3_ObjectIdentity = ObjectIdentity
dot3 = _Dot3_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 7)
)
_Dot3StatsTable_Object = MibTable
dot3StatsTable = _Dot3StatsTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2)
)
if mibBuilder.loadTexts:
    dot3StatsTable.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsTable.setDescription("Statistics for a collection of ethernet-like interfaces attached to a particular system. There will be one row in this table for each ethernet-like interface in the system.")
_Dot3StatsEntry_Object = MibTableRow
dot3StatsEntry = _Dot3StatsEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1)
)
dot3StatsEntry.setIndexNames(
    (0, "EtherLike-MIB", "dot3StatsIndex"),
)
if mibBuilder.loadTexts:
    dot3StatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsEntry.setDescription("Statistics for a particular interface to an ethernet-like medium.")
_Dot3StatsIndex_Type = InterfaceIndex
_Dot3StatsIndex_Object = MibTableColumn
dot3StatsIndex = _Dot3StatsIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1, 1),
    _Dot3StatsIndex_Type()
)
dot3StatsIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3StatsIndex.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsIndex.setReference("RFC 2863, ifIndex")
if mibBuilder.loadTexts:
    dot3StatsIndex.setDescription("An index value that uniquely identifies an interface to an ethernet-like medium. The interface identified by a particular value of this index is the same interface as identified by the same value of ifIndex.")
_Dot3StatsAlignmentErrors_Type = Counter32
_Dot3StatsAlignmentErrors_Object = MibTableColumn
dot3StatsAlignmentErrors = _Dot3StatsAlignmentErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1, 2),
    _Dot3StatsAlignmentErrors_Type()
)
dot3StatsAlignmentErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3StatsAlignmentErrors.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsAlignmentErrors.setReference("[IEEE 802.3 Std.], 30.3.1.1.7, aAlignmentErrors")
if mibBuilder.loadTexts:
    dot3StatsAlignmentErrors.setDescription("A count of frames received on a particular interface that are not an integral number of octets in length and do not pass the FCS check. The count represented by an instance of this object is incremented when the alignmentError status is returned by the MAC service to the LLC (or other MAC user). Received frames for which multiple error conditions pertain are, according to the conventions of IEEE 802.3 Layer Management, counted exclusively according to the error status presented to the LLC. This counter does not increment for group encoding schemes greater than 4 bits per group. For interfaces operating at 10 Gb/s, this counter can roll over in less than 5 minutes if it is incrementing at its maximum rate. Since that amount of time could be less than a management station's poll cycle time, in order to avoid a loss of information, a management station is advised to poll the dot3HCStatsAlignmentErrors object for 10 Gb/s or faster interfaces. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3StatsFCSErrors_Type = Counter32
_Dot3StatsFCSErrors_Object = MibTableColumn
dot3StatsFCSErrors = _Dot3StatsFCSErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1, 3),
    _Dot3StatsFCSErrors_Type()
)
dot3StatsFCSErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3StatsFCSErrors.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsFCSErrors.setReference("[IEEE 802.3 Std.], 30.3.1.1.6, aFrameCheckSequenceErrors.")
if mibBuilder.loadTexts:
    dot3StatsFCSErrors.setDescription("A count of frames received on a particular interface that are an integral number of octets in length but do not pass the FCS check. This count does not include frames received with frame-too-long or frame-too-short error. The count represented by an instance of this object is incremented when the frameCheckError status is returned by the MAC service to the LLC (or other MAC user). Received frames for which multiple error conditions pertain are, according to the conventions of IEEE 802.3 Layer Management, counted exclusively according to the error status presented to the LLC. Note: Coding errors detected by the physical layer for speeds above 10 Mb/s will cause the frame to fail the FCS check. For interfaces operating at 10 Gb/s, this counter can roll over in less than 5 minutes if it is incrementing at its maximum rate. Since that amount of time could be less than a management station's poll cycle time, in order to avoid a loss of information, a management station is advised to poll the dot3HCStatsFCSErrors object for 10 Gb/s or faster interfaces. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3StatsSingleCollisionFrames_Type = Counter32
_Dot3StatsSingleCollisionFrames_Object = MibTableColumn
dot3StatsSingleCollisionFrames = _Dot3StatsSingleCollisionFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1, 4),
    _Dot3StatsSingleCollisionFrames_Type()
)
dot3StatsSingleCollisionFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3StatsSingleCollisionFrames.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsSingleCollisionFrames.setReference("[IEEE 802.3 Std.], 30.3.1.1.3, aSingleCollisionFrames.")
if mibBuilder.loadTexts:
    dot3StatsSingleCollisionFrames.setDescription("A count of frames that are involved in a single collision, and are subsequently transmitted successfully. A frame that is counted by an instance of this object is also counted by the corresponding instance of either the ifOutUcastPkts, ifOutMulticastPkts, or ifOutBroadcastPkts, and is not counted by the corresponding instance of the dot3StatsMultipleCollisionFrames object. This counter does not increment when the interface is operating in full-duplex mode. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3StatsMultipleCollisionFrames_Type = Counter32
_Dot3StatsMultipleCollisionFrames_Object = MibTableColumn
dot3StatsMultipleCollisionFrames = _Dot3StatsMultipleCollisionFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1, 5),
    _Dot3StatsMultipleCollisionFrames_Type()
)
dot3StatsMultipleCollisionFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3StatsMultipleCollisionFrames.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsMultipleCollisionFrames.setReference("[IEEE 802.3 Std.], 30.3.1.1.4, aMultipleCollisionFrames.")
if mibBuilder.loadTexts:
    dot3StatsMultipleCollisionFrames.setDescription("A count of frames that are involved in more than one collision and are subsequently transmitted successfully. A frame that is counted by an instance of this object is also counted by the corresponding instance of either the ifOutUcastPkts, ifOutMulticastPkts, or ifOutBroadcastPkts, and is not counted by the corresponding instance of the dot3StatsSingleCollisionFrames object. This counter does not increment when the interface is operating in full-duplex mode. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3StatsSQETestErrors_Type = Counter32
_Dot3StatsSQETestErrors_Object = MibTableColumn
dot3StatsSQETestErrors = _Dot3StatsSQETestErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1, 6),
    _Dot3StatsSQETestErrors_Type()
)
dot3StatsSQETestErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3StatsSQETestErrors.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsSQETestErrors.setReference("[IEEE 802.3 Std.], 7.2.4.6, also 30.3.2.1.4, aSQETestErrors.")
if mibBuilder.loadTexts:
    dot3StatsSQETestErrors.setDescription("A count of times that the SQE TEST ERROR is received on a particular interface. The SQE TEST ERROR is set in accordance with the rules for verification of the SQE detection mechanism in the PLS Carrier Sense Function as described in IEEE Std. 802.3, 2000 Edition, section 7.2.4.6. This counter does not increment on interfaces operating at speeds greater than 10 Mb/s, or on interfaces operating in full-duplex mode. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3StatsDeferredTransmissions_Type = Counter32
_Dot3StatsDeferredTransmissions_Object = MibTableColumn
dot3StatsDeferredTransmissions = _Dot3StatsDeferredTransmissions_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1, 7),
    _Dot3StatsDeferredTransmissions_Type()
)
dot3StatsDeferredTransmissions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3StatsDeferredTransmissions.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsDeferredTransmissions.setReference("[IEEE 802.3 Std.], 30.3.1.1.9, aFramesWithDeferredXmissions.")
if mibBuilder.loadTexts:
    dot3StatsDeferredTransmissions.setDescription("A count of frames for which the first transmission attempt on a particular interface is delayed because the medium is busy. The count represented by an instance of this object does not include frames involved in collisions. This counter does not increment when the interface is operating in full-duplex mode. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3StatsLateCollisions_Type = Counter32
_Dot3StatsLateCollisions_Object = MibTableColumn
dot3StatsLateCollisions = _Dot3StatsLateCollisions_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1, 8),
    _Dot3StatsLateCollisions_Type()
)
dot3StatsLateCollisions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3StatsLateCollisions.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsLateCollisions.setReference("[IEEE 802.3 Std.], 30.3.1.1.10, aLateCollisions.")
if mibBuilder.loadTexts:
    dot3StatsLateCollisions.setDescription("The number of times that a collision is detected on a particular interface later than one slotTime into the transmission of a packet. A (late) collision included in a count represented by an instance of this object is also considered as a (generic) collision for purposes of other collision-related statistics. This counter does not increment when the interface is operating in full-duplex mode. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3StatsExcessiveCollisions_Type = Counter32
_Dot3StatsExcessiveCollisions_Object = MibTableColumn
dot3StatsExcessiveCollisions = _Dot3StatsExcessiveCollisions_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1, 9),
    _Dot3StatsExcessiveCollisions_Type()
)
dot3StatsExcessiveCollisions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3StatsExcessiveCollisions.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsExcessiveCollisions.setReference("[IEEE 802.3 Std.], 30.3.1.1.11, aFramesAbortedDueToXSColls.")
if mibBuilder.loadTexts:
    dot3StatsExcessiveCollisions.setDescription("A count of frames for which transmission on a particular interface fails due to excessive collisions. This counter does not increment when the interface is operating in full-duplex mode. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3StatsInternalMacTransmitErrors_Type = Counter32
_Dot3StatsInternalMacTransmitErrors_Object = MibTableColumn
dot3StatsInternalMacTransmitErrors = _Dot3StatsInternalMacTransmitErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1, 10),
    _Dot3StatsInternalMacTransmitErrors_Type()
)
dot3StatsInternalMacTransmitErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3StatsInternalMacTransmitErrors.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsInternalMacTransmitErrors.setReference("[IEEE 802.3 Std.], 30.3.1.1.12, aFramesLostDueToIntMACXmitError.")
if mibBuilder.loadTexts:
    dot3StatsInternalMacTransmitErrors.setDescription("A count of frames for which transmission on a particular interface fails due to an internal MAC sublayer transmit error. A frame is only counted by an instance of this object if it is not counted by the corresponding instance of either the dot3StatsLateCollisions object, the dot3StatsExcessiveCollisions object, or the dot3StatsCarrierSenseErrors object. The precise meaning of the count represented by an instance of this object is implementation- specific. In particular, an instance of this object may represent a count of transmission errors on a particular interface that are not otherwise counted. For interfaces operating at 10 Gb/s, this counter can roll over in less than 5 minutes if it is incrementing at its maximum rate. Since that amount of time could be less than a management station's poll cycle time, in order to avoid a loss of information, a management station is advised to poll the dot3HCStatsInternalMacTransmitErrors object for 10 Gb/s or faster interfaces. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3StatsCarrierSenseErrors_Type = Counter32
_Dot3StatsCarrierSenseErrors_Object = MibTableColumn
dot3StatsCarrierSenseErrors = _Dot3StatsCarrierSenseErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1, 11),
    _Dot3StatsCarrierSenseErrors_Type()
)
dot3StatsCarrierSenseErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3StatsCarrierSenseErrors.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsCarrierSenseErrors.setReference("[IEEE 802.3 Std.], 30.3.1.1.13, aCarrierSenseErrors.")
if mibBuilder.loadTexts:
    dot3StatsCarrierSenseErrors.setDescription("The number of times that the carrier sense condition was lost or never asserted when attempting to transmit a frame on a particular interface. The count represented by an instance of this object is incremented at most once per transmission attempt, even if the carrier sense condition fluctuates during a transmission attempt. This counter does not increment when the interface is operating in full-duplex mode. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3StatsFrameTooLongs_Type = Counter32
_Dot3StatsFrameTooLongs_Object = MibTableColumn
dot3StatsFrameTooLongs = _Dot3StatsFrameTooLongs_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1, 13),
    _Dot3StatsFrameTooLongs_Type()
)
dot3StatsFrameTooLongs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3StatsFrameTooLongs.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsFrameTooLongs.setReference("[IEEE 802.3 Std.], 30.3.1.1.25, aFrameTooLongErrors.")
if mibBuilder.loadTexts:
    dot3StatsFrameTooLongs.setDescription("A count of frames received on a particular interface that exceed the maximum permitted frame size. The count represented by an instance of this object is incremented when the frameTooLong status is returned by the MAC service to the LLC (or other MAC user). Received frames for which multiple error conditions pertain are, according to the conventions of IEEE 802.3 Layer Management, counted exclusively according to the error status presented to the LLC. For interfaces operating at 10 Gb/s, this counter can roll over in less than 80 minutes if it is incrementing at its maximum rate. Since that amount of time could be less than a management station's poll cycle time, in order to avoid a loss of information, a management station is advised to poll the dot3HCStatsFrameTooLongs object for 10 Gb/s or faster interfaces. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3StatsInternalMacReceiveErrors_Type = Counter32
_Dot3StatsInternalMacReceiveErrors_Object = MibTableColumn
dot3StatsInternalMacReceiveErrors = _Dot3StatsInternalMacReceiveErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1, 16),
    _Dot3StatsInternalMacReceiveErrors_Type()
)
dot3StatsInternalMacReceiveErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3StatsInternalMacReceiveErrors.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsInternalMacReceiveErrors.setReference("[IEEE 802.3 Std.], 30.3.1.1.15, aFramesLostDueToIntMACRcvError.")
if mibBuilder.loadTexts:
    dot3StatsInternalMacReceiveErrors.setDescription("A count of frames for which reception on a particular interface fails due to an internal MAC sublayer receive error. A frame is only counted by an instance of this object if it is not counted by the corresponding instance of either the dot3StatsFrameTooLongs object, the dot3StatsAlignmentErrors object, or the dot3StatsFCSErrors object. The precise meaning of the count represented by an instance of this object is implementation- specific. In particular, an instance of this object may represent a count of receive errors on a particular interface that are not otherwise counted. For interfaces operating at 10 Gb/s, this counter can roll over in less than 5 minutes if it is incrementing at its maximum rate. Since that amount of time could be less than a management station's poll cycle time, in order to avoid a loss of information, a management station is advised to poll the dot3HCStatsInternalMacReceiveErrors object for 10 Gb/s or faster interfaces. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3StatsEtherChipSet_Type = ObjectIdentifier
_Dot3StatsEtherChipSet_Object = MibTableColumn
dot3StatsEtherChipSet = _Dot3StatsEtherChipSet_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1, 17),
    _Dot3StatsEtherChipSet_Type()
)
dot3StatsEtherChipSet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3StatsEtherChipSet.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot3StatsEtherChipSet.setDescription("******** THIS OBJECT IS DEPRECATED ******** This object contains an OBJECT IDENTIFIER which identifies the chipset used to realize the interface. Ethernet-like interfaces are typically built out of several different chips. The MIB implementor is presented with a decision of which chip to identify via this object. The implementor should identify the chip which is usually called the Medium Access Control chip. If no such chip is easily identifiable, the implementor should identify the chip which actually gathers the transmit and receive statistics and error indications. This would allow a manager station to correlate the statistics and the chip generating them, giving it the ability to take into account any known anomalies in the chip. This object has been deprecated. Implementation feedback indicates that it is of limited use for debugging network problems in the field, and the administrative overhead involved in maintaining a registry of chipset OIDs is not justified.")
_Dot3StatsSymbolErrors_Type = Counter32
_Dot3StatsSymbolErrors_Object = MibTableColumn
dot3StatsSymbolErrors = _Dot3StatsSymbolErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1, 18),
    _Dot3StatsSymbolErrors_Type()
)
dot3StatsSymbolErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3StatsSymbolErrors.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsSymbolErrors.setReference("[IEEE 802.3 Std.], 30.3.2.1.5, aSymbolErrorDuringCarrier.")
if mibBuilder.loadTexts:
    dot3StatsSymbolErrors.setDescription("For an interface operating at 100 Mb/s, the number of times there was an invalid data symbol when a valid carrier was present. For an interface operating in half-duplex mode at 1000 Mb/s, the number of times the receiving media is non-idle (a carrier event) for a period of time equal to or greater than slotTime, and during which there was at least one occurrence of an event that causes the PHY to indicate 'Data reception error' or 'carrier extend error' on the GMII. For an interface operating in full-duplex mode at 1000 Mb/s, the number of times the receiving media is non-idle (a carrier event) for a period of time equal to or greater than minFrameSize, and during which there was at least one occurrence of an event that causes the PHY to indicate 'Data reception error' on the GMII. For an interface operating at 10 Gb/s, the number of times the receiving media is non-idle (a carrier event) for a period of time equal to or greater than minFrameSize, and during which there was at least one occurrence of an event that causes the PHY to indicate 'Receive Error' on the XGMII. The count represented by an instance of this object is incremented at most once per carrier event, even if multiple symbol errors occur during the carrier event. This count does not increment if a collision is present. This counter does not increment when the interface is operating at 10 Mb/s. For interfaces operating at 10 Gb/s, this counter can roll over in less than 5 minutes if it is incrementing at its maximum rate. Since that amount of time could be less than a management station's poll cycle time, in order to avoid a loss of information, a management station is advised to poll the dot3HCStatsSymbolErrors object for 10 Gb/s or faster interfaces. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")


class _Dot3StatsDuplexStatus_Type(Integer32):
    """Custom type dot3StatsDuplexStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("halfDuplex", 2),
          ("fullDuplex", 3))
    )


_Dot3StatsDuplexStatus_Type.__name__ = "Integer32"
_Dot3StatsDuplexStatus_Object = MibTableColumn
dot3StatsDuplexStatus = _Dot3StatsDuplexStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1, 19),
    _Dot3StatsDuplexStatus_Type()
)
dot3StatsDuplexStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3StatsDuplexStatus.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsDuplexStatus.setReference("[IEEE 802.3 Std.], 30.3.1.1.32, aDuplexStatus.")
if mibBuilder.loadTexts:
    dot3StatsDuplexStatus.setDescription("The current mode of operation of the MAC entity. 'unknown' indicates that the current duplex mode could not be determined. Management control of the duplex mode is accomplished through the MAU MIB. When an interface does not support autonegotiation, or when autonegotiation is not enabled, the duplex mode is controlled using ifMauDefaultType. When autonegotiation is supported and enabled, duplex mode is controlled using ifMauAutoNegAdvertisedBits. In either case, the currently operating duplex mode is reflected both in this object and in ifMauType. Note that this object provides redundant information with ifMauType. Normally, redundant objects are discouraged. However, in this instance, it allows a management application to determine the duplex status of an interface without having to know every possible value of ifMauType. This was felt to be sufficiently valuable to justify the redundancy.")
_Dot3StatsRateControlAbility_Type = TruthValue
_Dot3StatsRateControlAbility_Object = MibTableColumn
dot3StatsRateControlAbility = _Dot3StatsRateControlAbility_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1, 20),
    _Dot3StatsRateControlAbility_Type()
)
dot3StatsRateControlAbility.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3StatsRateControlAbility.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsRateControlAbility.setReference("[IEEE 802.3 Std.], 30.3.1.1.33, aRateControlAbility.")
if mibBuilder.loadTexts:
    dot3StatsRateControlAbility.setDescription("'true' for interfaces operating at speeds above 1000 Mb/s that support Rate Control through lowering the average data rate of the MAC sublayer, with frame granularity, and 'false' otherwise.")


class _Dot3StatsRateControlStatus_Type(Integer32):
    """Custom type dot3StatsRateControlStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("rateControlOff", 1),
          ("rateControlOn", 2),
          ("unknown", 3))
    )


_Dot3StatsRateControlStatus_Type.__name__ = "Integer32"
_Dot3StatsRateControlStatus_Object = MibTableColumn
dot3StatsRateControlStatus = _Dot3StatsRateControlStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 2, 1, 21),
    _Dot3StatsRateControlStatus_Type()
)
dot3StatsRateControlStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3StatsRateControlStatus.setStatus("current")
if mibBuilder.loadTexts:
    dot3StatsRateControlStatus.setReference("[IEEE 802.3 Std.], 30.3.1.1.34, aRateControlStatus.")
if mibBuilder.loadTexts:
    dot3StatsRateControlStatus.setDescription("The current Rate Control mode of operation of the MAC sublayer of this interface.")
_Dot3CollTable_Object = MibTable
dot3CollTable = _Dot3CollTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 5)
)
if mibBuilder.loadTexts:
    dot3CollTable.setStatus("current")
if mibBuilder.loadTexts:
    dot3CollTable.setReference("[IEEE 802.3 Std.], 30.3.1.1.30, aCollisionFrames.")
if mibBuilder.loadTexts:
    dot3CollTable.setDescription("A collection of collision histograms for a particular set of interfaces.")
_Dot3CollEntry_Object = MibTableRow
dot3CollEntry = _Dot3CollEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 5, 1)
)
dot3CollEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "EtherLike-MIB", "dot3CollCount"),
)
if mibBuilder.loadTexts:
    dot3CollEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot3CollEntry.setDescription("A cell in the histogram of per-frame collisions for a particular interface. An instance of this object represents the frequency of individual MAC frames for which the transmission (successful or otherwise) on a particular interface is accompanied by a particular number of media collisions.")


class _Dot3CollCount_Type(Integer32):
    """Custom type dot3CollCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16),
    )


_Dot3CollCount_Type.__name__ = "Integer32"
_Dot3CollCount_Object = MibTableColumn
dot3CollCount = _Dot3CollCount_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 5, 1, 2),
    _Dot3CollCount_Type()
)
dot3CollCount.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dot3CollCount.setStatus("current")
if mibBuilder.loadTexts:
    dot3CollCount.setDescription("The number of per-frame media collisions for which a particular collision histogram cell represents the frequency on a particular interface.")
_Dot3CollFrequencies_Type = Counter32
_Dot3CollFrequencies_Object = MibTableColumn
dot3CollFrequencies = _Dot3CollFrequencies_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 5, 1, 3),
    _Dot3CollFrequencies_Type()
)
dot3CollFrequencies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3CollFrequencies.setStatus("current")
if mibBuilder.loadTexts:
    dot3CollFrequencies.setDescription("A count of individual MAC frames for which the transmission (successful or otherwise) on a particular interface occurs after the frame has experienced exactly the number of collisions in the associated dot3CollCount object. For example, a frame which is transmitted on interface 77 after experiencing exactly 4 collisions would be indicated by incrementing only dot3CollFrequencies.77.4. No other instance of dot3CollFrequencies would be incremented in this example. This counter does not increment when the interface is operating in full-duplex mode. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3Tests_ObjectIdentity = ObjectIdentity
dot3Tests = _Dot3Tests_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 7, 6)
)
_Dot3TestTdr_ObjectIdentity = ObjectIdentity
dot3TestTdr = _Dot3TestTdr_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 7, 6, 1)
)
if mibBuilder.loadTexts:
    dot3TestTdr.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot3TestTdr.setDescription("******** THIS IDENTITY IS DEPRECATED ******* The Time-Domain Reflectometry (TDR) test is specific to ethernet-like interfaces of type 10Base5 and 10Base2. The TDR value may be useful in determining the approximate distance to a cable fault. It is advisable to repeat this test to check for a consistent resulting TDR value, to verify that there is a fault. A TDR test returns as its result the time interval, measured in 10 MHz ticks or 100 nsec units, between the start of TDR test transmission and the subsequent detection of a collision or deassertion of carrier. On successful completion of a TDR test, the result is stored as the value of an appropriate instance of an appropriate vendor specific MIB object, and the OBJECT IDENTIFIER of that instance is stored in the appropriate instance of the appropriate test result code object (thereby indicating where the result has been stored). This object identity has been deprecated, since the ifTestTable in the IF-MIB was deprecated, and there is no longer a standard mechanism for initiating an interface test. This left no standard way of using this object identity.")
_Dot3TestLoopBack_ObjectIdentity = ObjectIdentity
dot3TestLoopBack = _Dot3TestLoopBack_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 7, 6, 2)
)
if mibBuilder.loadTexts:
    dot3TestLoopBack.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot3TestLoopBack.setDescription("******** THIS IDENTITY IS DEPRECATED ******* This test configures the MAC chip and executes an internal loopback test of memory, data paths, and the MAC chip logic. This loopback test can only be executed if the interface is offline. Once the test has completed, the MAC chip should be reinitialized for network operation, but it should remain offline. If an error occurs during a test, the appropriate test result object will be set to indicate a failure. The two OBJECT IDENTIFIER values dot3ErrorInitError and dot3ErrorLoopbackError may be used to provided more information as values for an appropriate test result code object. This object identity has been deprecated, since the ifTestTable in the IF-MIB was deprecated, and there is no longer a standard mechanism for initiating an interface test. This left no standard way of using this object identity.")
_Dot3Errors_ObjectIdentity = ObjectIdentity
dot3Errors = _Dot3Errors_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 7, 7)
)
_Dot3ErrorInitError_ObjectIdentity = ObjectIdentity
dot3ErrorInitError = _Dot3ErrorInitError_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 7, 7, 1)
)
if mibBuilder.loadTexts:
    dot3ErrorInitError.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot3ErrorInitError.setDescription("******** THIS IDENTITY IS DEPRECATED ******* Couldn't initialize MAC chip for test. This object identity has been deprecated, since the ifTestTable in the IF-MIB was deprecated, and there is no longer a standard mechanism for initiating an interface test. This left no standard way of using this object identity.")
_Dot3ErrorLoopbackError_ObjectIdentity = ObjectIdentity
dot3ErrorLoopbackError = _Dot3ErrorLoopbackError_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 7, 7, 2)
)
if mibBuilder.loadTexts:
    dot3ErrorLoopbackError.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot3ErrorLoopbackError.setDescription("******** THIS IDENTITY IS DEPRECATED ******* Expected data not received (or not received correctly) in loopback test. This object identity has been deprecated, since the ifTestTable in the IF-MIB was deprecated, and there is no longer a standard mechanism for initiating an interface test. This left no standard way of using this object identity.")
_Dot3ControlTable_Object = MibTable
dot3ControlTable = _Dot3ControlTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 9)
)
if mibBuilder.loadTexts:
    dot3ControlTable.setStatus("current")
if mibBuilder.loadTexts:
    dot3ControlTable.setDescription("A table of descriptive and status information about the MAC Control sublayer on the ethernet-like interfaces attached to a particular system. There will be one row in this table for each ethernet-like interface in the system which implements the MAC Control sublayer. If some, but not all, of the ethernet-like interfaces in the system implement the MAC Control sublayer, there will be fewer rows in this table than in the dot3StatsTable.")
_Dot3ControlEntry_Object = MibTableRow
dot3ControlEntry = _Dot3ControlEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 9, 1)
)
dot3ControlEntry.setIndexNames(
    (0, "EtherLike-MIB", "dot3StatsIndex"),
)
if mibBuilder.loadTexts:
    dot3ControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot3ControlEntry.setDescription("An entry in the table, containing information about the MAC Control sublayer on a single ethernet-like interface.")


class _Dot3ControlFunctionsSupported_Type(Bits):
    """Custom type dot3ControlFunctionsSupported based on Bits"""
    namedValues = NamedValues(
        ("pause", 0)
    )

_Dot3ControlFunctionsSupported_Type.__name__ = "Bits"
_Dot3ControlFunctionsSupported_Object = MibTableColumn
dot3ControlFunctionsSupported = _Dot3ControlFunctionsSupported_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 9, 1, 1),
    _Dot3ControlFunctionsSupported_Type()
)
dot3ControlFunctionsSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3ControlFunctionsSupported.setStatus("current")
if mibBuilder.loadTexts:
    dot3ControlFunctionsSupported.setReference("[IEEE 802.3 Std.], 30.3.3.2, aMACControlFunctionsSupported.")
if mibBuilder.loadTexts:
    dot3ControlFunctionsSupported.setDescription("A list of the possible MAC Control functions implemented for this interface.")
_Dot3ControlInUnknownOpcodes_Type = Counter32
_Dot3ControlInUnknownOpcodes_Object = MibTableColumn
dot3ControlInUnknownOpcodes = _Dot3ControlInUnknownOpcodes_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 9, 1, 2),
    _Dot3ControlInUnknownOpcodes_Type()
)
dot3ControlInUnknownOpcodes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3ControlInUnknownOpcodes.setStatus("current")
if mibBuilder.loadTexts:
    dot3ControlInUnknownOpcodes.setReference("[IEEE 802.3 Std.], 30.3.3.5, aUnsupportedOpcodesReceived")
if mibBuilder.loadTexts:
    dot3ControlInUnknownOpcodes.setDescription("A count of MAC Control frames received on this interface that contain an opcode that is not supported by this device. For interfaces operating at 10 Gb/s, this counter can roll over in less than 5 minutes if it is incrementing at its maximum rate. Since that amount of time could be less than a management station's poll cycle time, in order to avoid a loss of information, a management station is advised to poll the dot3HCControlInUnknownOpcodes object for 10 Gb/s or faster interfaces. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3HCControlInUnknownOpcodes_Type = Counter64
_Dot3HCControlInUnknownOpcodes_Object = MibTableColumn
dot3HCControlInUnknownOpcodes = _Dot3HCControlInUnknownOpcodes_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 9, 1, 3),
    _Dot3HCControlInUnknownOpcodes_Type()
)
dot3HCControlInUnknownOpcodes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3HCControlInUnknownOpcodes.setStatus("current")
if mibBuilder.loadTexts:
    dot3HCControlInUnknownOpcodes.setReference("[IEEE 802.3 Std.], 30.3.3.5, aUnsupportedOpcodesReceived")
if mibBuilder.loadTexts:
    dot3HCControlInUnknownOpcodes.setDescription("A count of MAC Control frames received on this interface that contain an opcode that is not supported by this device. This counter is a 64 bit version of dot3ControlInUnknownOpcodes. It should be used on interfaces operating at 10 Gb/s or faster. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3PauseTable_Object = MibTable
dot3PauseTable = _Dot3PauseTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 10)
)
if mibBuilder.loadTexts:
    dot3PauseTable.setStatus("current")
if mibBuilder.loadTexts:
    dot3PauseTable.setDescription("A table of descriptive and status information about the MAC Control PAUSE function on the ethernet-like interfaces attached to a particular system. There will be one row in this table for each ethernet-like interface in the system which supports the MAC Control PAUSE function (i.e., the 'pause' bit in the corresponding instance of dot3ControlFunctionsSupported is set). If some, but not all, of the ethernet-like interfaces in the system implement the MAC Control PAUSE function (for example, if some interfaces only support half-duplex), there will be fewer rows in this table than in the dot3StatsTable.")
_Dot3PauseEntry_Object = MibTableRow
dot3PauseEntry = _Dot3PauseEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 10, 1)
)
dot3PauseEntry.setIndexNames(
    (0, "EtherLike-MIB", "dot3StatsIndex"),
)
if mibBuilder.loadTexts:
    dot3PauseEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot3PauseEntry.setDescription("An entry in the table, containing information about the MAC Control PAUSE function on a single ethernet-like interface.")


class _Dot3PauseAdminMode_Type(Integer32):
    """Custom type dot3PauseAdminMode based on Integer32"""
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
        *(("disabled", 1),
          ("enabledXmit", 2),
          ("enabledRcv", 3),
          ("enabledXmitAndRcv", 4))
    )


_Dot3PauseAdminMode_Type.__name__ = "Integer32"
_Dot3PauseAdminMode_Object = MibTableColumn
dot3PauseAdminMode = _Dot3PauseAdminMode_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 10, 1, 1),
    _Dot3PauseAdminMode_Type()
)
dot3PauseAdminMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot3PauseAdminMode.setStatus("current")
if mibBuilder.loadTexts:
    dot3PauseAdminMode.setDescription("This object is used to configure the default administrative PAUSE mode for this interface. This object represents the administratively-configured PAUSE mode for this interface. If auto-negotiation is not enabled or is not implemented for the active MAU attached to this interface, the value of this object determines the operational PAUSE mode of the interface whenever it is operating in full-duplex mode. In this case, a set to this object will force the interface into the specified mode. If auto-negotiation is implemented and enabled for the MAU attached to this interface, the PAUSE mode for this interface is determined by auto-negotiation, and the value of this object denotes the mode to which the interface will automatically revert if/when auto-negotiation is later disabled. Note that when auto-negotiation is running, administrative control of the PAUSE mode may be accomplished using the ifMauAutoNegCapAdvertisedBits object in the MAU-MIB. Note that the value of this object is ignored when the interface is not operating in full-duplex mode. An attempt to set this object to 'enabledXmit(2)' or 'enabledRcv(3)' will fail on interfaces that do not support operation at greater than 100 Mb/s.")


class _Dot3PauseOperMode_Type(Integer32):
    """Custom type dot3PauseOperMode based on Integer32"""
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
        *(("disabled", 1),
          ("enabledXmit", 2),
          ("enabledRcv", 3),
          ("enabledXmitAndRcv", 4))
    )


_Dot3PauseOperMode_Type.__name__ = "Integer32"
_Dot3PauseOperMode_Object = MibTableColumn
dot3PauseOperMode = _Dot3PauseOperMode_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 10, 1, 2),
    _Dot3PauseOperMode_Type()
)
dot3PauseOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3PauseOperMode.setStatus("current")
if mibBuilder.loadTexts:
    dot3PauseOperMode.setDescription("This object reflects the PAUSE mode currently in use on this interface, as determined by either (1) the result of the auto-negotiation function or (2) if auto-negotiation is not enabled or is not implemented for the active MAU attached to this interface, by the value of dot3PauseAdminMode. Interfaces operating at 100 Mb/s or less will never return 'enabledXmit(2)' or 'enabledRcv(3)'. Interfaces operating in half-duplex mode will always return 'disabled(1)'. Interfaces on which auto-negotiation is enabled but not yet completed should return the value 'disabled(1)'.")
_Dot3InPauseFrames_Type = Counter32
_Dot3InPauseFrames_Object = MibTableColumn
dot3InPauseFrames = _Dot3InPauseFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 10, 1, 3),
    _Dot3InPauseFrames_Type()
)
dot3InPauseFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3InPauseFrames.setStatus("current")
if mibBuilder.loadTexts:
    dot3InPauseFrames.setReference("[IEEE 802.3 Std.], 30.3.4.3, aPAUSEMACCtrlFramesReceived.")
if mibBuilder.loadTexts:
    dot3InPauseFrames.setDescription("A count of MAC Control frames received on this interface with an opcode indicating the PAUSE operation. This counter does not increment when the interface is operating in half-duplex mode. For interfaces operating at 10 Gb/s, this counter can roll over in less than 5 minutes if it is incrementing at its maximum rate. Since that amount of time could be less than a management station's poll cycle time, in order to avoid a loss of information, a management station is advised to poll the dot3HCInPauseFrames object for 10 Gb/s or faster interfaces. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3OutPauseFrames_Type = Counter32
_Dot3OutPauseFrames_Object = MibTableColumn
dot3OutPauseFrames = _Dot3OutPauseFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 10, 1, 4),
    _Dot3OutPauseFrames_Type()
)
dot3OutPauseFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3OutPauseFrames.setStatus("current")
if mibBuilder.loadTexts:
    dot3OutPauseFrames.setReference("[IEEE 802.3 Std.], 30.3.4.2, aPAUSEMACCtrlFramesTransmitted.")
if mibBuilder.loadTexts:
    dot3OutPauseFrames.setDescription("A count of MAC Control frames transmitted on this interface with an opcode indicating the PAUSE operation. This counter does not increment when the interface is operating in half-duplex mode. For interfaces operating at 10 Gb/s, this counter can roll over in less than 5 minutes if it is incrementing at its maximum rate. Since that amount of time could be less than a management station's poll cycle time, in order to avoid a loss of information, a management station is advised to poll the dot3HCOutPauseFrames object for 10 Gb/s or faster interfaces. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3HCInPauseFrames_Type = Counter64
_Dot3HCInPauseFrames_Object = MibTableColumn
dot3HCInPauseFrames = _Dot3HCInPauseFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 10, 1, 5),
    _Dot3HCInPauseFrames_Type()
)
dot3HCInPauseFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3HCInPauseFrames.setStatus("current")
if mibBuilder.loadTexts:
    dot3HCInPauseFrames.setReference("[IEEE 802.3 Std.], 30.3.4.3, aPAUSEMACCtrlFramesReceived.")
if mibBuilder.loadTexts:
    dot3HCInPauseFrames.setDescription("A count of MAC Control frames received on this interface with an opcode indicating the PAUSE operation. This counter does not increment when the interface is operating in half-duplex mode. This counter is a 64 bit version of dot3InPauseFrames. It should be used on interfaces operating at 10 Gb/s or faster. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3HCOutPauseFrames_Type = Counter64
_Dot3HCOutPauseFrames_Object = MibTableColumn
dot3HCOutPauseFrames = _Dot3HCOutPauseFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 10, 1, 6),
    _Dot3HCOutPauseFrames_Type()
)
dot3HCOutPauseFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3HCOutPauseFrames.setStatus("current")
if mibBuilder.loadTexts:
    dot3HCOutPauseFrames.setReference("[IEEE 802.3 Std.], 30.3.4.2, aPAUSEMACCtrlFramesTransmitted.")
if mibBuilder.loadTexts:
    dot3HCOutPauseFrames.setDescription("A count of MAC Control frames transmitted on this interface with an opcode indicating the PAUSE operation. This counter does not increment when the interface is operating in half-duplex mode. This counter is a 64 bit version of dot3OutPauseFrames. It should be used on interfaces operating at 10 Gb/s or faster. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3HCStatsTable_Object = MibTable
dot3HCStatsTable = _Dot3HCStatsTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 11)
)
if mibBuilder.loadTexts:
    dot3HCStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    dot3HCStatsTable.setDescription("A table containing 64-bit versions of error counters from the dot3StatsTable. The 32-bit versions of these counters may roll over quite quickly on higher speed ethernet interfaces. The counters that have 64-bit versions in this table are the counters that apply to full-duplex interfaces, since 10 Gb/s and faster ethernet-like interfaces do not support half-duplex, and very few 1000 Mb/s ethernet-like interfaces support half-duplex. Entries in this table are recommended for interfaces capable of operating at 1000 Mb/s or faster, and are required for interfaces capable of operating at 10 Gb/s or faster. Lower speed ethernet-like interfaces do not need entries in this table, in which case there may be fewer entries in this table than in the dot3StatsTable. However, implementations containing interfaces with a mix of speeds may choose to implement entries in this table for all ethernet-like interfaces.")
_Dot3HCStatsEntry_Object = MibTableRow
dot3HCStatsEntry = _Dot3HCStatsEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 11, 1)
)
dot3HCStatsEntry.setIndexNames(
    (0, "EtherLike-MIB", "dot3StatsIndex"),
)
if mibBuilder.loadTexts:
    dot3HCStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot3HCStatsEntry.setDescription("An entry containing 64-bit statistics for a single ethernet-like interface.")
_Dot3HCStatsAlignmentErrors_Type = Counter64
_Dot3HCStatsAlignmentErrors_Object = MibTableColumn
dot3HCStatsAlignmentErrors = _Dot3HCStatsAlignmentErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 11, 1, 1),
    _Dot3HCStatsAlignmentErrors_Type()
)
dot3HCStatsAlignmentErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3HCStatsAlignmentErrors.setStatus("current")
if mibBuilder.loadTexts:
    dot3HCStatsAlignmentErrors.setReference("[IEEE 802.3 Std.], 30.3.1.1.7, aAlignmentErrors")
if mibBuilder.loadTexts:
    dot3HCStatsAlignmentErrors.setDescription("A count of frames received on a particular interface that are not an integral number of octets in length and do not pass the FCS check. The count represented by an instance of this object is incremented when the alignmentError status is returned by the MAC service to the LLC (or other MAC user). Received frames for which multiple error conditions pertain are, according to the conventions of IEEE 802.3 Layer Management, counted exclusively according to the error status presented to the LLC. This counter does not increment for group encoding schemes greater than 4 bits per group. This counter is a 64 bit version of dot3StatsAlignmentErrors. It should be used on interfaces operating at 10 Gb/s or faster. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3HCStatsFCSErrors_Type = Counter64
_Dot3HCStatsFCSErrors_Object = MibTableColumn
dot3HCStatsFCSErrors = _Dot3HCStatsFCSErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 11, 1, 2),
    _Dot3HCStatsFCSErrors_Type()
)
dot3HCStatsFCSErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3HCStatsFCSErrors.setStatus("current")
if mibBuilder.loadTexts:
    dot3HCStatsFCSErrors.setReference("[IEEE 802.3 Std.], 30.3.1.1.6, aFrameCheckSequenceErrors.")
if mibBuilder.loadTexts:
    dot3HCStatsFCSErrors.setDescription("A count of frames received on a particular interface that are an integral number of octets in length but do not pass the FCS check. This count does not include frames received with frame-too-long or frame-too-short error. The count represented by an instance of this object is incremented when the frameCheckError status is returned by the MAC service to the LLC (or other MAC user). Received frames for which multiple error conditions pertain are, according to the conventions of IEEE 802.3 Layer Management, counted exclusively according to the error status presented to the LLC. Note: Coding errors detected by the physical layer for speeds above 10 Mb/s will cause the frame to fail the FCS check. This counter is a 64 bit version of dot3StatsFCSErrors. It should be used on interfaces operating at 10 Gb/s or faster. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3HCStatsInternalMacTransmitErrors_Type = Counter64
_Dot3HCStatsInternalMacTransmitErrors_Object = MibTableColumn
dot3HCStatsInternalMacTransmitErrors = _Dot3HCStatsInternalMacTransmitErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 11, 1, 3),
    _Dot3HCStatsInternalMacTransmitErrors_Type()
)
dot3HCStatsInternalMacTransmitErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3HCStatsInternalMacTransmitErrors.setStatus("current")
if mibBuilder.loadTexts:
    dot3HCStatsInternalMacTransmitErrors.setReference("[IEEE 802.3 Std.], 30.3.1.1.12, aFramesLostDueToIntMACXmitError.")
if mibBuilder.loadTexts:
    dot3HCStatsInternalMacTransmitErrors.setDescription("A count of frames for which transmission on a particular interface fails due to an internal MAC sublayer transmit error. A frame is only counted by an instance of this object if it is not counted by the corresponding instance of either the dot3StatsLateCollisions object, the dot3StatsExcessiveCollisions object, or the dot3StatsCarrierSenseErrors object. The precise meaning of the count represented by an instance of this object is implementation- specific. In particular, an instance of this object may represent a count of transmission errors on a particular interface that are not otherwise counted. This counter is a 64 bit version of dot3StatsInternalMacTransmitErrors. It should be used on interfaces operating at 10 Gb/s or faster. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3HCStatsFrameTooLongs_Type = Counter64
_Dot3HCStatsFrameTooLongs_Object = MibTableColumn
dot3HCStatsFrameTooLongs = _Dot3HCStatsFrameTooLongs_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 11, 1, 4),
    _Dot3HCStatsFrameTooLongs_Type()
)
dot3HCStatsFrameTooLongs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3HCStatsFrameTooLongs.setStatus("current")
if mibBuilder.loadTexts:
    dot3HCStatsFrameTooLongs.setReference("[IEEE 802.3 Std.], 30.3.1.1.25, aFrameTooLongErrors.")
if mibBuilder.loadTexts:
    dot3HCStatsFrameTooLongs.setDescription("A count of frames received on a particular interface that exceed the maximum permitted frame size. The count represented by an instance of this object is incremented when the frameTooLong status is returned by the MAC service to the LLC (or other MAC user). Received frames for which multiple error conditions pertain are, according to the conventions of IEEE 802.3 Layer Management, counted exclusively according to the error status presented to the LLC. This counter is a 64 bit version of dot3StatsFrameTooLongs. It should be used on interfaces operating at 10 Gb/s or faster. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3HCStatsInternalMacReceiveErrors_Type = Counter64
_Dot3HCStatsInternalMacReceiveErrors_Object = MibTableColumn
dot3HCStatsInternalMacReceiveErrors = _Dot3HCStatsInternalMacReceiveErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 11, 1, 5),
    _Dot3HCStatsInternalMacReceiveErrors_Type()
)
dot3HCStatsInternalMacReceiveErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3HCStatsInternalMacReceiveErrors.setStatus("current")
if mibBuilder.loadTexts:
    dot3HCStatsInternalMacReceiveErrors.setReference("[IEEE 802.3 Std.], 30.3.1.1.15, aFramesLostDueToIntMACRcvError.")
if mibBuilder.loadTexts:
    dot3HCStatsInternalMacReceiveErrors.setDescription("A count of frames for which reception on a particular interface fails due to an internal MAC sublayer receive error. A frame is only counted by an instance of this object if it is not counted by the corresponding instance of either the dot3StatsFrameTooLongs object, the dot3StatsAlignmentErrors object, or the dot3StatsFCSErrors object. The precise meaning of the count represented by an instance of this object is implementation- specific. In particular, an instance of this object may represent a count of receive errors on a particular interface that are not otherwise counted. This counter is a 64 bit version of dot3StatsInternalMacReceiveErrors. It should be used on interfaces operating at 10 Gb/s or faster. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_Dot3HCStatsSymbolErrors_Type = Counter64
_Dot3HCStatsSymbolErrors_Object = MibTableColumn
dot3HCStatsSymbolErrors = _Dot3HCStatsSymbolErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 7, 11, 1, 6),
    _Dot3HCStatsSymbolErrors_Type()
)
dot3HCStatsSymbolErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot3HCStatsSymbolErrors.setStatus("current")
if mibBuilder.loadTexts:
    dot3HCStatsSymbolErrors.setReference("[IEEE 802.3 Std.], 30.3.2.1.5, aSymbolErrorDuringCarrier.")
if mibBuilder.loadTexts:
    dot3HCStatsSymbolErrors.setDescription("For an interface operating at 100 Mb/s, the number of times there was an invalid data symbol when a valid carrier was present. For an interface operating in half-duplex mode at 1000 Mb/s, the number of times the receiving media is non-idle (a carrier event) for a period of time equal to or greater than slotTime, and during which there was at least one occurrence of an event that causes the PHY to indicate 'Data reception error' or 'carrier extend error' on the GMII. For an interface operating in full-duplex mode at 1000 Mb/s, the number of times the receiving media is non-idle (a carrier event) for a period of time equal to or greater than minFrameSize, and during which there was at least one occurrence of an event that causes the PHY to indicate 'Data reception error' on the GMII. For an interface operating at 10 Gb/s, the number of times the receiving media is non-idle (a carrier event) for a period of time equal to or greater than minFrameSize, and during which there was at least one occurrence of an event that causes the PHY to indicate 'Receive Error' on the XGMII. The count represented by an instance of this object is incremented at most once per carrier event, even if multiple symbol errors occur during the carrier event. This count does not increment if a collision is present. This counter is a 64 bit version of dot3StatsSymbolErrors. It should be used on interfaces operating at 10 Gb/s or faster. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_EtherMIBObjects_ObjectIdentity = ObjectIdentity
etherMIBObjects = _EtherMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 35, 1)
)
_EtherConformance_ObjectIdentity = ObjectIdentity
etherConformance = _EtherConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 35, 2)
)
_EtherGroups_ObjectIdentity = ObjectIdentity
etherGroups = _EtherGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 35, 2, 1)
)
_EtherCompliances_ObjectIdentity = ObjectIdentity
etherCompliances = _EtherCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 35, 2, 2)
)

# Managed Objects groups

etherStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 35, 2, 1, 1)
)
etherStatsGroup.setObjects(
      *(("EtherLike-MIB", "dot3StatsIndex"),
        ("EtherLike-MIB", "dot3StatsAlignmentErrors"),
        ("EtherLike-MIB", "dot3StatsFCSErrors"),
        ("EtherLike-MIB", "dot3StatsSingleCollisionFrames"),
        ("EtherLike-MIB", "dot3StatsMultipleCollisionFrames"),
        ("EtherLike-MIB", "dot3StatsSQETestErrors"),
        ("EtherLike-MIB", "dot3StatsDeferredTransmissions"),
        ("EtherLike-MIB", "dot3StatsLateCollisions"),
        ("EtherLike-MIB", "dot3StatsExcessiveCollisions"),
        ("EtherLike-MIB", "dot3StatsInternalMacTransmitErrors"),
        ("EtherLike-MIB", "dot3StatsCarrierSenseErrors"),
        ("EtherLike-MIB", "dot3StatsFrameTooLongs"),
        ("EtherLike-MIB", "dot3StatsInternalMacReceiveErrors"),
        ("EtherLike-MIB", "dot3StatsEtherChipSet"))
)
if mibBuilder.loadTexts:
    etherStatsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    etherStatsGroup.setDescription("********* THIS GROUP IS DEPRECATED ********** A collection of objects providing information applicable to all ethernet-like network interfaces. This object group has been deprecated and replaced by etherStatsBaseGroup and etherStatsLowSpeedGroup.")

etherCollisionTableGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 35, 2, 1, 2)
)
etherCollisionTableGroup.setObjects(
    ("EtherLike-MIB", "dot3CollFrequencies")
)
if mibBuilder.loadTexts:
    etherCollisionTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    etherCollisionTableGroup.setDescription("A collection of objects providing a histogram of packets successfully transmitted after experiencing exactly N collisions.")

etherStats100MbsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 35, 2, 1, 3)
)
etherStats100MbsGroup.setObjects(
      *(("EtherLike-MIB", "dot3StatsIndex"),
        ("EtherLike-MIB", "dot3StatsAlignmentErrors"),
        ("EtherLike-MIB", "dot3StatsFCSErrors"),
        ("EtherLike-MIB", "dot3StatsSingleCollisionFrames"),
        ("EtherLike-MIB", "dot3StatsMultipleCollisionFrames"),
        ("EtherLike-MIB", "dot3StatsDeferredTransmissions"),
        ("EtherLike-MIB", "dot3StatsLateCollisions"),
        ("EtherLike-MIB", "dot3StatsExcessiveCollisions"),
        ("EtherLike-MIB", "dot3StatsInternalMacTransmitErrors"),
        ("EtherLike-MIB", "dot3StatsCarrierSenseErrors"),
        ("EtherLike-MIB", "dot3StatsFrameTooLongs"),
        ("EtherLike-MIB", "dot3StatsInternalMacReceiveErrors"),
        ("EtherLike-MIB", "dot3StatsEtherChipSet"),
        ("EtherLike-MIB", "dot3StatsSymbolErrors"))
)
if mibBuilder.loadTexts:
    etherStats100MbsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    etherStats100MbsGroup.setDescription("********* THIS GROUP IS DEPRECATED ********** A collection of objects providing information applicable to 100 Mb/sec ethernet-like network interfaces. This object group has been deprecated and replaced by etherStatsBaseGroup and etherStatsHighSpeedGroup.")

etherStatsBaseGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 35, 2, 1, 4)
)
etherStatsBaseGroup.setObjects(
      *(("EtherLike-MIB", "dot3StatsIndex"),
        ("EtherLike-MIB", "dot3StatsAlignmentErrors"),
        ("EtherLike-MIB", "dot3StatsFCSErrors"),
        ("EtherLike-MIB", "dot3StatsSingleCollisionFrames"),
        ("EtherLike-MIB", "dot3StatsMultipleCollisionFrames"),
        ("EtherLike-MIB", "dot3StatsDeferredTransmissions"),
        ("EtherLike-MIB", "dot3StatsLateCollisions"),
        ("EtherLike-MIB", "dot3StatsExcessiveCollisions"),
        ("EtherLike-MIB", "dot3StatsInternalMacTransmitErrors"),
        ("EtherLike-MIB", "dot3StatsCarrierSenseErrors"),
        ("EtherLike-MIB", "dot3StatsFrameTooLongs"),
        ("EtherLike-MIB", "dot3StatsInternalMacReceiveErrors"))
)
if mibBuilder.loadTexts:
    etherStatsBaseGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    etherStatsBaseGroup.setDescription("********* THIS GROUP IS DEPRECATED ********** A collection of objects providing information applicable to all ethernet-like network interfaces. This object group has been deprecated and replaced by etherStatsBaseGroup2 and etherStatsHalfDuplexGroup, to separate objects which must be implemented by all ethernet-like network interfaces from objects that need only be implemented on ethernet-like network interfaces that are capable of half-duplex operation.")

etherStatsLowSpeedGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 35, 2, 1, 5)
)
etherStatsLowSpeedGroup.setObjects(
    ("EtherLike-MIB", "dot3StatsSQETestErrors")
)
if mibBuilder.loadTexts:
    etherStatsLowSpeedGroup.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsLowSpeedGroup.setDescription("A collection of objects providing information applicable to ethernet-like network interfaces capable of operating at 10 Mb/s or slower in half-duplex mode.")

etherStatsHighSpeedGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 35, 2, 1, 6)
)
etherStatsHighSpeedGroup.setObjects(
    ("EtherLike-MIB", "dot3StatsSymbolErrors")
)
if mibBuilder.loadTexts:
    etherStatsHighSpeedGroup.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsHighSpeedGroup.setDescription("A collection of objects providing information applicable to ethernet-like network interfaces capable of operating at 100 Mb/s or faster.")

etherDuplexGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 35, 2, 1, 7)
)
etherDuplexGroup.setObjects(
    ("EtherLike-MIB", "dot3StatsDuplexStatus")
)
if mibBuilder.loadTexts:
    etherDuplexGroup.setStatus("current")
if mibBuilder.loadTexts:
    etherDuplexGroup.setDescription("A collection of objects providing information about the duplex mode of an ethernet-like network interface.")

etherControlGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 35, 2, 1, 8)
)
etherControlGroup.setObjects(
      *(("EtherLike-MIB", "dot3ControlFunctionsSupported"),
        ("EtherLike-MIB", "dot3ControlInUnknownOpcodes"))
)
if mibBuilder.loadTexts:
    etherControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    etherControlGroup.setDescription("A collection of objects providing information about the MAC Control sublayer on ethernet-like network interfaces.")

etherControlPauseGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 35, 2, 1, 9)
)
etherControlPauseGroup.setObjects(
      *(("EtherLike-MIB", "dot3PauseAdminMode"),
        ("EtherLike-MIB", "dot3PauseOperMode"),
        ("EtherLike-MIB", "dot3InPauseFrames"),
        ("EtherLike-MIB", "dot3OutPauseFrames"))
)
if mibBuilder.loadTexts:
    etherControlPauseGroup.setStatus("current")
if mibBuilder.loadTexts:
    etherControlPauseGroup.setDescription("A collection of objects providing information about and control of the MAC Control PAUSE function on ethernet-like network interfaces.")

etherStatsBaseGroup2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 35, 2, 1, 10)
)
etherStatsBaseGroup2.setObjects(
      *(("EtherLike-MIB", "dot3StatsIndex"),
        ("EtherLike-MIB", "dot3StatsAlignmentErrors"),
        ("EtherLike-MIB", "dot3StatsFCSErrors"),
        ("EtherLike-MIB", "dot3StatsInternalMacTransmitErrors"),
        ("EtherLike-MIB", "dot3StatsFrameTooLongs"),
        ("EtherLike-MIB", "dot3StatsInternalMacReceiveErrors"))
)
if mibBuilder.loadTexts:
    etherStatsBaseGroup2.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsBaseGroup2.setDescription("A collection of objects providing information applicable to all ethernet-like network interfaces.")

etherStatsHalfDuplexGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 35, 2, 1, 11)
)
etherStatsHalfDuplexGroup.setObjects(
      *(("EtherLike-MIB", "dot3StatsSingleCollisionFrames"),
        ("EtherLike-MIB", "dot3StatsMultipleCollisionFrames"),
        ("EtherLike-MIB", "dot3StatsDeferredTransmissions"),
        ("EtherLike-MIB", "dot3StatsLateCollisions"),
        ("EtherLike-MIB", "dot3StatsExcessiveCollisions"),
        ("EtherLike-MIB", "dot3StatsCarrierSenseErrors"))
)
if mibBuilder.loadTexts:
    etherStatsHalfDuplexGroup.setStatus("current")
if mibBuilder.loadTexts:
    etherStatsHalfDuplexGroup.setDescription("A collection of objects providing information applicable only to half-duplex ethernet-like network interfaces.")

etherHCStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 35, 2, 1, 12)
)
etherHCStatsGroup.setObjects(
      *(("EtherLike-MIB", "dot3HCStatsAlignmentErrors"),
        ("EtherLike-MIB", "dot3HCStatsFCSErrors"),
        ("EtherLike-MIB", "dot3HCStatsInternalMacTransmitErrors"),
        ("EtherLike-MIB", "dot3HCStatsFrameTooLongs"),
        ("EtherLike-MIB", "dot3HCStatsInternalMacReceiveErrors"),
        ("EtherLike-MIB", "dot3HCStatsSymbolErrors"))
)
if mibBuilder.loadTexts:
    etherHCStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    etherHCStatsGroup.setDescription("A collection of objects providing high-capacity statistics applicable to higher-speed ethernet-like network interfaces.")

etherHCControlGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 35, 2, 1, 13)
)
etherHCControlGroup.setObjects(
    ("EtherLike-MIB", "dot3HCControlInUnknownOpcodes")
)
if mibBuilder.loadTexts:
    etherHCControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    etherHCControlGroup.setDescription("A collection of objects providing high-capacity statistics for the MAC Control sublayer on higher-speed ethernet-like network interfaces.")

etherHCControlPauseGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 35, 2, 1, 14)
)
etherHCControlPauseGroup.setObjects(
      *(("EtherLike-MIB", "dot3HCInPauseFrames"),
        ("EtherLike-MIB", "dot3HCOutPauseFrames"))
)
if mibBuilder.loadTexts:
    etherHCControlPauseGroup.setStatus("current")
if mibBuilder.loadTexts:
    etherHCControlPauseGroup.setDescription("A collection of objects providing high-capacity statistics for the MAC Control PAUSE function on higher-speed ethernet-like network interfaces.")

etherRateControlGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 35, 2, 1, 15)
)
etherRateControlGroup.setObjects(
      *(("EtherLike-MIB", "dot3StatsRateControlAbility"),
        ("EtherLike-MIB", "dot3StatsRateControlStatus"))
)
if mibBuilder.loadTexts:
    etherRateControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    etherRateControlGroup.setDescription("A collection of objects providing information about the Rate Control function on ethernet-like interfaces.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

etherCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 35, 2, 2, 1)
)
etherCompliance.setObjects(
      *(("EtherLike-MIB", "etherStatsGroup"),
        ("EtherLike-MIB", "etherCollisionTableGroup"))
)
if mibBuilder.loadTexts:
    etherCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    etherCompliance.setDescription("******** THIS COMPLIANCE IS DEPRECATED ******** The compliance statement for managed network entities which have ethernet-like network interfaces. This compliance is deprecated and replaced by dot3Compliance.")

ether100MbsCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 35, 2, 2, 2)
)
ether100MbsCompliance.setObjects(
      *(("EtherLike-MIB", "etherStats100MbsGroup"),
        ("EtherLike-MIB", "etherCollisionTableGroup"))
)
if mibBuilder.loadTexts:
    ether100MbsCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ether100MbsCompliance.setDescription("******** THIS COMPLIANCE IS DEPRECATED ******** The compliance statement for managed network entities which have 100 Mb/sec ethernet-like network interfaces. This compliance is deprecated and replaced by dot3Compliance.")

dot3Compliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 35, 2, 2, 3)
)
dot3Compliance.setObjects(
      *(("EtherLike-MIB", "etherStatsBaseGroup"),
        ("EtherLike-MIB", "etherDuplexGroup"),
        ("EtherLike-MIB", "etherStatsLowSpeedGroup"),
        ("EtherLike-MIB", "etherStatsHighSpeedGroup"),
        ("EtherLike-MIB", "etherControlGroup"),
        ("EtherLike-MIB", "etherControlPauseGroup"),
        ("EtherLike-MIB", "etherCollisionTableGroup"))
)
if mibBuilder.loadTexts:
    dot3Compliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    dot3Compliance.setDescription("******** THIS COMPLIANCE IS DEPRECATED ******** The compliance statement for managed network entities which have ethernet-like network interfaces. This compliance is deprecated and replaced by dot3Compliance2.")

dot3Compliance2 = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 35, 2, 2, 4)
)
dot3Compliance2.setObjects(
      *(("EtherLike-MIB", "etherStatsBaseGroup2"),
        ("EtherLike-MIB", "etherDuplexGroup"),
        ("EtherLike-MIB", "etherRateControlGroup"),
        ("EtherLike-MIB", "etherStatsLowSpeedGroup"),
        ("EtherLike-MIB", "etherStatsHighSpeedGroup"),
        ("EtherLike-MIB", "etherStatsHalfDuplexGroup"),
        ("EtherLike-MIB", "etherHCStatsGroup"),
        ("EtherLike-MIB", "etherControlGroup"),
        ("EtherLike-MIB", "etherHCControlGroup"),
        ("EtherLike-MIB", "etherControlPauseGroup"),
        ("EtherLike-MIB", "etherHCControlPauseGroup"),
        ("EtherLike-MIB", "etherCollisionTableGroup"))
)
if mibBuilder.loadTexts:
    dot3Compliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    dot3Compliance2.setDescription("The compliance statement for managed network entities which have ethernet-like network interfaces. Note that compliance with this MIB module requires compliance with the ifCompliance3 MODULE-COMPLIANCE statement of the IF-MIB (RFC2863). In addition, compliance with this MIB module requires compliance with the mauModIfCompl3 MODULE-COMPLIANCE statement of the MAU-MIB (RFC3636).")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "EtherLike-MIB",
    **{"dot3": dot3,
       "dot3StatsTable": dot3StatsTable,
       "dot3StatsEntry": dot3StatsEntry,
       "dot3StatsIndex": dot3StatsIndex,
       "dot3StatsAlignmentErrors": dot3StatsAlignmentErrors,
       "dot3StatsFCSErrors": dot3StatsFCSErrors,
       "dot3StatsSingleCollisionFrames": dot3StatsSingleCollisionFrames,
       "dot3StatsMultipleCollisionFrames": dot3StatsMultipleCollisionFrames,
       "dot3StatsSQETestErrors": dot3StatsSQETestErrors,
       "dot3StatsDeferredTransmissions": dot3StatsDeferredTransmissions,
       "dot3StatsLateCollisions": dot3StatsLateCollisions,
       "dot3StatsExcessiveCollisions": dot3StatsExcessiveCollisions,
       "dot3StatsInternalMacTransmitErrors": dot3StatsInternalMacTransmitErrors,
       "dot3StatsCarrierSenseErrors": dot3StatsCarrierSenseErrors,
       "dot3StatsFrameTooLongs": dot3StatsFrameTooLongs,
       "dot3StatsInternalMacReceiveErrors": dot3StatsInternalMacReceiveErrors,
       "dot3StatsEtherChipSet": dot3StatsEtherChipSet,
       "dot3StatsSymbolErrors": dot3StatsSymbolErrors,
       "dot3StatsDuplexStatus": dot3StatsDuplexStatus,
       "dot3StatsRateControlAbility": dot3StatsRateControlAbility,
       "dot3StatsRateControlStatus": dot3StatsRateControlStatus,
       "dot3CollTable": dot3CollTable,
       "dot3CollEntry": dot3CollEntry,
       "dot3CollCount": dot3CollCount,
       "dot3CollFrequencies": dot3CollFrequencies,
       "dot3Tests": dot3Tests,
       "dot3TestTdr": dot3TestTdr,
       "dot3TestLoopBack": dot3TestLoopBack,
       "dot3Errors": dot3Errors,
       "dot3ErrorInitError": dot3ErrorInitError,
       "dot3ErrorLoopbackError": dot3ErrorLoopbackError,
       "dot3ControlTable": dot3ControlTable,
       "dot3ControlEntry": dot3ControlEntry,
       "dot3ControlFunctionsSupported": dot3ControlFunctionsSupported,
       "dot3ControlInUnknownOpcodes": dot3ControlInUnknownOpcodes,
       "dot3HCControlInUnknownOpcodes": dot3HCControlInUnknownOpcodes,
       "dot3PauseTable": dot3PauseTable,
       "dot3PauseEntry": dot3PauseEntry,
       "dot3PauseAdminMode": dot3PauseAdminMode,
       "dot3PauseOperMode": dot3PauseOperMode,
       "dot3InPauseFrames": dot3InPauseFrames,
       "dot3OutPauseFrames": dot3OutPauseFrames,
       "dot3HCInPauseFrames": dot3HCInPauseFrames,
       "dot3HCOutPauseFrames": dot3HCOutPauseFrames,
       "dot3HCStatsTable": dot3HCStatsTable,
       "dot3HCStatsEntry": dot3HCStatsEntry,
       "dot3HCStatsAlignmentErrors": dot3HCStatsAlignmentErrors,
       "dot3HCStatsFCSErrors": dot3HCStatsFCSErrors,
       "dot3HCStatsInternalMacTransmitErrors": dot3HCStatsInternalMacTransmitErrors,
       "dot3HCStatsFrameTooLongs": dot3HCStatsFrameTooLongs,
       "dot3HCStatsInternalMacReceiveErrors": dot3HCStatsInternalMacReceiveErrors,
       "dot3HCStatsSymbolErrors": dot3HCStatsSymbolErrors,
       "etherMIB": etherMIB,
       "etherMIBObjects": etherMIBObjects,
       "etherConformance": etherConformance,
       "etherGroups": etherGroups,
       "etherStatsGroup": etherStatsGroup,
       "etherCollisionTableGroup": etherCollisionTableGroup,
       "etherStats100MbsGroup": etherStats100MbsGroup,
       "etherStatsBaseGroup": etherStatsBaseGroup,
       "etherStatsLowSpeedGroup": etherStatsLowSpeedGroup,
       "etherStatsHighSpeedGroup": etherStatsHighSpeedGroup,
       "etherDuplexGroup": etherDuplexGroup,
       "etherControlGroup": etherControlGroup,
       "etherControlPauseGroup": etherControlPauseGroup,
       "etherStatsBaseGroup2": etherStatsBaseGroup2,
       "etherStatsHalfDuplexGroup": etherStatsHalfDuplexGroup,
       "etherHCStatsGroup": etherHCStatsGroup,
       "etherHCControlGroup": etherHCControlGroup,
       "etherHCControlPauseGroup": etherHCControlPauseGroup,
       "etherRateControlGroup": etherRateControlGroup,
       "etherCompliances": etherCompliances,
       "etherCompliance": etherCompliance,
       "ether100MbsCompliance": ether100MbsCompliance,
       "dot3Compliance": dot3Compliance,
       "dot3Compliance2": dot3Compliance2}
)
