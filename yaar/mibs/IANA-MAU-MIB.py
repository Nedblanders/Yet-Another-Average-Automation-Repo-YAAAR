# SNMP MIB module (IANA-MAU-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\IANA-MAU-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:49:11 2026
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
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup")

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

ianaMauMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 154)
)
if mibBuilder.loadTexts:
    ianaMauMIB.setRevisions(
        ("2010-02-23 00:00",
         "2007-04-21 00:00")
    )
if mibBuilder.loadTexts:
    ianaMauMIB.setLastUpdated("201002230000Z")
if mibBuilder.loadTexts:
    ianaMauMIB.setOrganization("IANA")
if mibBuilder.loadTexts:
    ianaMauMIB.setContactInfo(" Internet Assigned Numbers Authority Postal: ICANN 4676 Admiralty Way, Suite 330 Marina del Rey, CA 90292 Tel: +1-310-823-9358 EMail: iana&iana.org")
if mibBuilder.loadTexts:
    ianaMauMIB.setDescription("This MIB module defines dot3MauType OBJECT-IDENTITIES and IANAifMauListBits, IANAifMauMediaAvailable, IANAifMauAutoNegCapBits, and IANAifJackType TEXTUAL-CONVENTIONs, specifying enumerated values of the ifMauTypeListBits, ifMauMediaAvailable / rpMauMediaAvailable, ifMauAutoNegCapabilityBits / ifMauAutoNegCapAdvertisedBits / ifMauAutoNegCapReceivedBits and ifJackType / rpJackType objects respectively, defined in the MAU-MIB. It is intended that each new MAU type, Media Availability state, Auto Negotiation capability and/or Jack type defined by the IEEE 802.3 working group and approved for publication in a revision of IEEE Std 802.3 will be added to this MIB module, provided that it is suitable for being managed by the base objects in the MAU-MIB. An Expert Review, as defined in RFC 2434 [RFC2434], is REQUIRED for such additions. The following reference is used throughout this MIB module: [IEEE802.3] refers to: IEEE Std 802.3, 2005 Edition: 'IEEE Standard for Information technology - Telecommunications and information exchange between systems - Local and metropolitan area networks - Specific requirements - Part 3: Carrier sense multiple access with collision detection (CSMA/CD) access method and physical layer specifications'. This reference should be updated as appropriate when new MAU types, Media Availability states, Auto Negotiation capabilities, and/or Jack types are added to this MIB module. Copyright (C) The IETF Trust (2007). The initial version of this MIB module was published in RFC 4836; for full legal notices see the RFC itself. Supplementary information may be available at: http://www.ietf.org/copyrights/ianamib.html")


# Types definitions


# TEXTUAL-CONVENTIONS



class IANAifMauTypeListBits(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("bOther", 0),
          ("bAUI", 1),
          ("b10base5", 2),
          ("bFoirl", 3),
          ("b10base2", 4),
          ("b10baseT", 5),
          ("b10baseFP", 6),
          ("b10baseFB", 7),
          ("b10baseFL", 8),
          ("b10broad36", 9),
          ("b10baseTHD", 10),
          ("b10baseTFD", 11),
          ("b10baseFLHD", 12),
          ("b10baseFLFD", 13),
          ("b100baseT4", 14),
          ("b100baseTXHD", 15),
          ("b100baseTXFD", 16),
          ("b100baseFXHD", 17),
          ("b100baseFXFD", 18),
          ("b100baseT2HD", 19),
          ("b100baseT2FD", 20),
          ("b1000baseXHD", 21),
          ("b1000baseXFD", 22),
          ("b1000baseLXHD", 23),
          ("b1000baseLXFD", 24),
          ("b1000baseSXHD", 25),
          ("b1000baseSXFD", 26),
          ("b1000baseCXHD", 27),
          ("b1000baseCXFD", 28),
          ("b1000baseTHD", 29),
          ("b1000baseTFD", 30),
          ("b10GbaseX", 31),
          ("b10GbaseLX4", 32),
          ("b10GbaseR", 33),
          ("b10GbaseER", 34),
          ("b10GbaseLR", 35),
          ("b10GbaseSR", 36),
          ("b10GbaseW", 37),
          ("b10GbaseEW", 38),
          ("b10GbaseLW", 39),
          ("b10GbaseSW", 40),
          ("b10GbaseCX4", 41),
          ("b2BaseTL", 42),
          ("b10PassTS", 43),
          ("b100BaseBX10D", 44),
          ("b100BaseBX10U", 45),
          ("b100BaseLX10", 46),
          ("b1000BaseBX10D", 47),
          ("b1000BaseBX10U", 48),
          ("b1000BaseLX10", 49),
          ("b1000BasePX10D", 50),
          ("b1000BasePX10U", 51),
          ("b1000BasePX20D", 52),
          ("b1000BasePX20U", 53),
          ("b10GbaseT", 54),
          ("b10GbaseLRM", 55),
          ("b1000baseKX", 56),
          ("b10GbaseKX4", 57),
          ("b10GbaseKR", 58),
          ("b10G1GbasePRXD1", 59),
          ("b10G1GbasePRXD2", 60),
          ("b10G1GbasePRXD3", 61),
          ("b10G1GbasePRXU1", 62),
          ("b10G1GbasePRXU2", 63),
          ("b10G1GbasePRXU3", 64),
          ("b10GbasePRD1", 65),
          ("b10GbasePRD2", 66),
          ("b10GbasePRD3", 67),
          ("b10GbasePRU1", 68),
          ("b10GbasePRU3", 69))
    )
    if mibBuilder.loadTexts:
        description = "This data type is used as the syntax of the ifMauTypeListBits object in the (updated) definition of MAU-MIB's ifMauTable. The most recent version of this textual convention is available in the online version of this MIB module on the IANA web site. Requests for new values should be made to IANA via email (iana&iana.org). Note that changes in this textual convention SHALL be synchronized with relevant changes in the dot3MauType OBJECT-IDENTITIES."
    if mibBuilder.loadTexts:
        reference = "[IEEE802.3], Section 30.5.1.1.2"


class IANAifMauMediaAvailable(TextualConvention, Integer32):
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
              14,
              15,
              16,
              17,
              18,
              19,
              20)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("unknown", 2),
          ("available", 3),
          ("notAvailable", 4),
          ("remoteFault", 5),
          ("invalidSignal", 6),
          ("remoteJabber", 7),
          ("remoteLinkLoss", 8),
          ("remoteTest", 9),
          ("offline", 10),
          ("autoNegError", 11),
          ("pmdLinkFault", 12),
          ("wisFrameLoss", 13),
          ("wisSignalLoss", 14),
          ("pcsLinkFault", 15),
          ("excessiveBER", 16),
          ("dxsLinkFault", 17),
          ("pxsLinkFault", 18),
          ("availableReduced", 19),
          ("ready", 20))
    )

    if mibBuilder.loadTexts:
        description = "This data type is used as the syntax of the ifMauMediaAvailable and rpMauMediaAvailable objects in the (updated) definition of MAU-MIB's ifMauTable and rpMauTable respectively. Possible values are: other(1) - undefined (not listed below) unknown(2) - MAU's true state is unknown; e.g., during initialization available(3) - link, light, or loopback is normal notAvailable(4) - link loss, low light, or no loopback remoteFault(5) - a fault has been detected at the remote end of the link. This value applies to 10BASE-FB, 100BASE-T4 Far End Fault Indication and non-specified remote faults from a system running auto-negotiation invalidSignal(6) - invalid signal has been received from the other end of the link, 10BASE-FB only remoteJabber(7) - remote fault, due to jabber remoteLinkLoss(8) - remote fault, due to link loss remoteTest(9) - remote fault, due to test offline(10) - offline, Clause 37 Auto-Negotiation only autoNegError(11) - Auto-Negotiation Error, Clause 37 Auto-Negotiation only pmdLinkFault(12) - PMA/PMD receive link fault. In case of PAF (2BASE-TL / 10PASS-TS PHYs), all PMEs in the aggregation group have detected a link fault wisFrameLoss(13) - WIS loss of frame, 10GBASE-W only wisSignalLoss(14) - WIS loss of signal, 10GBASE-W only pcsLinkFault(15) - PCS receive link fault excessiveBER(16) - PCS Bit Error Ratio monitor reporting excessive error ratio dxsLinkFault(17) - DTE XGXS receive link fault, XAUI only pxsLinkFault(18) - PHY XGXS receive link fault, XAUI only availableReduced(19) - link normal, reduced bandwidth, 2BASE-TL / 10PASS-TS only ready(20) - at least one PME in the aggregation group is detecting handshake tones, 2BASE-TL / 10PASS-TS only If the MAU is a 10M b/s link or fiber type (FOIRL, 10BASE-T, 10BASE-F), then this is equivalent to the link test fail state/low light function. For an AUI, 10BASE2, 10BASE5, or 10BROAD36 MAU, this indicates whether loopback is detected on the DI circuit. The value of this attribute persists between packets for MAU types AUI, 10BASE5, 10BASE2, 10BROAD36, and 10BASEFP. At power-up or following a reset, the Media Available state will be unknown(2) for AUI, 10BASE5, 10BASE2, 10BROAD36, and 10BASE-FP MAUs. For these MAUs loopback will be tested on each transmission during which no collision is detected. If DI is receiving input when DO returns to IDL after a transmission and there has been no collision during the transmission, then loopback will be detected. The Media Available state will only change during noncollided transmissions for AUI, 10BASE2, 10BASE5, 10BROAD36, and 10BASE-FP MAUs. For 100BASE-T2, 100BASE-T4, 100BASE-TX, 100BASE-FX, 100BASE-LX10, and 100BASE-BX10 PHYs the enumerations match the states within the link integrity state diagram. Any MAU that implements management of [IEEE802.3] Clause 28 Auto-Negotiation, will map remote fault indication to remoteFault(5). Any MAU that implements management of Clause 37 Auto-Negotiation, will map the received RF1 and RF2 bits as follows: Offline maps to offline(10), Link_Failure maps to remoteFault(5), and Auto-Negotiation Error maps to autoNegError(11). The value remoteFault(5) applies to 10BASE-FB remote fault indication, the 100BASE-X far-end fault indication, and nonspecified remote faults from a system running Clause 28 Auto-Negotiation. The value remoteJabber(7), remoteLink loss(8), or remoteTest(9) SHOULD be used instead of remoteFault(5) where the reason for remote fault is identified in the remote signaling protocol. Where a Clause 22 MII or Clause 35 GMII is present, a logic one in the remote fault bit maps to the value remoteFault(5), a logic zero in the link status bit maps to the enumeration notAvailable(4). The value notAvailable(4) takes precedence over remoteFault(5). For 2BASE-TL and 10PASS-TS PHYs, the value unknown(2) maps to the condition where the PHY (PCS with connected PMEs) is initializing, the value ready(20) maps to the condition where the interface is down and at least one PME in the aggregation group is ready for handshake, the value available(3) maps to the condition where all the PMEs in the aggregation group are up, the value notAvailable(4) maps to the condition where all the PMEs in the aggregation group are down and no handshake tones are detected, the value availableReduced(19) maps to the condition where the interface is up, a link fault is detected at the receive direction by one or more PMEs in the aggregation group, but at least one PME is up and the enumeration pmdLinkFault(12) maps to the condition where a link fault is detected at the receive direction by all of the PMEs in the aggregation group. For 10 Gb/s the enumerations map to value of the link_fault variable within the Link Fault Signaling state diagram as follows: the value OK maps to the value available(3), the value Local Fault maps to the value notAvailable(4), and the value Remote Fault maps to the value remoteFault(5). The value pmdLinkFault(12), wisFrameLoss(13), wisSignalLoss(14), pcsLinkFault(15), excessiveBER(16), or dxsLinkFault(17) SHOULD be used instead of the value notAvailable(4), where the reason for the Local Fault state can be identified through the use of the Clause 45 MDIO Interface. Where multiple reasons for the Local Fault state can be identified, only the highest precedence error SHOULD be reported. This precedence in descending order is as follows: pxsLinkFault pmdLinkFault wisFrameLoss wisSignalLoss pcsLinkFault excessiveBER dxsLinkFault. Where a Clause 45 MDIO interface is present a logic zero in the PMA/PMD Receive link status bit ([IEEE802.3] Section 45.2.1.2.2) maps to the value pmdLinkFault(12), logic one in the LOF status bit (Section 45.2.2.10.4) maps to the value wisFrameLoss(13), a logic one in the LOS status bit (Section 45.2.2.10.5) maps to the value wisSignalLoss, a logic zero in the PCS Receive link status bit (Section 45.2.3.2.2) maps to the value pcsLinkFault(15), a logic one in the 10GBASE-R PCS Latched high BER status bit (Section 45.2.3.12.2) maps to the value excessiveBER, a logic zero in the DTE XS receive link status bit (Section 45.2.5.2.2) maps to the value dxsLinkFault(17) and a logic zero in the PHY XS transmit link status bit (Section 45.2.4.2.2) maps to the value pxsLinkFault(18). The most recent version of this textual convention is available in the online version of this MIB module on the IANA web site. Requests for new values should be made to IANA via email (iana&iana.org)."
    if mibBuilder.loadTexts:
        reference = "[IEEE802.3], Section 30.5.1.1.4"


class IANAifMauAutoNegCapBits(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("bOther", 0),
          ("b10baseT", 1),
          ("b10baseTFD", 2),
          ("b100baseT4", 3),
          ("b100baseTX", 4),
          ("b100baseTXFD", 5),
          ("b100baseT2", 6),
          ("b100baseT2FD", 7),
          ("bFdxPause", 8),
          ("bFdxAPause", 9),
          ("bFdxSPause", 10),
          ("bFdxBPause", 11),
          ("b1000baseX", 12),
          ("b1000baseXFD", 13),
          ("b1000baseT", 14),
          ("b1000baseTFD", 15),
          ("b10GbaseT", 16),
          ("b1000baseKX", 17),
          ("b10GbaseKX4", 18),
          ("b10GbaseKR", 19))
    )
    if mibBuilder.loadTexts:
        description = "This data type is used as the syntax of the ifMauAutoNegCapabilityBits, ifMauAutoNegCapAdvertisedBits, and ifMauAutoNegCapReceivedBits objects in the (updated) definition of MAU-MIB's ifMauAutoNegTable. The most recent version of this textual convention is available in the online version of this MIB module on the IANA web site. Requests for new values should be made to IANA via email (iana&iana.org)."
    if mibBuilder.loadTexts:
        reference = "[IEEE802.3], Section 30.6.1.1.5"


class IANAifJackType(TextualConvention, Integer32):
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
              14,
              15)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("rj45", 2),
          ("rj45S", 3),
          ("db9", 4),
          ("bnc", 5),
          ("fAUI", 6),
          ("mAUI", 7),
          ("fiberSC", 8),
          ("fiberMIC", 9),
          ("fiberST", 10),
          ("telco", 11),
          ("mtrj", 12),
          ("hssdc", 13),
          ("fiberLC", 14),
          ("cx4", 15))
    )

    if mibBuilder.loadTexts:
        description = "Common enumeration values for repeater and interface MAU jack types. This data type is used as the syntax of the ifJackType and rpJackType objects in the (updated) definition of MAU-MIB's ifJackTable and rpJackTable respectively. Possible values are: other(1) - undefined or unknown rj45(2) - RJ45 rj45S(3) - RJ45 shielded db9(4) - DB9 bnc(5) - BNC fAUI(6) - AUI female mAUI(7) - AUI male fiberSC(8) - SC fiber fiberMIC(9) - MIC fiber fiberST(10) - ST fiber telco(11) - Telco mtrj(12) - MT-RJ fiber hssdc(13) - fiber channel style-2 fiberLC(14) - LC fiber cx4(15) - IB4X for 10GBASE-CX4 The most recent version of this textual convention is available in the online version of this MIB module on the IANA web site. Requests for new values should be made to IANA via email (iana&iana.org)."


# MIB Managed Objects in the order of their OIDs

_Dot3MauType_ObjectIdentity = ObjectIdentity
dot3MauType = _Dot3MauType_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4)
)
_Dot3MauTypeAUI_ObjectIdentity = ObjectIdentity
dot3MauTypeAUI = _Dot3MauTypeAUI_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 1)
)
if mibBuilder.loadTexts:
    dot3MauTypeAUI.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauTypeAUI.setReference("[IEEE802.3], Section 7")
if mibBuilder.loadTexts:
    dot3MauTypeAUI.setDescription("no internal MAU, view from AUI")
_Dot3MauType10Base5_ObjectIdentity = ObjectIdentity
dot3MauType10Base5 = _Dot3MauType10Base5_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 2)
)
if mibBuilder.loadTexts:
    dot3MauType10Base5.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10Base5.setReference("[IEEE802.3], Section 7")
if mibBuilder.loadTexts:
    dot3MauType10Base5.setDescription("thick coax MAU")
_Dot3MauTypeFoirl_ObjectIdentity = ObjectIdentity
dot3MauTypeFoirl = _Dot3MauTypeFoirl_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 3)
)
if mibBuilder.loadTexts:
    dot3MauTypeFoirl.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauTypeFoirl.setReference("[IEEE802.3], Section 9.9")
if mibBuilder.loadTexts:
    dot3MauTypeFoirl.setDescription("FOIRL MAU")
_Dot3MauType10Base2_ObjectIdentity = ObjectIdentity
dot3MauType10Base2 = _Dot3MauType10Base2_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 4)
)
if mibBuilder.loadTexts:
    dot3MauType10Base2.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10Base2.setReference("[IEEE802.3], Section 10")
if mibBuilder.loadTexts:
    dot3MauType10Base2.setDescription("thin coax MAU")
_Dot3MauType10BaseT_ObjectIdentity = ObjectIdentity
dot3MauType10BaseT = _Dot3MauType10BaseT_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 5)
)
if mibBuilder.loadTexts:
    dot3MauType10BaseT.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10BaseT.setReference("[IEEE802.3], Section 14")
if mibBuilder.loadTexts:
    dot3MauType10BaseT.setDescription("UTP MAU. Note that it is strongly recommended that agents return either dot3MauType10BaseTHD or dot3MauType10BaseTFD if the duplex mode is known. However, management applications should be prepared to receive this MAU type value from older agent implementations.")
_Dot3MauType10BaseFP_ObjectIdentity = ObjectIdentity
dot3MauType10BaseFP = _Dot3MauType10BaseFP_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 6)
)
if mibBuilder.loadTexts:
    dot3MauType10BaseFP.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10BaseFP.setReference("[IEEE802.3], Section 16")
if mibBuilder.loadTexts:
    dot3MauType10BaseFP.setDescription("passive fiber MAU")
_Dot3MauType10BaseFB_ObjectIdentity = ObjectIdentity
dot3MauType10BaseFB = _Dot3MauType10BaseFB_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 7)
)
if mibBuilder.loadTexts:
    dot3MauType10BaseFB.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10BaseFB.setReference("[IEEE802.3], Section 17")
if mibBuilder.loadTexts:
    dot3MauType10BaseFB.setDescription("sync fiber MAU")
_Dot3MauType10BaseFL_ObjectIdentity = ObjectIdentity
dot3MauType10BaseFL = _Dot3MauType10BaseFL_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 8)
)
if mibBuilder.loadTexts:
    dot3MauType10BaseFL.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10BaseFL.setReference("[IEEE802.3], Section 18")
if mibBuilder.loadTexts:
    dot3MauType10BaseFL.setDescription("async fiber MAU. Note that it is strongly recommended that agents return either dot3MauType10BaseFLHD or dot3MauType10BaseFLFD if the duplex mode is known. However, management applications should be prepared to receive this MAU type value from older agent implementations.")
_Dot3MauType10Broad36_ObjectIdentity = ObjectIdentity
dot3MauType10Broad36 = _Dot3MauType10Broad36_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 9)
)
if mibBuilder.loadTexts:
    dot3MauType10Broad36.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10Broad36.setReference("[IEEE802.3], Section 11")
if mibBuilder.loadTexts:
    dot3MauType10Broad36.setDescription("broadband DTE MAU. Note that 10BROAD36 MAUs can be attached to interfaces but not to repeaters.")
_Dot3MauType10BaseTHD_ObjectIdentity = ObjectIdentity
dot3MauType10BaseTHD = _Dot3MauType10BaseTHD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 10)
)
if mibBuilder.loadTexts:
    dot3MauType10BaseTHD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10BaseTHD.setReference("[IEEE802.3], Section 14")
if mibBuilder.loadTexts:
    dot3MauType10BaseTHD.setDescription("UTP MAU, half duplex mode")
_Dot3MauType10BaseTFD_ObjectIdentity = ObjectIdentity
dot3MauType10BaseTFD = _Dot3MauType10BaseTFD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 11)
)
if mibBuilder.loadTexts:
    dot3MauType10BaseTFD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10BaseTFD.setReference("[IEEE802.3], Section 14")
if mibBuilder.loadTexts:
    dot3MauType10BaseTFD.setDescription("UTP MAU, full duplex mode")
_Dot3MauType10BaseFLHD_ObjectIdentity = ObjectIdentity
dot3MauType10BaseFLHD = _Dot3MauType10BaseFLHD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 12)
)
if mibBuilder.loadTexts:
    dot3MauType10BaseFLHD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10BaseFLHD.setReference("[IEEE802.3], Section 18")
if mibBuilder.loadTexts:
    dot3MauType10BaseFLHD.setDescription("async fiber MAU, half duplex mode")
_Dot3MauType10BaseFLFD_ObjectIdentity = ObjectIdentity
dot3MauType10BaseFLFD = _Dot3MauType10BaseFLFD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 13)
)
if mibBuilder.loadTexts:
    dot3MauType10BaseFLFD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10BaseFLFD.setReference("[IEEE802.3], Section 18")
if mibBuilder.loadTexts:
    dot3MauType10BaseFLFD.setDescription("async fiber MAU, full duplex mode")
_Dot3MauType100BaseT4_ObjectIdentity = ObjectIdentity
dot3MauType100BaseT4 = _Dot3MauType100BaseT4_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 14)
)
if mibBuilder.loadTexts:
    dot3MauType100BaseT4.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType100BaseT4.setReference("[IEEE802.3], Section 23")
if mibBuilder.loadTexts:
    dot3MauType100BaseT4.setDescription("4 pair category 3 UTP")
_Dot3MauType100BaseTXHD_ObjectIdentity = ObjectIdentity
dot3MauType100BaseTXHD = _Dot3MauType100BaseTXHD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 15)
)
if mibBuilder.loadTexts:
    dot3MauType100BaseTXHD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType100BaseTXHD.setReference("[IEEE802.3], Section 25")
if mibBuilder.loadTexts:
    dot3MauType100BaseTXHD.setDescription("2 pair category 5 UTP, half duplex mode")
_Dot3MauType100BaseTXFD_ObjectIdentity = ObjectIdentity
dot3MauType100BaseTXFD = _Dot3MauType100BaseTXFD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 16)
)
if mibBuilder.loadTexts:
    dot3MauType100BaseTXFD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType100BaseTXFD.setReference("[IEEE802.3], Section 25")
if mibBuilder.loadTexts:
    dot3MauType100BaseTXFD.setDescription("2 pair category 5 UTP, full duplex mode")
_Dot3MauType100BaseFXHD_ObjectIdentity = ObjectIdentity
dot3MauType100BaseFXHD = _Dot3MauType100BaseFXHD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 17)
)
if mibBuilder.loadTexts:
    dot3MauType100BaseFXHD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType100BaseFXHD.setReference("[IEEE802.3], Section 26")
if mibBuilder.loadTexts:
    dot3MauType100BaseFXHD.setDescription("X fiber over PMT, half duplex mode")
_Dot3MauType100BaseFXFD_ObjectIdentity = ObjectIdentity
dot3MauType100BaseFXFD = _Dot3MauType100BaseFXFD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 18)
)
if mibBuilder.loadTexts:
    dot3MauType100BaseFXFD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType100BaseFXFD.setReference("[IEEE802.3], Section 26")
if mibBuilder.loadTexts:
    dot3MauType100BaseFXFD.setDescription("X fiber over PMT, full duplex mode")
_Dot3MauType100BaseT2HD_ObjectIdentity = ObjectIdentity
dot3MauType100BaseT2HD = _Dot3MauType100BaseT2HD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 19)
)
if mibBuilder.loadTexts:
    dot3MauType100BaseT2HD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType100BaseT2HD.setReference("[IEEE802.3], Section 32")
if mibBuilder.loadTexts:
    dot3MauType100BaseT2HD.setDescription("2 pair category 3 UTP, half duplex mode")
_Dot3MauType100BaseT2FD_ObjectIdentity = ObjectIdentity
dot3MauType100BaseT2FD = _Dot3MauType100BaseT2FD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 20)
)
if mibBuilder.loadTexts:
    dot3MauType100BaseT2FD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType100BaseT2FD.setReference("[IEEE802.3], Section 32")
if mibBuilder.loadTexts:
    dot3MauType100BaseT2FD.setDescription("2 pair category 3 UTP, full duplex mode")
_Dot3MauType1000BaseXHD_ObjectIdentity = ObjectIdentity
dot3MauType1000BaseXHD = _Dot3MauType1000BaseXHD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 21)
)
if mibBuilder.loadTexts:
    dot3MauType1000BaseXHD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType1000BaseXHD.setReference("[IEEE802.3], Section 36")
if mibBuilder.loadTexts:
    dot3MauType1000BaseXHD.setDescription("PCS/PMA, unknown PMD, half duplex mode")
_Dot3MauType1000BaseXFD_ObjectIdentity = ObjectIdentity
dot3MauType1000BaseXFD = _Dot3MauType1000BaseXFD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 22)
)
if mibBuilder.loadTexts:
    dot3MauType1000BaseXFD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType1000BaseXFD.setReference("[IEEE802.3], Section 36")
if mibBuilder.loadTexts:
    dot3MauType1000BaseXFD.setDescription("PCS/PMA, unknown PMD, full duplex mode")
_Dot3MauType1000BaseLXHD_ObjectIdentity = ObjectIdentity
dot3MauType1000BaseLXHD = _Dot3MauType1000BaseLXHD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 23)
)
if mibBuilder.loadTexts:
    dot3MauType1000BaseLXHD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType1000BaseLXHD.setReference("[IEEE802.3], Section 38")
if mibBuilder.loadTexts:
    dot3MauType1000BaseLXHD.setDescription("Fiber over long-wavelength laser, half duplex mode")
_Dot3MauType1000BaseLXFD_ObjectIdentity = ObjectIdentity
dot3MauType1000BaseLXFD = _Dot3MauType1000BaseLXFD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 24)
)
if mibBuilder.loadTexts:
    dot3MauType1000BaseLXFD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType1000BaseLXFD.setReference("[IEEE802.3], Section 38")
if mibBuilder.loadTexts:
    dot3MauType1000BaseLXFD.setDescription("Fiber over long-wavelength laser, full duplex mode")
_Dot3MauType1000BaseSXHD_ObjectIdentity = ObjectIdentity
dot3MauType1000BaseSXHD = _Dot3MauType1000BaseSXHD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 25)
)
if mibBuilder.loadTexts:
    dot3MauType1000BaseSXHD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType1000BaseSXHD.setReference("[IEEE802.3], Section 38")
if mibBuilder.loadTexts:
    dot3MauType1000BaseSXHD.setDescription("Fiber over short-wavelength laser, half duplex mode")
_Dot3MauType1000BaseSXFD_ObjectIdentity = ObjectIdentity
dot3MauType1000BaseSXFD = _Dot3MauType1000BaseSXFD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 26)
)
if mibBuilder.loadTexts:
    dot3MauType1000BaseSXFD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType1000BaseSXFD.setReference("[IEEE802.3], Section 38")
if mibBuilder.loadTexts:
    dot3MauType1000BaseSXFD.setDescription("Fiber over short-wavelength laser, full duplex mode")
_Dot3MauType1000BaseCXHD_ObjectIdentity = ObjectIdentity
dot3MauType1000BaseCXHD = _Dot3MauType1000BaseCXHD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 27)
)
if mibBuilder.loadTexts:
    dot3MauType1000BaseCXHD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType1000BaseCXHD.setReference("[IEEE802.3], Section 39")
if mibBuilder.loadTexts:
    dot3MauType1000BaseCXHD.setDescription("Copper over 150-Ohm balanced cable, half duplex mode")
_Dot3MauType1000BaseCXFD_ObjectIdentity = ObjectIdentity
dot3MauType1000BaseCXFD = _Dot3MauType1000BaseCXFD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 28)
)
if mibBuilder.loadTexts:
    dot3MauType1000BaseCXFD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType1000BaseCXFD.setReference("[IEEE802.3], Section 39")
if mibBuilder.loadTexts:
    dot3MauType1000BaseCXFD.setDescription("Copper over 150-Ohm balanced cable, full duplex mode")
_Dot3MauType1000BaseTHD_ObjectIdentity = ObjectIdentity
dot3MauType1000BaseTHD = _Dot3MauType1000BaseTHD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 29)
)
if mibBuilder.loadTexts:
    dot3MauType1000BaseTHD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType1000BaseTHD.setReference("[IEEE802.3], Section 40")
if mibBuilder.loadTexts:
    dot3MauType1000BaseTHD.setDescription("Four-pair Category 5 UTP, half duplex mode")
_Dot3MauType1000BaseTFD_ObjectIdentity = ObjectIdentity
dot3MauType1000BaseTFD = _Dot3MauType1000BaseTFD_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 30)
)
if mibBuilder.loadTexts:
    dot3MauType1000BaseTFD.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType1000BaseTFD.setReference("[IEEE802.3], Section 40")
if mibBuilder.loadTexts:
    dot3MauType1000BaseTFD.setDescription("Four-pair Category 5 UTP, full duplex mode")
_Dot3MauType10GigBaseX_ObjectIdentity = ObjectIdentity
dot3MauType10GigBaseX = _Dot3MauType10GigBaseX_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 31)
)
if mibBuilder.loadTexts:
    dot3MauType10GigBaseX.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseX.setReference("[IEEE802.3], Section 48")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseX.setDescription("X PCS/PMA, unknown PMD.")
_Dot3MauType10GigBaseLX4_ObjectIdentity = ObjectIdentity
dot3MauType10GigBaseLX4 = _Dot3MauType10GigBaseLX4_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 32)
)
if mibBuilder.loadTexts:
    dot3MauType10GigBaseLX4.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseLX4.setReference("[IEEE802.3], Section 53")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseLX4.setDescription("X fiber over WWDM optics")
_Dot3MauType10GigBaseR_ObjectIdentity = ObjectIdentity
dot3MauType10GigBaseR = _Dot3MauType10GigBaseR_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 33)
)
if mibBuilder.loadTexts:
    dot3MauType10GigBaseR.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseR.setReference("[IEEE802.3], Section 49")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseR.setDescription("R PCS/PMA, unknown PMD.")
_Dot3MauType10GigBaseER_ObjectIdentity = ObjectIdentity
dot3MauType10GigBaseER = _Dot3MauType10GigBaseER_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 34)
)
if mibBuilder.loadTexts:
    dot3MauType10GigBaseER.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseER.setReference("[IEEE802.3], Section 52")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseER.setDescription("R fiber over 1550 nm optics")
_Dot3MauType10GigBaseLR_ObjectIdentity = ObjectIdentity
dot3MauType10GigBaseLR = _Dot3MauType10GigBaseLR_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 35)
)
if mibBuilder.loadTexts:
    dot3MauType10GigBaseLR.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseLR.setReference("[IEEE802.3], Section 52")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseLR.setDescription("R fiber over 1310 nm optics")
_Dot3MauType10GigBaseSR_ObjectIdentity = ObjectIdentity
dot3MauType10GigBaseSR = _Dot3MauType10GigBaseSR_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 36)
)
if mibBuilder.loadTexts:
    dot3MauType10GigBaseSR.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseSR.setReference("[IEEE802.3], Section 52")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseSR.setDescription("R fiber over 850 nm optics")
_Dot3MauType10GigBaseW_ObjectIdentity = ObjectIdentity
dot3MauType10GigBaseW = _Dot3MauType10GigBaseW_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 37)
)
if mibBuilder.loadTexts:
    dot3MauType10GigBaseW.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseW.setReference("[IEEE802.3], Section 49 and 50")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseW.setDescription("W PCS/PMA, unknown PMD.")
_Dot3MauType10GigBaseEW_ObjectIdentity = ObjectIdentity
dot3MauType10GigBaseEW = _Dot3MauType10GigBaseEW_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 38)
)
if mibBuilder.loadTexts:
    dot3MauType10GigBaseEW.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseEW.setReference("[IEEE802.3], Section 52")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseEW.setDescription("W fiber over 1550 nm optics")
_Dot3MauType10GigBaseLW_ObjectIdentity = ObjectIdentity
dot3MauType10GigBaseLW = _Dot3MauType10GigBaseLW_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 39)
)
if mibBuilder.loadTexts:
    dot3MauType10GigBaseLW.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseLW.setReference("[IEEE802.3], Section 52")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseLW.setDescription("W fiber over 1310 nm optics")
_Dot3MauType10GigBaseSW_ObjectIdentity = ObjectIdentity
dot3MauType10GigBaseSW = _Dot3MauType10GigBaseSW_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 40)
)
if mibBuilder.loadTexts:
    dot3MauType10GigBaseSW.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseSW.setReference("[IEEE802.3], Section 52")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseSW.setDescription("W fiber over 850 nm optics")
_Dot3MauType10GigBaseCX4_ObjectIdentity = ObjectIdentity
dot3MauType10GigBaseCX4 = _Dot3MauType10GigBaseCX4_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 41)
)
if mibBuilder.loadTexts:
    dot3MauType10GigBaseCX4.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseCX4.setReference("[IEEE802.3], Section 54")
if mibBuilder.loadTexts:
    dot3MauType10GigBaseCX4.setDescription("X copper over 8 pair 100-Ohm balanced cable")
_Dot3MauType2BaseTL_ObjectIdentity = ObjectIdentity
dot3MauType2BaseTL = _Dot3MauType2BaseTL_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 42)
)
if mibBuilder.loadTexts:
    dot3MauType2BaseTL.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType2BaseTL.setReference("[IEEE802.3], Sections 61 and 63")
if mibBuilder.loadTexts:
    dot3MauType2BaseTL.setDescription("Voice grade UTP copper, up to 2700m, optional PAF")
_Dot3MauType10PassTS_ObjectIdentity = ObjectIdentity
dot3MauType10PassTS = _Dot3MauType10PassTS_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 43)
)
if mibBuilder.loadTexts:
    dot3MauType10PassTS.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10PassTS.setReference("[IEEE802.3], Sections 61 and 62")
if mibBuilder.loadTexts:
    dot3MauType10PassTS.setDescription("Voice grade UTP copper, up to 750m, optional PAF")
_Dot3MauType100BaseBX10D_ObjectIdentity = ObjectIdentity
dot3MauType100BaseBX10D = _Dot3MauType100BaseBX10D_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 44)
)
if mibBuilder.loadTexts:
    dot3MauType100BaseBX10D.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType100BaseBX10D.setReference("[IEEE802.3], Section 58")
if mibBuilder.loadTexts:
    dot3MauType100BaseBX10D.setDescription("One single-mode fiber OLT, long wavelength, 10km")
_Dot3MauType100BaseBX10U_ObjectIdentity = ObjectIdentity
dot3MauType100BaseBX10U = _Dot3MauType100BaseBX10U_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 45)
)
if mibBuilder.loadTexts:
    dot3MauType100BaseBX10U.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType100BaseBX10U.setReference("[IEEE802.3], Section 58")
if mibBuilder.loadTexts:
    dot3MauType100BaseBX10U.setDescription("One single-mode fiber ONU, long wavelength, 10km")
_Dot3MauType100BaseLX10_ObjectIdentity = ObjectIdentity
dot3MauType100BaseLX10 = _Dot3MauType100BaseLX10_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 46)
)
if mibBuilder.loadTexts:
    dot3MauType100BaseLX10.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType100BaseLX10.setReference("[IEEE802.3], Section 58")
if mibBuilder.loadTexts:
    dot3MauType100BaseLX10.setDescription("Two single-mode fibers, long wavelength, 10km")
_Dot3MauType1000BaseBX10D_ObjectIdentity = ObjectIdentity
dot3MauType1000BaseBX10D = _Dot3MauType1000BaseBX10D_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 47)
)
if mibBuilder.loadTexts:
    dot3MauType1000BaseBX10D.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType1000BaseBX10D.setReference("[IEEE802.3], Section 59")
if mibBuilder.loadTexts:
    dot3MauType1000BaseBX10D.setDescription("One single-mode fiber OLT, long wavelength, 10km")
_Dot3MauType1000BaseBX10U_ObjectIdentity = ObjectIdentity
dot3MauType1000BaseBX10U = _Dot3MauType1000BaseBX10U_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 48)
)
if mibBuilder.loadTexts:
    dot3MauType1000BaseBX10U.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType1000BaseBX10U.setReference("[IEEE802.3], Section 59")
if mibBuilder.loadTexts:
    dot3MauType1000BaseBX10U.setDescription("One single-mode fiber ONU, long wavelength, 10km")
_Dot3MauType1000BaseLX10_ObjectIdentity = ObjectIdentity
dot3MauType1000BaseLX10 = _Dot3MauType1000BaseLX10_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 49)
)
if mibBuilder.loadTexts:
    dot3MauType1000BaseLX10.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType1000BaseLX10.setReference("[IEEE802.3], Section 59")
if mibBuilder.loadTexts:
    dot3MauType1000BaseLX10.setDescription("Two sigle-mode fiber, long wavelength, 10km")
_Dot3MauType1000BasePX10D_ObjectIdentity = ObjectIdentity
dot3MauType1000BasePX10D = _Dot3MauType1000BasePX10D_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 50)
)
if mibBuilder.loadTexts:
    dot3MauType1000BasePX10D.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType1000BasePX10D.setReference("[IEEE802.3], Section 60")
if mibBuilder.loadTexts:
    dot3MauType1000BasePX10D.setDescription("One single-mode fiber EPON OLT, 10km")
_Dot3MauType1000BasePX10U_ObjectIdentity = ObjectIdentity
dot3MauType1000BasePX10U = _Dot3MauType1000BasePX10U_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 51)
)
if mibBuilder.loadTexts:
    dot3MauType1000BasePX10U.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType1000BasePX10U.setReference("[IEEE802.3], Section 60")
if mibBuilder.loadTexts:
    dot3MauType1000BasePX10U.setDescription("One single-mode fiber EPON ONU, 10km")
_Dot3MauType1000BasePX20D_ObjectIdentity = ObjectIdentity
dot3MauType1000BasePX20D = _Dot3MauType1000BasePX20D_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 52)
)
if mibBuilder.loadTexts:
    dot3MauType1000BasePX20D.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType1000BasePX20D.setReference("[IEEE802.3], Section 60")
if mibBuilder.loadTexts:
    dot3MauType1000BasePX20D.setDescription("One single-mode fiber EPON OLT, 20km")
_Dot3MauType1000BasePX20U_ObjectIdentity = ObjectIdentity
dot3MauType1000BasePX20U = _Dot3MauType1000BasePX20U_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 53)
)
if mibBuilder.loadTexts:
    dot3MauType1000BasePX20U.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType1000BasePX20U.setReference("[IEEE802.3], Section 60")
if mibBuilder.loadTexts:
    dot3MauType1000BasePX20U.setDescription("One single-mode fiber EPON ONU, 20km")
_Dot3MauType10GbaseT_ObjectIdentity = ObjectIdentity
dot3MauType10GbaseT = _Dot3MauType10GbaseT_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 54)
)
if mibBuilder.loadTexts:
    dot3MauType10GbaseT.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GbaseT.setReference("IEEE Std 802.3, Clause 55")
if mibBuilder.loadTexts:
    dot3MauType10GbaseT.setDescription("Four-pair Category 6A or better, full duplex mode only")
_Dot3MauType10GbaseLRM_ObjectIdentity = ObjectIdentity
dot3MauType10GbaseLRM = _Dot3MauType10GbaseLRM_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 55)
)
if mibBuilder.loadTexts:
    dot3MauType10GbaseLRM.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GbaseLRM.setReference("IEEE Std 802.3, Clause 68")
if mibBuilder.loadTexts:
    dot3MauType10GbaseLRM.setDescription("R multimode fiber over 1310 nm optics")
_Dot3MauType1000baseKX_ObjectIdentity = ObjectIdentity
dot3MauType1000baseKX = _Dot3MauType1000baseKX_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 56)
)
if mibBuilder.loadTexts:
    dot3MauType1000baseKX.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType1000baseKX.setReference("IEEE Std 802.3, Clause 70")
if mibBuilder.loadTexts:
    dot3MauType1000baseKX.setDescription("X backplane, full duplex mode only")
_Dot3MauType10GbaseKX4_ObjectIdentity = ObjectIdentity
dot3MauType10GbaseKX4 = _Dot3MauType10GbaseKX4_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 57)
)
if mibBuilder.loadTexts:
    dot3MauType10GbaseKX4.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GbaseKX4.setReference("IEEE Std 802.3, Clause 71")
if mibBuilder.loadTexts:
    dot3MauType10GbaseKX4.setDescription("4 lane X backplane, full duplex mode only")
_Dot3MauType10GbaseKR_ObjectIdentity = ObjectIdentity
dot3MauType10GbaseKR = _Dot3MauType10GbaseKR_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 58)
)
if mibBuilder.loadTexts:
    dot3MauType10GbaseKR.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GbaseKR.setReference("IEEE Std 802.3, Clause 72")
if mibBuilder.loadTexts:
    dot3MauType10GbaseKR.setDescription("R backplane, full duplex mode only")
_Dot3MauType10G1GbasePRXD1_ObjectIdentity = ObjectIdentity
dot3MauType10G1GbasePRXD1 = _Dot3MauType10G1GbasePRXD1_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 59)
)
if mibBuilder.loadTexts:
    dot3MauType10G1GbasePRXD1.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10G1GbasePRXD1.setReference("IEEE Std 802.3, Clause 75")
if mibBuilder.loadTexts:
    dot3MauType10G1GbasePRXD1.setDescription("One single-mode fiber asymmetric-rate EPON OLT, supporting low power budget (PRX10)")
_Dot3MauType10G1GbasePRXD2_ObjectIdentity = ObjectIdentity
dot3MauType10G1GbasePRXD2 = _Dot3MauType10G1GbasePRXD2_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 60)
)
if mibBuilder.loadTexts:
    dot3MauType10G1GbasePRXD2.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10G1GbasePRXD2.setReference("IEEE Std 802.3, Clause 75")
if mibBuilder.loadTexts:
    dot3MauType10G1GbasePRXD2.setDescription("One single-mode fiber asymmetric-rate EPON OLT, supporting medium power budget (PRX20)")
_Dot3MauType10G1GbasePRXD3_ObjectIdentity = ObjectIdentity
dot3MauType10G1GbasePRXD3 = _Dot3MauType10G1GbasePRXD3_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 61)
)
if mibBuilder.loadTexts:
    dot3MauType10G1GbasePRXD3.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10G1GbasePRXD3.setReference("IEEE Std 802.3, Clause 75")
if mibBuilder.loadTexts:
    dot3MauType10G1GbasePRXD3.setDescription("One single-mode fiber asymmetric-rate EPON OLT, supporting high power budget (PRX30)")
_Dot3MauType10G1GbasePRXU1_ObjectIdentity = ObjectIdentity
dot3MauType10G1GbasePRXU1 = _Dot3MauType10G1GbasePRXU1_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 62)
)
if mibBuilder.loadTexts:
    dot3MauType10G1GbasePRXU1.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10G1GbasePRXU1.setReference("IEEE Std 802.3, Clause 75")
if mibBuilder.loadTexts:
    dot3MauType10G1GbasePRXU1.setDescription("One single-mode fiber asymmetric-rate EPON ONU, supporting low power budget (PRX10)")
_Dot3MauType10G1GbasePRXU2_ObjectIdentity = ObjectIdentity
dot3MauType10G1GbasePRXU2 = _Dot3MauType10G1GbasePRXU2_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 63)
)
if mibBuilder.loadTexts:
    dot3MauType10G1GbasePRXU2.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10G1GbasePRXU2.setReference("IEEE Std 802.3, Clause 75")
if mibBuilder.loadTexts:
    dot3MauType10G1GbasePRXU2.setDescription("One single-mode fiber asymmetric-rate EPON ONU, supporting medium power budget (PRX20)")
_Dot3MauType10G1GbasePRXU3_ObjectIdentity = ObjectIdentity
dot3MauType10G1GbasePRXU3 = _Dot3MauType10G1GbasePRXU3_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 64)
)
if mibBuilder.loadTexts:
    dot3MauType10G1GbasePRXU3.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10G1GbasePRXU3.setReference("IEEE Std 802.3, Clause 75")
if mibBuilder.loadTexts:
    dot3MauType10G1GbasePRXU3.setDescription("One single-mode fiber asymmetric-rate EPON ONU, supporting high power budget (PRX30)")
_Dot3MauType10GbasePRD1_ObjectIdentity = ObjectIdentity
dot3MauType10GbasePRD1 = _Dot3MauType10GbasePRD1_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 65)
)
if mibBuilder.loadTexts:
    dot3MauType10GbasePRD1.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GbasePRD1.setReference("IEEE Std 802.3, Clause 75")
if mibBuilder.loadTexts:
    dot3MauType10GbasePRD1.setDescription("One single-mode fiber symmetric-rate EPON OLT, supporting low power budget (PR10)")
_Dot3MauType10GbasePRD2_ObjectIdentity = ObjectIdentity
dot3MauType10GbasePRD2 = _Dot3MauType10GbasePRD2_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 66)
)
if mibBuilder.loadTexts:
    dot3MauType10GbasePRD2.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GbasePRD2.setReference("IEEE Std 802.3, Clause 75")
if mibBuilder.loadTexts:
    dot3MauType10GbasePRD2.setDescription("One single-mode fiber symmetric-rate EPON OLT, supporting medium power budget (PR20)")
_Dot3MauType10GbasePRD3_ObjectIdentity = ObjectIdentity
dot3MauType10GbasePRD3 = _Dot3MauType10GbasePRD3_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 67)
)
if mibBuilder.loadTexts:
    dot3MauType10GbasePRD3.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GbasePRD3.setReference("IEEE Std 802.3, Clause 75")
if mibBuilder.loadTexts:
    dot3MauType10GbasePRD3.setDescription("One single-mode fiber symmetric-rate EPON OLT, supporting high power budget (PR30)")
_Dot3MauType10GbasePRU1_ObjectIdentity = ObjectIdentity
dot3MauType10GbasePRU1 = _Dot3MauType10GbasePRU1_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 68)
)
if mibBuilder.loadTexts:
    dot3MauType10GbasePRU1.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GbasePRU1.setReference("IEEE Std 802.3, Clause 75")
if mibBuilder.loadTexts:
    dot3MauType10GbasePRU1.setDescription("One single-mode fiber symmetric-rate EPON ONU, supporting low and medium power budget (PR10 and PR20)")
_Dot3MauType10GbasePRU3_ObjectIdentity = ObjectIdentity
dot3MauType10GbasePRU3 = _Dot3MauType10GbasePRU3_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 4, 69)
)
if mibBuilder.loadTexts:
    dot3MauType10GbasePRU3.setStatus("current")
if mibBuilder.loadTexts:
    dot3MauType10GbasePRU3.setReference("IEEE Std 802.3, Clause 75")
if mibBuilder.loadTexts:
    dot3MauType10GbasePRU3.setDescription("One single-mode fiber symmetric-rate EPON ONU, supporting high power budget (PR30)")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "IANA-MAU-MIB",
    **{"IANAifMauTypeListBits": IANAifMauTypeListBits,
       "IANAifMauMediaAvailable": IANAifMauMediaAvailable,
       "IANAifMauAutoNegCapBits": IANAifMauAutoNegCapBits,
       "IANAifJackType": IANAifJackType,
       "dot3MauType": dot3MauType,
       "dot3MauTypeAUI": dot3MauTypeAUI,
       "dot3MauType10Base5": dot3MauType10Base5,
       "dot3MauTypeFoirl": dot3MauTypeFoirl,
       "dot3MauType10Base2": dot3MauType10Base2,
       "dot3MauType10BaseT": dot3MauType10BaseT,
       "dot3MauType10BaseFP": dot3MauType10BaseFP,
       "dot3MauType10BaseFB": dot3MauType10BaseFB,
       "dot3MauType10BaseFL": dot3MauType10BaseFL,
       "dot3MauType10Broad36": dot3MauType10Broad36,
       "dot3MauType10BaseTHD": dot3MauType10BaseTHD,
       "dot3MauType10BaseTFD": dot3MauType10BaseTFD,
       "dot3MauType10BaseFLHD": dot3MauType10BaseFLHD,
       "dot3MauType10BaseFLFD": dot3MauType10BaseFLFD,
       "dot3MauType100BaseT4": dot3MauType100BaseT4,
       "dot3MauType100BaseTXHD": dot3MauType100BaseTXHD,
       "dot3MauType100BaseTXFD": dot3MauType100BaseTXFD,
       "dot3MauType100BaseFXHD": dot3MauType100BaseFXHD,
       "dot3MauType100BaseFXFD": dot3MauType100BaseFXFD,
       "dot3MauType100BaseT2HD": dot3MauType100BaseT2HD,
       "dot3MauType100BaseT2FD": dot3MauType100BaseT2FD,
       "dot3MauType1000BaseXHD": dot3MauType1000BaseXHD,
       "dot3MauType1000BaseXFD": dot3MauType1000BaseXFD,
       "dot3MauType1000BaseLXHD": dot3MauType1000BaseLXHD,
       "dot3MauType1000BaseLXFD": dot3MauType1000BaseLXFD,
       "dot3MauType1000BaseSXHD": dot3MauType1000BaseSXHD,
       "dot3MauType1000BaseSXFD": dot3MauType1000BaseSXFD,
       "dot3MauType1000BaseCXHD": dot3MauType1000BaseCXHD,
       "dot3MauType1000BaseCXFD": dot3MauType1000BaseCXFD,
       "dot3MauType1000BaseTHD": dot3MauType1000BaseTHD,
       "dot3MauType1000BaseTFD": dot3MauType1000BaseTFD,
       "dot3MauType10GigBaseX": dot3MauType10GigBaseX,
       "dot3MauType10GigBaseLX4": dot3MauType10GigBaseLX4,
       "dot3MauType10GigBaseR": dot3MauType10GigBaseR,
       "dot3MauType10GigBaseER": dot3MauType10GigBaseER,
       "dot3MauType10GigBaseLR": dot3MauType10GigBaseLR,
       "dot3MauType10GigBaseSR": dot3MauType10GigBaseSR,
       "dot3MauType10GigBaseW": dot3MauType10GigBaseW,
       "dot3MauType10GigBaseEW": dot3MauType10GigBaseEW,
       "dot3MauType10GigBaseLW": dot3MauType10GigBaseLW,
       "dot3MauType10GigBaseSW": dot3MauType10GigBaseSW,
       "dot3MauType10GigBaseCX4": dot3MauType10GigBaseCX4,
       "dot3MauType2BaseTL": dot3MauType2BaseTL,
       "dot3MauType10PassTS": dot3MauType10PassTS,
       "dot3MauType100BaseBX10D": dot3MauType100BaseBX10D,
       "dot3MauType100BaseBX10U": dot3MauType100BaseBX10U,
       "dot3MauType100BaseLX10": dot3MauType100BaseLX10,
       "dot3MauType1000BaseBX10D": dot3MauType1000BaseBX10D,
       "dot3MauType1000BaseBX10U": dot3MauType1000BaseBX10U,
       "dot3MauType1000BaseLX10": dot3MauType1000BaseLX10,
       "dot3MauType1000BasePX10D": dot3MauType1000BasePX10D,
       "dot3MauType1000BasePX10U": dot3MauType1000BasePX10U,
       "dot3MauType1000BasePX20D": dot3MauType1000BasePX20D,
       "dot3MauType1000BasePX20U": dot3MauType1000BasePX20U,
       "dot3MauType10GbaseT": dot3MauType10GbaseT,
       "dot3MauType10GbaseLRM": dot3MauType10GbaseLRM,
       "dot3MauType1000baseKX": dot3MauType1000baseKX,
       "dot3MauType10GbaseKX4": dot3MauType10GbaseKX4,
       "dot3MauType10GbaseKR": dot3MauType10GbaseKR,
       "dot3MauType10G1GbasePRXD1": dot3MauType10G1GbasePRXD1,
       "dot3MauType10G1GbasePRXD2": dot3MauType10G1GbasePRXD2,
       "dot3MauType10G1GbasePRXD3": dot3MauType10G1GbasePRXD3,
       "dot3MauType10G1GbasePRXU1": dot3MauType10G1GbasePRXU1,
       "dot3MauType10G1GbasePRXU2": dot3MauType10G1GbasePRXU2,
       "dot3MauType10G1GbasePRXU3": dot3MauType10G1GbasePRXU3,
       "dot3MauType10GbasePRD1": dot3MauType10GbasePRD1,
       "dot3MauType10GbasePRD2": dot3MauType10GbasePRD2,
       "dot3MauType10GbasePRD3": dot3MauType10GbasePRD3,
       "dot3MauType10GbasePRU1": dot3MauType10GbasePRU1,
       "dot3MauType10GbasePRU3": dot3MauType10GbasePRU3,
       "ianaMauMIB": ianaMauMIB}
)
