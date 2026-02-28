# SNMP MIB module (IEEE8021-SECY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\IEEE8021-SECY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:02:31 2026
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
 ifCounterDiscontinuityGroup) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifCounterDiscontinuityGroup")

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

ieee8021SecyMIB = ModuleIdentity(
    (1, 0, 8802, 1, 1, 3)
)
if mibBuilder.loadTexts:
    ieee8021SecyMIB.setRevisions(
        ("2017-12-07 18:16",
         "2016-05-10 20:49",
         "2006-01-10 00:00")
    )
if mibBuilder.loadTexts:
    ieee8021SecyMIB.setLastUpdated("201712071816Z")
if mibBuilder.loadTexts:
    ieee8021SecyMIB.setOrganization("IEEE 802.1 Working Group")
if mibBuilder.loadTexts:
    ieee8021SecyMIB.setContactInfo("WG-URL: http://www.ieee802.org/1 WG-EMail: stds-802-1-L@ieee.org Contact: IEEE 802.1 Working Group Chair Postal: C/O IEEE 802.1 Working Group IEEE Standards Association 445 Hoes Lane P.O. Box 1331 Piscataway NJ 08855-1331 USA E-mail: STDS-802-1-L@IEEE.ORG")
if mibBuilder.loadTexts:
    ieee8021SecyMIB.setDescription("The MAC security entity (SecY) MIB module. A SecY is a protocol shim providing MAC Security (MACsec) in an interface stack. Each SecY transmits MACsec protected frames on one or more Secure Channels (SCs) to each of the other SecYs attached to the same LAN and participating in the same Secure Connectivity Association (CA). The CA is a security relationship, that is established and maintained by key agreement protocols and supported by MACsec to provide full connectivity between its participants. Each SC provides unidirectional point to multipoint connectivity from one participant to all the others and is supported by a succession of similarly point to multipoint Secure Associations (SAs). The Secure Association Key (SAK) used to protect frames is changed as an SA is replaced by its (overlapping) successor so fresh keys can be used without disrupting a long lived SC and CA. Two different upper interfaces, a Controlled Port (for frames protected by MACsec, providing an instance of the secure MAC service) and an Uncontrolled Port (for frames not requiring protection, like the key agreement frames used to establish the CA and distribute keys) are associated with a SecY shim. For each instance of a SecY two ifTable rows (one for each interface) run on top of an ifTable row representing the 'Common Port' interface, such as a row with ifType ='ethernetCsmacd(6)'. ___________________________________________________________________ | | | | Controlled Port Interface | Uncontrolled Port Interface | | (ifEntry = j,ifType = | (ifEntry = k, ifType = | | macSecControlledIF(231)) | macSecUncontrolledIF(232)) | |________________________________________________________________| | | | Physical Interface | | (ifEntry = i) | | (ifType = ethernetCsmacd(6)) | |________________________________________________________________| Example MACsec Interface Stack. i, j, k are ifIndexes each indicating a row in the ifTable. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class SecySCI(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(8, 8),
    )
    fixed_length = 8

    if mibBuilder.loadTexts:
        description = "Textual convention for a Secure Channel Identifier (SCI). Each SC is identified by an SCI comprising a 48-bit MAC Address, allocated to the transmitting system and a 16-bit Port Identifier."
    if mibBuilder.loadTexts:
        reference = "IEEE 802.1AE Clause 7.1.2 and figure 7.7"


class SecyAN(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3),
    )

    if mibBuilder.loadTexts:
        description = "Textual convention for an Association Number (AN). Each SC is comprised of a succession of SAs, each with a different SAK, identified by a Secure Association Identifier (SAI) comprising an SCI concatenated with a two-bit AN. The SAI is unique for SAs used by SecYs participating in a given CA at any instant."
    if mibBuilder.loadTexts:
        reference = "IEEE 802.1AE Clause 7.1.3, Figure 7.7"


# MIB Managed Objects in the order of their OIDs

_SecyMIBNotifications_ObjectIdentity = ObjectIdentity
secyMIBNotifications = _SecyMIBNotifications_ObjectIdentity(
    (1, 0, 8802, 1, 1, 3, 0)
)
_SecyMIBObjects_ObjectIdentity = ObjectIdentity
secyMIBObjects = _SecyMIBObjects_ObjectIdentity(
    (1, 0, 8802, 1, 1, 3, 1)
)
_SecyMgmtMIBObjects_ObjectIdentity = ObjectIdentity
secyMgmtMIBObjects = _SecyMgmtMIBObjects_ObjectIdentity(
    (1, 0, 8802, 1, 1, 3, 1, 1)
)
_SecyIfTable_Object = MibTable
secyIfTable = _SecyIfTable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1)
)
if mibBuilder.loadTexts:
    secyIfTable.setStatus("current")
if mibBuilder.loadTexts:
    secyIfTable.setReference("IEEE 802.1AE Clause 10.7, Table 13-1")
if mibBuilder.loadTexts:
    secyIfTable.setDescription("A table with an entry for each service interface in this system with MAC Security capability, i.e. for each SecY. The configured value of writable objects in each table entry shall be stored in persistent memory and remain unchanged across a re-initialization of the system's management entity.")
_SecyIfEntry_Object = MibTableRow
secyIfEntry = _SecyIfEntry_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1, 1)
)
secyIfEntry.setIndexNames(
    (0, "IEEE8021-SECY-MIB", "secyIfInterfaceIndex"),
)
if mibBuilder.loadTexts:
    secyIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    secyIfEntry.setDescription("A table entry with service information for a particular SecY.")
_SecyIfInterfaceIndex_Type = InterfaceIndex
_SecyIfInterfaceIndex_Object = MibTableColumn
secyIfInterfaceIndex = _SecyIfInterfaceIndex_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1, 1, 1),
    _SecyIfInterfaceIndex_Type()
)
secyIfInterfaceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    secyIfInterfaceIndex.setStatus("current")
if mibBuilder.loadTexts:
    secyIfInterfaceIndex.setReference("IEEE 802.1AE Clause 10.1")
if mibBuilder.loadTexts:
    secyIfInterfaceIndex.setDescription("An interface index, aligned with ifIndex in the ifTable, pointing to the SecY's Controlled Port.")
_SecyIfMaxPeerSCs_Type = Unsigned32
_SecyIfMaxPeerSCs_Object = MibTableColumn
secyIfMaxPeerSCs = _SecyIfMaxPeerSCs_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1, 1, 2),
    _SecyIfMaxPeerSCs_Type()
)
secyIfMaxPeerSCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyIfMaxPeerSCs.setStatus("current")
if mibBuilder.loadTexts:
    secyIfMaxPeerSCs.setUnits("security connections")
if mibBuilder.loadTexts:
    secyIfMaxPeerSCs.setReference("IEEE 802.1AE Clause 10.7.7")
if mibBuilder.loadTexts:
    secyIfMaxPeerSCs.setDescription("The maximum number of peer SCs for this SecY.")
_SecyIfRxMaxKeys_Type = Unsigned32
_SecyIfRxMaxKeys_Object = MibTableColumn
secyIfRxMaxKeys = _SecyIfRxMaxKeys_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1, 1, 3),
    _SecyIfRxMaxKeys_Type()
)
secyIfRxMaxKeys.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyIfRxMaxKeys.setStatus("current")
if mibBuilder.loadTexts:
    secyIfRxMaxKeys.setUnits("keys")
if mibBuilder.loadTexts:
    secyIfRxMaxKeys.setReference("IEEE 802.1AE Clause 10.7.7")
if mibBuilder.loadTexts:
    secyIfRxMaxKeys.setDescription("The maximum number of keys in simultaneous use for reception for this SecY.")
_SecyIfTxMaxKeys_Type = Unsigned32
_SecyIfTxMaxKeys_Object = MibTableColumn
secyIfTxMaxKeys = _SecyIfTxMaxKeys_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1, 1, 4),
    _SecyIfTxMaxKeys_Type()
)
secyIfTxMaxKeys.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyIfTxMaxKeys.setStatus("current")
if mibBuilder.loadTexts:
    secyIfTxMaxKeys.setUnits("keys")
if mibBuilder.loadTexts:
    secyIfTxMaxKeys.setReference("IEEE 802.1AE Clause 10.7.16")
if mibBuilder.loadTexts:
    secyIfTxMaxKeys.setDescription("The maximum number of keys in simultaneous use for transmission for this SecY.")


class _SecyIfProtectFramesEnable_Type(TruthValue):
    """Custom type secyIfProtectFramesEnable based on TruthValue"""
    defaultValue = 1


_SecyIfProtectFramesEnable_Type.__name__ = "TruthValue"
_SecyIfProtectFramesEnable_Object = MibTableColumn
secyIfProtectFramesEnable = _SecyIfProtectFramesEnable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1, 1, 5),
    _SecyIfProtectFramesEnable_Type()
)
secyIfProtectFramesEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    secyIfProtectFramesEnable.setStatus("current")
if mibBuilder.loadTexts:
    secyIfProtectFramesEnable.setReference("IEEE 802.1AE Clause 10.7.17, Figure 10-3")
if mibBuilder.loadTexts:
    secyIfProtectFramesEnable.setDescription("Enables or disables protection of transmitted frames.")


class _SecyIfValidateFrames_Type(Integer32):
    """Custom type secyIfValidateFrames based on Integer32"""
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
        *(("disabled", 1),
          ("check", 2),
          ("strict", 3),
          ("null", 4))
    )


_SecyIfValidateFrames_Type.__name__ = "Integer32"
_SecyIfValidateFrames_Object = MibTableColumn
secyIfValidateFrames = _SecyIfValidateFrames_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1, 1, 6),
    _SecyIfValidateFrames_Type()
)
secyIfValidateFrames.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    secyIfValidateFrames.setStatus("current")
if mibBuilder.loadTexts:
    secyIfValidateFrames.setReference("IEEE 802.1AE Clause 10.7.8, Figure 10-4")
if mibBuilder.loadTexts:
    secyIfValidateFrames.setDescription("Controls validation of received frames. disabled(1) : disable validation, remove SecTAGs and ICVs (if present) from received frames. check(2) : enable validation, do not discard invalid frames. strict(3) : enable validation and discard invalid frames. null(4) : no processing, do not remove SecTAGs or ICVs.")


class _SecyIfReplayProtectEnable_Type(TruthValue):
    """Custom type secyIfReplayProtectEnable based on TruthValue"""
    defaultValue = 1


_SecyIfReplayProtectEnable_Type.__name__ = "TruthValue"
_SecyIfReplayProtectEnable_Object = MibTableColumn
secyIfReplayProtectEnable = _SecyIfReplayProtectEnable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1, 1, 7),
    _SecyIfReplayProtectEnable_Type()
)
secyIfReplayProtectEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    secyIfReplayProtectEnable.setStatus("current")
if mibBuilder.loadTexts:
    secyIfReplayProtectEnable.setReference("IEEE 802.1AE Clause 10.7.8, Figure 10-4")
if mibBuilder.loadTexts:
    secyIfReplayProtectEnable.setDescription("Enables or disables replay protection.")


class _SecyIfReplayProtectWindow_Type(Unsigned32):
    """Custom type secyIfReplayProtectWindow based on Unsigned32"""
    defaultValue = 0


_SecyIfReplayProtectWindow_Type.__name__ = "Unsigned32"
_SecyIfReplayProtectWindow_Object = MibTableColumn
secyIfReplayProtectWindow = _SecyIfReplayProtectWindow_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1, 1, 8),
    _SecyIfReplayProtectWindow_Type()
)
secyIfReplayProtectWindow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    secyIfReplayProtectWindow.setStatus("current")
if mibBuilder.loadTexts:
    secyIfReplayProtectWindow.setUnits("Packets")
if mibBuilder.loadTexts:
    secyIfReplayProtectWindow.setReference("IEEE 802.1AE Clause 10.7.8, Figure 10-4")
if mibBuilder.loadTexts:
    secyIfReplayProtectWindow.setDescription("The replay protection window size.")
_SecyIfCurrentCipherSuite_Type = Unsigned32
_SecyIfCurrentCipherSuite_Object = MibTableColumn
secyIfCurrentCipherSuite = _SecyIfCurrentCipherSuite_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1, 1, 9),
    _SecyIfCurrentCipherSuite_Type()
)
secyIfCurrentCipherSuite.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    secyIfCurrentCipherSuite.setStatus("current")
if mibBuilder.loadTexts:
    secyIfCurrentCipherSuite.setReference("IEEE 802.1AE Clause 10.7.25")
if mibBuilder.loadTexts:
    secyIfCurrentCipherSuite.setDescription("The Cipher Suite currently used by this SecY, identified by the secyCipherSuiteTable entry index. Should be read-only if secyIfCipherTable implemented.")


class _SecyIfAdminPt2PtMAC_Type(Integer32):
    """Custom type secyIfAdminPt2PtMAC based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("forceTrue", 1),
          ("forceFalse", 2),
          ("auto", 3))
    )


_SecyIfAdminPt2PtMAC_Type.__name__ = "Integer32"
_SecyIfAdminPt2PtMAC_Object = MibTableColumn
secyIfAdminPt2PtMAC = _SecyIfAdminPt2PtMAC_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1, 1, 10),
    _SecyIfAdminPt2PtMAC_Type()
)
secyIfAdminPt2PtMAC.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    secyIfAdminPt2PtMAC.setStatus("current")
if mibBuilder.loadTexts:
    secyIfAdminPt2PtMAC.setReference("IEEE 802.1AE Clause 6.5, 10.7.4")
if mibBuilder.loadTexts:
    secyIfAdminPt2PtMAC.setDescription("Controls the value of operPointToPointMAC (secyOperPt2PtMAC) reported to the user(s) of this SecY's Controlled Port. forceTrue(1) : operPointToPointMAC is True, regardless of the configuration and status of the SecY. forceFalse(2) : operPointToPointMAC is False, regardless of the configuration and status of the SecY. auto(3) : OperPointMAC is True if secyIfvalidateFrames is strict and reception is from at most one peer SecY, or if secyIfvalidateFrames is not strict and operPointToPointMAC is True for the Common Port, and is False otherwise.")
_SecyIfOperPt2PtMAC_Type = TruthValue
_SecyIfOperPt2PtMAC_Object = MibTableColumn
secyIfOperPt2PtMAC = _SecyIfOperPt2PtMAC_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1, 1, 11),
    _SecyIfOperPt2PtMAC_Type()
)
secyIfOperPt2PtMAC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyIfOperPt2PtMAC.setStatus("current")
if mibBuilder.loadTexts:
    secyIfOperPt2PtMAC.setReference("IEEE 802.1AE Clause 6.5, 10.7.4")
if mibBuilder.loadTexts:
    secyIfOperPt2PtMAC.setDescription("Reflects the current service connectivity to be assumed by the user(s) of the SecY's Controlled Port. true(1) : connectivity is to at most one other system. false(2) : connectivity is to one or more other systems.")


class _SecyIfIncludeSCIEnable_Type(TruthValue):
    """Custom type secyIfIncludeSCIEnable based on TruthValue"""
    defaultValue = 2


_SecyIfIncludeSCIEnable_Type.__name__ = "TruthValue"
_SecyIfIncludeSCIEnable_Object = MibTableColumn
secyIfIncludeSCIEnable = _SecyIfIncludeSCIEnable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1, 1, 12),
    _SecyIfIncludeSCIEnable_Type()
)
secyIfIncludeSCIEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    secyIfIncludeSCIEnable.setStatus("current")
if mibBuilder.loadTexts:
    secyIfIncludeSCIEnable.setReference("IEEE 802.1AE Clause 10.5.3 alwaysIncludeSCI, 10.7.17")
if mibBuilder.loadTexts:
    secyIfIncludeSCIEnable.setDescription("Mandates inclusion of an explicit SCI in the SecTAG when transmitting protected frames.")


class _SecyIfUseESEnable_Type(TruthValue):
    """Custom type secyIfUseESEnable based on TruthValue"""
    defaultValue = 2


_SecyIfUseESEnable_Type.__name__ = "TruthValue"
_SecyIfUseESEnable_Object = MibTableColumn
secyIfUseESEnable = _SecyIfUseESEnable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1, 1, 13),
    _SecyIfUseESEnable_Type()
)
secyIfUseESEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    secyIfUseESEnable.setStatus("current")
if mibBuilder.loadTexts:
    secyIfUseESEnable.setReference("IEEE 802.1AE Clause 10.5.3 useES, 10.7.17")
if mibBuilder.loadTexts:
    secyIfUseESEnable.setDescription("Enables use of the ES bit in the SecTAG when transmitting protected frames.")


class _SecyIfUseSCBEnable_Type(TruthValue):
    """Custom type secyIfUseSCBEnable based on TruthValue"""
    defaultValue = 2


_SecyIfUseSCBEnable_Type.__name__ = "TruthValue"
_SecyIfUseSCBEnable_Object = MibTableColumn
secyIfUseSCBEnable = _SecyIfUseSCBEnable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1, 1, 14),
    _SecyIfUseSCBEnable_Type()
)
secyIfUseSCBEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    secyIfUseSCBEnable.setStatus("current")
if mibBuilder.loadTexts:
    secyIfUseSCBEnable.setReference("IEEE 802.1AE Clause 10.5.3 useSCB, 10.7.17")
if mibBuilder.loadTexts:
    secyIfUseSCBEnable.setDescription("Enables use of the SCB bit in the SecTAG when transmitting protected frames.")
_SecyIfSCI_Type = SecySCI
_SecyIfSCI_Object = MibTableColumn
secyIfSCI = _SecyIfSCI_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1, 1, 15),
    _SecyIfSCI_Type()
)
secyIfSCI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyIfSCI.setStatus("current")
if mibBuilder.loadTexts:
    secyIfSCI.setReference("IEEE 802.1AE Clause 7.1.2, 10.7.1")
if mibBuilder.loadTexts:
    secyIfSCI.setDescription("The SCI for the SecY's default traffic class.")


class _SecyIfIncludingSCI_Type(TruthValue):
    """Custom type secyIfIncludingSCI based on TruthValue"""
    defaultValue = 2


_SecyIfIncludingSCI_Type.__name__ = "TruthValue"
_SecyIfIncludingSCI_Object = MibTableColumn
secyIfIncludingSCI = _SecyIfIncludingSCI_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1, 1, 16),
    _SecyIfIncludingSCI_Type()
)
secyIfIncludingSCI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyIfIncludingSCI.setStatus("current")
if mibBuilder.loadTexts:
    secyIfIncludingSCI.setReference("IEEE 802.1AE Clause 10.5.3 includingSCI, 10.7.17")
if mibBuilder.loadTexts:
    secyIfIncludingSCI.setDescription("True if an explicit SCI is included in the SecTAG when transmitting protected frames.")
_SecyIfMaxTSCs_Type = Unsigned32
_SecyIfMaxTSCs_Object = MibTableColumn
secyIfMaxTSCs = _SecyIfMaxTSCs_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 1, 1, 17),
    _SecyIfMaxTSCs_Type()
)
secyIfMaxTSCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyIfMaxTSCs.setStatus("current")
if mibBuilder.loadTexts:
    secyIfMaxTSCs.setUnits("security connections")
if mibBuilder.loadTexts:
    secyIfMaxTSCs.setReference("IEEE 802.1AE Clause 10.7.16")
if mibBuilder.loadTexts:
    secyIfMaxTSCs.setDescription("The maximum number of transmit SCs for this SecY.")
_SecyTxSCTable_Object = MibTable
secyTxSCTable = _SecyTxSCTable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 2)
)
if mibBuilder.loadTexts:
    secyTxSCTable.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSCTable.setReference("IEEE 802.1AE Clause 10.7.17, 10.7.20, Table 13-2")
if mibBuilder.loadTexts:
    secyTxSCTable.setDescription("A table with an entry for each SecY's transmit SC.")
_SecyTxSCEntry_Object = MibTableRow
secyTxSCEntry = _SecyTxSCEntry_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 2, 1)
)
secyTxSCEntry.setIndexNames(
    (0, "IEEE8021-SECY-MIB", "secyIfInterfaceIndex"),
)
if mibBuilder.loadTexts:
    secyTxSCEntry.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSCEntry.setDescription("An entry with transmit SC information for a SecY.")
_SecyTxSCI_Type = SecySCI
_SecyTxSCI_Object = MibTableColumn
secyTxSCI = _SecyTxSCI_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 2, 1, 1),
    _SecyTxSCI_Type()
)
secyTxSCI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSCI.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSCI.setReference("IEEE 802.1AE Clause 7.1.2, 10.7.1")
if mibBuilder.loadTexts:
    secyTxSCI.setDescription("The SCI for the SecY's transmit SC.")


class _SecyTxSCState_Type(Integer32):
    """Custom type secyTxSCState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("inUse", 1),
          ("notInUse", 2))
    )


_SecyTxSCState_Type.__name__ = "Integer32"
_SecyTxSCState_Object = MibTableColumn
secyTxSCState = _SecyTxSCState_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 2, 1, 2),
    _SecyTxSCState_Type()
)
secyTxSCState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSCState.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSCState.setReference("IEEE 802.1AE Clause 10.7.21 transmitting, 10.7.23")
if mibBuilder.loadTexts:
    secyTxSCState.setDescription("The transmitting state of the SecY's transmit SC. inUse(1) : one or more SAs are in use. notInUse(2) : no SAs are in use.")
_SecyTxSCEncodingSA_Type = RowPointer
_SecyTxSCEncodingSA_Object = MibTableColumn
secyTxSCEncodingSA = _SecyTxSCEncodingSA_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 2, 1, 3),
    _SecyTxSCEncodingSA_Type()
)
secyTxSCEncodingSA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSCEncodingSA.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSCEncodingSA.setReference("IEEE 802.1AE Clause 10.5.1, 10.7.21")
if mibBuilder.loadTexts:
    secyTxSCEncodingSA.setDescription("The SA currently used to encode the SecTAG for frames awaiting transmission. The row pointer will point to an entry in the secyTxSATable. If no such information is available, the value shall be the OBJECT IDENTIFIER { 0 0 }.")
_SecyTxSCEncipheringSA_Type = RowPointer
_SecyTxSCEncipheringSA_Object = MibTableColumn
secyTxSCEncipheringSA = _SecyTxSCEncipheringSA_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 2, 1, 4),
    _SecyTxSCEncipheringSA_Type()
)
secyTxSCEncipheringSA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSCEncipheringSA.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyTxSCEncipheringSA.setReference("IEEE 802.1AE Clause 10.5.4")
if mibBuilder.loadTexts:
    secyTxSCEncipheringSA.setDescription("The SA currently used to encipher frames for transmission. The row pointer will point to an entry in the secyTxSATable. If no such information is available, the value shall be the OBJECT IDENTIFIER { 0 0 }.")
_SecyTxSCCreatedTime_Type = TimeStamp
_SecyTxSCCreatedTime_Object = MibTableColumn
secyTxSCCreatedTime = _SecyTxSCCreatedTime_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 2, 1, 5),
    _SecyTxSCCreatedTime_Type()
)
secyTxSCCreatedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSCCreatedTime.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSCCreatedTime.setReference("IEEE 802.1AE Clause 10.7.21")
if mibBuilder.loadTexts:
    secyTxSCCreatedTime.setDescription("The system time when this transmitting SC was created.")
_SecyTxSCStartedTime_Type = TimeStamp
_SecyTxSCStartedTime_Object = MibTableColumn
secyTxSCStartedTime = _SecyTxSCStartedTime_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 2, 1, 6),
    _SecyTxSCStartedTime_Type()
)
secyTxSCStartedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSCStartedTime.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSCStartedTime.setReference("IEEE 802.1AE Clause 10.7.21")
if mibBuilder.loadTexts:
    secyTxSCStartedTime.setDescription("The system time when this transmitting SC last started transmitting MACsec frames.")
_SecyTxSCStoppedTime_Type = TimeStamp
_SecyTxSCStoppedTime_Object = MibTableColumn
secyTxSCStoppedTime = _SecyTxSCStoppedTime_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 2, 1, 7),
    _SecyTxSCStoppedTime_Type()
)
secyTxSCStoppedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSCStoppedTime.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSCStoppedTime.setReference("IEEE 802.1AE Clause 10.7.21")
if mibBuilder.loadTexts:
    secyTxSCStoppedTime.setDescription("The system time when this transmitting SC last stopped transmitting MACsec frames.")
_SecyTxSATable_Object = MibTable
secyTxSATable = _SecyTxSATable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 3)
)
if mibBuilder.loadTexts:
    secyTxSATable.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSATable.setReference("IEEE 802.1AE Clause 10.7.22, Table 13-2")
if mibBuilder.loadTexts:
    secyTxSATable.setDescription("A table with an entry for each transmit SA for each of the system's SecYs.")
_SecyTxSAEntry_Object = MibTableRow
secyTxSAEntry = _SecyTxSAEntry_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 3, 1)
)
secyTxSAEntry.setIndexNames(
    (0, "IEEE8021-SECY-MIB", "secyIfInterfaceIndex"),
    (0, "IEEE8021-SECY-MIB", "secyTxSA"),
)
if mibBuilder.loadTexts:
    secyTxSAEntry.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSAEntry.setDescription("An entry for a transmit SA.")
_SecyTxSA_Type = SecyAN
_SecyTxSA_Object = MibTableColumn
secyTxSA = _SecyTxSA_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 3, 1, 1),
    _SecyTxSA_Type()
)
secyTxSA.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    secyTxSA.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSA.setReference("IEEE 802.1AE Clause 10.7.22")
if mibBuilder.loadTexts:
    secyTxSA.setDescription("The association number (AN) for this transmit SA.")


class _SecyTxSAState_Type(Integer32):
    """Custom type secyTxSAState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("inUse", 1),
          ("notInUse", 2))
    )


_SecyTxSAState_Type.__name__ = "Integer32"
_SecyTxSAState_Object = MibTableColumn
secyTxSAState = _SecyTxSAState_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 3, 1, 2),
    _SecyTxSAState_Type()
)
secyTxSAState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSAState.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSAState.setReference("IEEE 802.1AE Clause 10.7.22")
if mibBuilder.loadTexts:
    secyTxSAState.setDescription("The current status of the transmitting SA. inUse(1) : this SA is in use. notInUse(2) : this SA is not in use.")
_SecyTxSANextPN_Type = Unsigned32
_SecyTxSANextPN_Object = MibTableColumn
secyTxSANextPN = _SecyTxSANextPN_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 3, 1, 3),
    _SecyTxSANextPN_Type()
)
secyTxSANextPN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSANextPN.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSANextPN.setReference("IEEE 802.1AE Clause 10.5, 10.7.23")
if mibBuilder.loadTexts:
    secyTxSANextPN.setDescription("The next packet number (PN) for this SA.")
_SecyTxSAConfidentiality_Type = TruthValue
_SecyTxSAConfidentiality_Object = MibTableColumn
secyTxSAConfidentiality = _SecyTxSAConfidentiality_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 3, 1, 4),
    _SecyTxSAConfidentiality_Type()
)
secyTxSAConfidentiality.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSAConfidentiality.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSAConfidentiality.setReference("IEEE 802.1AE Clause 10.7.23")
if mibBuilder.loadTexts:
    secyTxSAConfidentiality.setDescription("True if the SA provides confidentiality as well as integrity for transmitted frames.")
_SecyTxSASAKUnchanged_Type = TruthValue
_SecyTxSASAKUnchanged_Object = MibTableColumn
secyTxSASAKUnchanged = _SecyTxSASAKUnchanged_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 3, 1, 5),
    _SecyTxSASAKUnchanged_Type()
)
secyTxSASAKUnchanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSASAKUnchanged.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyTxSASAKUnchanged.setReference("IEEE 802.1AE Clause 10.7.22")
if mibBuilder.loadTexts:
    secyTxSASAKUnchanged.setDescription("A reference to an SAK that is unchanged for the life of the transmitting SA.")
_SecyTxSACreatedTime_Type = TimeStamp
_SecyTxSACreatedTime_Object = MibTableColumn
secyTxSACreatedTime = _SecyTxSACreatedTime_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 3, 1, 6),
    _SecyTxSACreatedTime_Type()
)
secyTxSACreatedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSACreatedTime.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSACreatedTime.setReference("IEEE 802.1AE Clause 10.7.23")
if mibBuilder.loadTexts:
    secyTxSACreatedTime.setDescription("The system time when this transmit SA was created.")
_SecyTxSAStartedTime_Type = TimeStamp
_SecyTxSAStartedTime_Object = MibTableColumn
secyTxSAStartedTime = _SecyTxSAStartedTime_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 3, 1, 7),
    _SecyTxSAStartedTime_Type()
)
secyTxSAStartedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSAStartedTime.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSAStartedTime.setReference("IEEE 802.1AE Clause 10.7.23")
if mibBuilder.loadTexts:
    secyTxSAStartedTime.setDescription("The system time when this transmit SA last started transmitting MACsec frames.")
_SecyTxSAStoppedTime_Type = TimeStamp
_SecyTxSAStoppedTime_Object = MibTableColumn
secyTxSAStoppedTime = _SecyTxSAStoppedTime_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 3, 1, 8),
    _SecyTxSAStoppedTime_Type()
)
secyTxSAStoppedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSAStoppedTime.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSAStoppedTime.setReference("IEEE 802.1AE Clause 10.7.23")
if mibBuilder.loadTexts:
    secyTxSAStoppedTime.setDescription("The system time when this transmit SA last stopped transmitting MACsec frames.")
_SecyRxSCTable_Object = MibTable
secyRxSCTable = _SecyRxSCTable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 4)
)
if mibBuilder.loadTexts:
    secyRxSCTable.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSCTable.setReference("IEEE 802.1AE Clause 10.7.11, Table 13-2")
if mibBuilder.loadTexts:
    secyRxSCTable.setDescription("A table for the system's SecY's receive SCs.")
_SecyRxSCEntry_Object = MibTableRow
secyRxSCEntry = _SecyRxSCEntry_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 4, 1)
)
secyRxSCEntry.setIndexNames(
    (0, "IEEE8021-SECY-MIB", "secyIfInterfaceIndex"),
    (0, "IEEE8021-SECY-MIB", "secyRxSCI"),
)
if mibBuilder.loadTexts:
    secyRxSCEntry.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSCEntry.setDescription("An entry for one of the SCs used by one of the system's SecY's to receive protected frames.")
_SecyRxSCI_Type = SecySCI
_SecyRxSCI_Object = MibTableColumn
secyRxSCI = _SecyRxSCI_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 4, 1, 1),
    _SecyRxSCI_Type()
)
secyRxSCI.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    secyRxSCI.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSCI.setReference("IEEE 802.1AE Clause 10.7.11")
if mibBuilder.loadTexts:
    secyRxSCI.setDescription("The SCI for the receive SC.")


class _SecyRxSCState_Type(Integer32):
    """Custom type secyRxSCState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("inUse", 1),
          ("notInUse", 2))
    )


_SecyRxSCState_Type.__name__ = "Integer32"
_SecyRxSCState_Object = MibTableColumn
secyRxSCState = _SecyRxSCState_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 4, 1, 2),
    _SecyRxSCState_Type()
)
secyRxSCState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSCState.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSCState.setReference("IEEE 802.1AE Clause 10.7.12 receiving, 10.7.14 inUse, 10.7.15")
if mibBuilder.loadTexts:
    secyRxSCState.setDescription("The state of the receive SC. inUse(1) : one or more SAs for this SC are in use. notInUse(2) : no SAs for this SC is in use.")
_SecyRxSCCurrentSA_Type = RowPointer
_SecyRxSCCurrentSA_Object = MibTableColumn
secyRxSCCurrentSA = _SecyRxSCCurrentSA_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 4, 1, 3),
    _SecyRxSCCurrentSA_Type()
)
secyRxSCCurrentSA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSCCurrentSA.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyRxSCCurrentSA.setReference("IEEE 802.1AE Clause 10.6.1, 10.7.13")
if mibBuilder.loadTexts:
    secyRxSCCurrentSA.setDescription("The current receiving association number of the SC in use. The row pointer will point to an entry in the secyRxSATable. If no such information can be identified, the value of this object shall be the OBJECT IDENTIFIER { 0 0 }.")
_SecyRxSCCreatedTime_Type = TimeStamp
_SecyRxSCCreatedTime_Object = MibTableColumn
secyRxSCCreatedTime = _SecyRxSCCreatedTime_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 4, 1, 4),
    _SecyRxSCCreatedTime_Type()
)
secyRxSCCreatedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSCCreatedTime.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSCCreatedTime.setReference("IEEE 802.1AE Clause 10.7.12")
if mibBuilder.loadTexts:
    secyRxSCCreatedTime.setDescription("The system time when this receiving SC was created.")
_SecyRxSCStartedTime_Type = TimeStamp
_SecyRxSCStartedTime_Object = MibTableColumn
secyRxSCStartedTime = _SecyRxSCStartedTime_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 4, 1, 5),
    _SecyRxSCStartedTime_Type()
)
secyRxSCStartedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSCStartedTime.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSCStartedTime.setReference("IEEE 802.1AE Clause 10.7.12")
if mibBuilder.loadTexts:
    secyRxSCStartedTime.setDescription("The system time when this receiving SC last started receiving MACsec frames.")
_SecyRxSCStoppedTime_Type = TimeStamp
_SecyRxSCStoppedTime_Object = MibTableColumn
secyRxSCStoppedTime = _SecyRxSCStoppedTime_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 4, 1, 6),
    _SecyRxSCStoppedTime_Type()
)
secyRxSCStoppedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSCStoppedTime.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSCStoppedTime.setReference("IEEE 802.1AE Clause 10.7.12")
if mibBuilder.loadTexts:
    secyRxSCStoppedTime.setDescription("The system time when this receiving SC last stopped receiving MACsec frames.")
_SecyRxSATable_Object = MibTable
secyRxSATable = _SecyRxSATable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 5)
)
if mibBuilder.loadTexts:
    secyRxSATable.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSATable.setReference("IEEE 802.1AE Clause 10.7.13")
if mibBuilder.loadTexts:
    secyRxSATable.setDescription("A table with entries for the system's receive SAs.")
_SecyRxSAEntry_Object = MibTableRow
secyRxSAEntry = _SecyRxSAEntry_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 5, 1)
)
secyRxSAEntry.setIndexNames(
    (0, "IEEE8021-SECY-MIB", "secyIfInterfaceIndex"),
    (0, "IEEE8021-SECY-MIB", "secyRxSCI"),
    (0, "IEEE8021-SECY-MIB", "secyRxSA"),
)
if mibBuilder.loadTexts:
    secyRxSAEntry.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSAEntry.setDescription("An entry for one of the SAs used by one of the system's SecY's to receive protected frames.")
_SecyRxSA_Type = SecyAN
_SecyRxSA_Object = MibTableColumn
secyRxSA = _SecyRxSA_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 5, 1, 1),
    _SecyRxSA_Type()
)
secyRxSA.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    secyRxSA.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSA.setReference("IEEE 802.1AE Clause 10.7.13")
if mibBuilder.loadTexts:
    secyRxSA.setDescription("The association number (AN) for this receive SA.")


class _SecyRxSAState_Type(Integer32):
    """Custom type secyRxSAState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("inUse", 1),
          ("notInUse", 2))
    )


_SecyRxSAState_Type.__name__ = "Integer32"
_SecyRxSAState_Object = MibTableColumn
secyRxSAState = _SecyRxSAState_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 5, 1, 2),
    _SecyRxSAState_Type()
)
secyRxSAState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSAState.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSAState.setReference("IEEE 802.1AE Clause 10.7.14")
if mibBuilder.loadTexts:
    secyRxSAState.setDescription("The current state for this receive SA.")
_SecyRxSANextPN_Type = Unsigned32
_SecyRxSANextPN_Object = MibTableColumn
secyRxSANextPN = _SecyRxSANextPN_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 5, 1, 3),
    _SecyRxSANextPN_Type()
)
secyRxSANextPN.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    secyRxSANextPN.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyRxSANextPN.setReference("IEEE 802.1AE Clause 10.6.5, 10.7.14, Figure 10-4")
if mibBuilder.loadTexts:
    secyRxSANextPN.setDescription("One more than the highest PN conveyed in the SecTAG of a frame received on this SA that has been successfully validated (if validateFrames has not been disabled). Deprecated: use secyRxSANextXPN for both 32-bit PN and 64-bit XPN PN values. If this object is implemented and an XPN Cipher Suite is used, it contains the lowest 32-bits of the XPN.")
_SecyRxSASAKUnchanged_Type = TruthValue
_SecyRxSASAKUnchanged_Object = MibTableColumn
secyRxSASAKUnchanged = _SecyRxSASAKUnchanged_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 5, 1, 4),
    _SecyRxSASAKUnchanged_Type()
)
secyRxSASAKUnchanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSASAKUnchanged.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyRxSASAKUnchanged.setReference("IEEE 802.1AE Clause 10.7.13")
if mibBuilder.loadTexts:
    secyRxSASAKUnchanged.setDescription("A reference to an SAK that is unchanged for the life of the receiving SA.")
_SecyRxSACreatedTime_Type = TimeStamp
_SecyRxSACreatedTime_Object = MibTableColumn
secyRxSACreatedTime = _SecyRxSACreatedTime_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 5, 1, 5),
    _SecyRxSACreatedTime_Type()
)
secyRxSACreatedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSACreatedTime.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSACreatedTime.setReference("IEEE 802.1AE Clause 10.7.14")
if mibBuilder.loadTexts:
    secyRxSACreatedTime.setDescription("The system time when this receiving SA was created.")
_SecyRxSAStartedTime_Type = TimeStamp
_SecyRxSAStartedTime_Object = MibTableColumn
secyRxSAStartedTime = _SecyRxSAStartedTime_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 5, 1, 6),
    _SecyRxSAStartedTime_Type()
)
secyRxSAStartedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSAStartedTime.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSAStartedTime.setReference("IEEE 802.1AE Clause 10.7.14")
if mibBuilder.loadTexts:
    secyRxSAStartedTime.setDescription("The system time when this receiving SA last started receiving MACsec frames.")
_SecyRxSAStoppedTime_Type = TimeStamp
_SecyRxSAStoppedTime_Object = MibTableColumn
secyRxSAStoppedTime = _SecyRxSAStoppedTime_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 5, 1, 7),
    _SecyRxSAStoppedTime_Type()
)
secyRxSAStoppedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSAStoppedTime.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSAStoppedTime.setReference("IEEE 802.1AE Clause 10.7.14")
if mibBuilder.loadTexts:
    secyRxSAStoppedTime.setDescription("The system time when this receiving SA last stopped receiving MACsec frames.")
_SecyRxSANextXPN_Type = Counter64
_SecyRxSANextXPN_Object = MibTableColumn
secyRxSANextXPN = _SecyRxSANextXPN_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 5, 1, 8),
    _SecyRxSANextXPN_Type()
)
secyRxSANextXPN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSANextXPN.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSANextXPN.setReference("IEEE 802.1AE Clause 10.6.5, 10.7.14, Figure 10-4")
if mibBuilder.loadTexts:
    secyRxSANextXPN.setDescription("One more than the highest PN conveyed in the SecTAG of successfully validates frames received on this SA.")
_SecyRxSALowestXPN_Type = Counter64
_SecyRxSALowestXPN_Object = MibTableColumn
secyRxSALowestXPN = _SecyRxSALowestXPN_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 5, 1, 9),
    _SecyRxSALowestXPN_Type()
)
secyRxSALowestXPN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSALowestXPN.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSALowestXPN.setReference("IEEE 802.1AE Clause 10.6.2, 10.6.4, 10.6.5, 10.7.14, Figure 10-4")
if mibBuilder.loadTexts:
    secyRxSALowestXPN.setDescription("The lowest acceptable packet number. A received frame with a lower PN is discarded if secyIfReplayProtectEnable is enabled.")


class _SecyRxSAKeyIdentifier_Type(SnmpAdminString):
    """Custom type secyRxSAKeyIdentifier based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_SecyRxSAKeyIdentifier_Type.__name__ = "SnmpAdminString"
_SecyRxSAKeyIdentifier_Object = MibTableColumn
secyRxSAKeyIdentifier = _SecyRxSAKeyIdentifier_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 5, 1, 10),
    _SecyRxSAKeyIdentifier_Type()
)
secyRxSAKeyIdentifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSAKeyIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSAKeyIdentifier.setReference("IEEE 802.1X, IEEE 802.1AE Clause 10.7.14")
if mibBuilder.loadTexts:
    secyRxSAKeyIdentifier.setDescription("The Key Identifier (KI) for the SAK for this SA.")
_SecyRxSASSCI_Type = Integer32
_SecyRxSASSCI_Object = MibTableColumn
secyRxSASSCI = _SecyRxSASSCI_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 5, 1, 11),
    _SecyRxSASSCI_Type()
)
secyRxSASSCI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSASSCI.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSASSCI.setReference("IEEE 802.1X, IEEE 802.1AE Clause 10.7.14")
if mibBuilder.loadTexts:
    secyRxSASSCI.setDescription("The SSCI for this SA, 0 if an XPN Cipher Suite is not being used.")
_SecyCipherSuiteTable_Object = MibTable
secyCipherSuiteTable = _SecyCipherSuiteTable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 6)
)
if mibBuilder.loadTexts:
    secyCipherSuiteTable.setStatus("current")
if mibBuilder.loadTexts:
    secyCipherSuiteTable.setReference("IEEE 802.1AE Clause 10.7.25")
if mibBuilder.loadTexts:
    secyCipherSuiteTable.setDescription("A table of the system's Cipher Suite capabilities, which can differ by Cipher Suite implementation, so there can be more than one entry with the same secyCipherSuiteId. The secyIfCipherTable lists available entries by SecY, avoiding the need for remote network management to write objects or create rows in this table. Any configured values shall be stored in persistent memory and remain unchanged across a re-initialization of the management system.")
_SecyCipherSuiteEntry_Object = MibTableRow
secyCipherSuiteEntry = _SecyCipherSuiteEntry_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 6, 1)
)
secyCipherSuiteEntry.setIndexNames(
    (0, "IEEE8021-SECY-MIB", "secyCipherSuiteIndex"),
)
if mibBuilder.loadTexts:
    secyCipherSuiteEntry.setStatus("current")
if mibBuilder.loadTexts:
    secyCipherSuiteEntry.setDescription("An entry for a Cipher Suite implementation.")


class _SecyCipherSuiteIndex_Type(Unsigned32):
    """Custom type secyCipherSuiteIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_SecyCipherSuiteIndex_Type.__name__ = "Unsigned32"
_SecyCipherSuiteIndex_Object = MibTableColumn
secyCipherSuiteIndex = _SecyCipherSuiteIndex_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 6, 1, 1),
    _SecyCipherSuiteIndex_Type()
)
secyCipherSuiteIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    secyCipherSuiteIndex.setStatus("current")
if mibBuilder.loadTexts:
    secyCipherSuiteIndex.setDescription("The CipherSuiteTable entry index.")


class _SecyCipherSuiteId_Type(OctetString):
    """Custom type secyCipherSuiteId based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(8, 8),
    )
    fixed_length = 8


_SecyCipherSuiteId_Type.__name__ = "OctetString"
_SecyCipherSuiteId_Object = MibTableColumn
secyCipherSuiteId = _SecyCipherSuiteId_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 6, 1, 2),
    _SecyCipherSuiteId_Type()
)
secyCipherSuiteId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    secyCipherSuiteId.setStatus("current")
if mibBuilder.loadTexts:
    secyCipherSuiteId.setReference("IEEE 802.1AE Clause 10.7.25, Table 14-1")
if mibBuilder.loadTexts:
    secyCipherSuiteId.setDescription("A unique 64-bit (EUI-64) identifier for the Cipher Suite.")


class _SecyCipherSuiteName_Type(SnmpAdminString):
    """Custom type secyCipherSuiteName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 128),
    )


_SecyCipherSuiteName_Type.__name__ = "SnmpAdminString"
_SecyCipherSuiteName_Object = MibTableColumn
secyCipherSuiteName = _SecyCipherSuiteName_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 6, 1, 3),
    _SecyCipherSuiteName_Type()
)
secyCipherSuiteName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    secyCipherSuiteName.setStatus("current")
if mibBuilder.loadTexts:
    secyCipherSuiteName.setReference("IEEE 802.1AE Clause 10.7.25, Table 14-1")
if mibBuilder.loadTexts:
    secyCipherSuiteName.setDescription("The Cipher Suite Name, 128 octets or fewer.")


class _SecyCipherSuiteCapability_Type(Bits):
    """Custom type secyCipherSuiteCapability based on Bits"""
    namedValues = NamedValues(
        *(("integrity", 0),
          ("confidentiality", 1),
          ("offsetConfidentiality", 2))
    )

_SecyCipherSuiteCapability_Type.__name__ = "Bits"
_SecyCipherSuiteCapability_Object = MibTableColumn
secyCipherSuiteCapability = _SecyCipherSuiteCapability_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 6, 1, 4),
    _SecyCipherSuiteCapability_Type()
)
secyCipherSuiteCapability.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    secyCipherSuiteCapability.setStatus("current")
if mibBuilder.loadTexts:
    secyCipherSuiteCapability.setReference("IEEE 802.1AE Clause 10.7.24, 10.7.25")
if mibBuilder.loadTexts:
    secyCipherSuiteCapability.setDescription("Cipher Suite implementation capability information. integrity(0) : integrity protection. confidentiality(1) : confidentiality protection. offsetConfidentiality(2) : offset confidentiality protection.")


class _SecyCipherSuiteProtection_Type(Bits):
    """Custom type secyCipherSuiteProtection based on Bits"""
    defaultBinValue = "1"

    namedValues = NamedValues(
        *(("integrity", 0),
          ("confidentiality", 1),
          ("offsetConfidentiality", 2))
    )

_SecyCipherSuiteProtection_Type.__name__ = "Bits"
_SecyCipherSuiteProtection_Object = MibTableColumn
secyCipherSuiteProtection = _SecyCipherSuiteProtection_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 6, 1, 5),
    _SecyCipherSuiteProtection_Type()
)
secyCipherSuiteProtection.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    secyCipherSuiteProtection.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyCipherSuiteProtection.setReference("IEEE 802.1AE Clause 10.7.25")
if mibBuilder.loadTexts:
    secyCipherSuiteProtection.setDescription("The secyIfCipherSuite table should be used instead of this object to allow per SecY Cipher Suite configuration. The options provided by this control are a subset of those defined by the object secyCipherSuiteCapability. If secyCipherSuiteCapability has the integrity bit on,the integrity bit can be turned on for this object. If secyCipherSuiteCapability has the integrity and confidentiality bits on, the confidentiality bit of this object can be turned on and the integrity bit must be on. If secyCipherSuiteCapability has the integrity and offsetConfidentiality bits on, the offsetConfidentiality bit can be turned on and the integrity bit must be on. integrity(0) : on or off the function of supporting integrity protection for this cipher suite. confidentiality(1) : on or off the function of supporting confidentiality for this cipher suite. offsetConfidentiality(2) : on or off the function of supporting offset confidentiality for this cipher suite.")


class _SecyCipherSuiteProtectionOffset_Type(Integer32):
    """Custom type secyCipherSuiteProtectionOffset based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(30, 30),
        ValueRangeConstraint(50, 50),
    )


_SecyCipherSuiteProtectionOffset_Type.__name__ = "Integer32"
_SecyCipherSuiteProtectionOffset_Object = MibTableColumn
secyCipherSuiteProtectionOffset = _SecyCipherSuiteProtectionOffset_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 6, 1, 6),
    _SecyCipherSuiteProtectionOffset_Type()
)
secyCipherSuiteProtectionOffset.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    secyCipherSuiteProtectionOffset.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyCipherSuiteProtectionOffset.setUnits("bytes")
if mibBuilder.loadTexts:
    secyCipherSuiteProtectionOffset.setReference("IEEE 802.1AE Clause 10.7.25, 10.7.26")
if mibBuilder.loadTexts:
    secyCipherSuiteProtectionOffset.setDescription("The confidentiality protection offset options of this cipher suite. Options should depend on the choice of secyCipherSuiteProtection. If the value of secyCipherSuiteProtection only turns on integrity bit, users can only choose 0 byte for this object. If the value of secyCipherSuiteProtection only turns on integrity and confidentiality bits, users can only choose 0 byte for this object. If the value of secyCipherSuiteProtection only turns on integrity and offsetConfidentiality bits, users can choose 30 or 50 bytes for this object. If the value of secyCipherSuiteProtection turns on integrity and confidentiality and offsetConfidentiality bits, users can choose 0 or 30 or 50 bytes for this object.")
_SecyCipherSuiteDataLengthChange_Type = TruthValue
_SecyCipherSuiteDataLengthChange_Object = MibTableColumn
secyCipherSuiteDataLengthChange = _SecyCipherSuiteDataLengthChange_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 6, 1, 7),
    _SecyCipherSuiteDataLengthChange_Type()
)
secyCipherSuiteDataLengthChange.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    secyCipherSuiteDataLengthChange.setStatus("current")
if mibBuilder.loadTexts:
    secyCipherSuiteDataLengthChange.setReference("IEEE 802.1AE Clause 10.7.25, Figure 9-1")
if mibBuilder.loadTexts:
    secyCipherSuiteDataLengthChange.setDescription("True if cipher suite changes the length of the data.")


class _SecyCipherSuiteICVLength_Type(Unsigned32):
    """Custom type secyCipherSuiteICVLength based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(8, 16),
    )


_SecyCipherSuiteICVLength_Type.__name__ = "Unsigned32"
_SecyCipherSuiteICVLength_Object = MibTableColumn
secyCipherSuiteICVLength = _SecyCipherSuiteICVLength_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 6, 1, 8),
    _SecyCipherSuiteICVLength_Type()
)
secyCipherSuiteICVLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    secyCipherSuiteICVLength.setStatus("current")
if mibBuilder.loadTexts:
    secyCipherSuiteICVLength.setUnits("octets")
if mibBuilder.loadTexts:
    secyCipherSuiteICVLength.setReference("IEEE 802.1AE Clause 10.7.25, Figure 9-1")
if mibBuilder.loadTexts:
    secyCipherSuiteICVLength.setDescription("The length of the integrity check value (ICV) field.")
_SecyCipherSuiteRowStatus_Type = RowStatus
_SecyCipherSuiteRowStatus_Object = MibTableColumn
secyCipherSuiteRowStatus = _SecyCipherSuiteRowStatus_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 6, 1, 9),
    _SecyCipherSuiteRowStatus_Type()
)
secyCipherSuiteRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    secyCipherSuiteRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    secyCipherSuiteRowStatus.setReference("IEEE 802.1AE Clause 10.7.25")
if mibBuilder.loadTexts:
    secyCipherSuiteRowStatus.setDescription("The secyIfCipherTable (if implemented) avoids the need for network manager creation of entries in the secyCipherSuiteTable, and RowStatus should always be valid(1), with any per SecY unavailability indicated by an absence of a corresponding secyIfCipherTable entry or one with secyCipherSuiteAvailable false (the latter can indicate temporary unavailability).")
_SecyIfCipherTable_Object = MibTable
secyIfCipherTable = _SecyIfCipherTable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 7)
)
if mibBuilder.loadTexts:
    secyIfCipherTable.setStatus("current")
if mibBuilder.loadTexts:
    secyIfCipherTable.setReference("IEEE 802.1AE Clause 10.7.26, Table 13-1")
if mibBuilder.loadTexts:
    secyIfCipherTable.setDescription("A table with an entry for the Cipher Suite capabilities implemented for each SecY in this system, providing per SecY control of Cipher Suite use. The configured value of writable objects in each table entry shall be stored in persistent memory and remain unchanged across a re-initialization of the system's management entity.")
_SecyIfCipherEntry_Object = MibTableRow
secyIfCipherEntry = _SecyIfCipherEntry_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 7, 1)
)
secyIfCipherEntry.setIndexNames(
    (0, "IEEE8021-SECY-MIB", "secyIfInterfaceIndex"),
    (0, "IEEE8021-SECY-MIB", "secyCipherSuiteIndex"),
)
if mibBuilder.loadTexts:
    secyIfCipherEntry.setStatus("current")
if mibBuilder.loadTexts:
    secyIfCipherEntry.setDescription("A table entry with Cipher Suite control for a SecY.")


class _SecyIfCipherImplemented_Type(TruthValue):
    """Custom type secyIfCipherImplemented based on TruthValue"""
    defaultValue = 1


_SecyIfCipherImplemented_Type.__name__ = "TruthValue"
_SecyIfCipherImplemented_Object = MibTableColumn
secyIfCipherImplemented = _SecyIfCipherImplemented_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 7, 1, 1),
    _SecyIfCipherImplemented_Type()
)
secyIfCipherImplemented.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyIfCipherImplemented.setStatus("current")
if mibBuilder.loadTexts:
    secyIfCipherImplemented.setReference("IEEE 802.1AE Clause 10.7.26")
if mibBuilder.loadTexts:
    secyIfCipherImplemented.setDescription("True if the Cipher Suite implementation can be used by this SecY (if secIfCipherEnableUse is true).")


class _SecyIfCipherEnableUse_Type(TruthValue):
    """Custom type secyIfCipherEnableUse based on TruthValue"""
    defaultValue = 1


_SecyIfCipherEnableUse_Type.__name__ = "TruthValue"
_SecyIfCipherEnableUse_Object = MibTableColumn
secyIfCipherEnableUse = _SecyIfCipherEnableUse_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 7, 1, 2),
    _SecyIfCipherEnableUse_Type()
)
secyIfCipherEnableUse.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    secyIfCipherEnableUse.setStatus("current")
if mibBuilder.loadTexts:
    secyIfCipherEnableUse.setReference("IEEE 802.1AE Clause 10.7.26")
if mibBuilder.loadTexts:
    secyIfCipherEnableUse.setDescription("Enables use of the Cipher Suite by this SecY.")


class _SecyIfCipherRqConfidentiality_Type(TruthValue):
    """Custom type secyIfCipherRqConfidentiality based on TruthValue"""
    defaultValue = 1


_SecyIfCipherRqConfidentiality_Type.__name__ = "TruthValue"
_SecyIfCipherRqConfidentiality_Object = MibTableColumn
secyIfCipherRqConfidentiality = _SecyIfCipherRqConfidentiality_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 7, 1, 3),
    _SecyIfCipherRqConfidentiality_Type()
)
secyIfCipherRqConfidentiality.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    secyIfCipherRqConfidentiality.setStatus("current")
if mibBuilder.loadTexts:
    secyIfCipherRqConfidentiality.setReference("IEEE 802.1AE Clause 10.7.26")
if mibBuilder.loadTexts:
    secyIfCipherRqConfidentiality.setDescription("True if confidentiality protection (without an offset) is required if this Cipher Suite is used.")
_SecyIfTCTable_Object = MibTable
secyIfTCTable = _SecyIfTCTable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 8)
)
if mibBuilder.loadTexts:
    secyIfTCTable.setStatus("current")
if mibBuilder.loadTexts:
    secyIfTCTable.setReference("IEEE 802.1AE Clause 10.5.1, 10.7.17, Table 13-1")
if mibBuilder.loadTexts:
    secyIfTCTable.setDescription("The Traffic Class Table for each SecY in this system. The configured value of writable objects in each table entry shall be stored in persistent memory and remain unchanged across a re-initialization of the system's management entity.")
_SecyIfTCEntry_Object = MibTableRow
secyIfTCEntry = _SecyIfTCEntry_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 8, 1)
)
secyIfTCEntry.setIndexNames(
    (0, "IEEE8021-SECY-MIB", "secyIfInterfaceIndex"),
    (0, "IEEE8021-SECY-MIB", "secyIfTCUserPriority"),
)
if mibBuilder.loadTexts:
    secyIfTCEntry.setStatus("current")
if mibBuilder.loadTexts:
    secyIfTCEntry.setDescription("A table entry providing Traffic Class selection for a given SecY and User Priority.")


class _SecyIfTCUserPriority_Type(Integer32):
    """Custom type secyIfTCUserPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_SecyIfTCUserPriority_Type.__name__ = "Integer32"
_SecyIfTCUserPriority_Object = MibTableColumn
secyIfTCUserPriority = _SecyIfTCUserPriority_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 8, 1, 1),
    _SecyIfTCUserPriority_Type()
)
secyIfTCUserPriority.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    secyIfTCUserPriority.setStatus("current")
if mibBuilder.loadTexts:
    secyIfTCUserPriority.setReference("IEEE 802.1AE Clause 10.7.17")
if mibBuilder.loadTexts:
    secyIfTCUserPriority.setDescription("One of the possible User Priority values for a frame.")


class _SecyIfTCTrafficClass_Type(Integer32):
    """Custom type secyIfTCTrafficClass based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_SecyIfTCTrafficClass_Type.__name__ = "Integer32"
_SecyIfTCTrafficClass_Object = MibTableColumn
secyIfTCTrafficClass = _SecyIfTCTrafficClass_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 8, 1, 2),
    _SecyIfTCTrafficClass_Type()
)
secyIfTCTrafficClass.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    secyIfTCTrafficClass.setStatus("current")
if mibBuilder.loadTexts:
    secyIfTCTrafficClass.setReference("IEEE 802.1AE Clause 10.7.17")
if mibBuilder.loadTexts:
    secyIfTCTrafficClass.setDescription("The Traffic Class for this SecY and User Priority, as transmitted in the four most significant bits of the Port Identifier component of the SCI of protected frames.")
_SecyIfAPTable_Object = MibTable
secyIfAPTable = _SecyIfAPTable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 9)
)
if mibBuilder.loadTexts:
    secyIfAPTable.setStatus("current")
if mibBuilder.loadTexts:
    secyIfAPTable.setReference("IEEE 802.1AE Clause 10.5.1, 10.7.17, Table 13-1")
if mibBuilder.loadTexts:
    secyIfAPTable.setDescription("The Access Priority Table for each SecY in this system. The configured value of writable objects in each table entry shall be stored in persistent memory and remain unchanged across a re-initialization of the system's management entity.")
_SecyIfAPEntry_Object = MibTableRow
secyIfAPEntry = _SecyIfAPEntry_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 9, 1)
)
secyIfAPEntry.setIndexNames(
    (0, "IEEE8021-SECY-MIB", "secyIfInterfaceIndex"),
    (0, "IEEE8021-SECY-MIB", "secyIfAPUserPCP"),
)
if mibBuilder.loadTexts:
    secyIfAPEntry.setStatus("current")
if mibBuilder.loadTexts:
    secyIfAPEntry.setDescription("A table entry selecting the Access Priority Code Point for a given SecY and User Priority Code Point.")


class _SecyIfAPUserPCP_Type(Integer32):
    """Custom type secyIfAPUserPCP based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_SecyIfAPUserPCP_Type.__name__ = "Integer32"
_SecyIfAPUserPCP_Object = MibTableColumn
secyIfAPUserPCP = _SecyIfAPUserPCP_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 9, 1, 1),
    _SecyIfAPUserPCP_Type()
)
secyIfAPUserPCP.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    secyIfAPUserPCP.setStatus("current")
if mibBuilder.loadTexts:
    secyIfAPUserPCP.setReference("IEEE 802.1AE Clause 10.5, 10.7.17")
if mibBuilder.loadTexts:
    secyIfAPUserPCP.setDescription("A User Priority Code Point.")


class _SecyIfAPAccessPCP_Type(Integer32):
    """Custom type secyIfAPAccessPCP based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_SecyIfAPAccessPCP_Type.__name__ = "Integer32"
_SecyIfAPAccessPCP_Object = MibTableColumn
secyIfAPAccessPCP = _SecyIfAPAccessPCP_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 9, 1, 2),
    _SecyIfAPAccessPCP_Type()
)
secyIfAPAccessPCP.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    secyIfAPAccessPCP.setStatus("current")
if mibBuilder.loadTexts:
    secyIfAPAccessPCP.setReference("IEEE 802.1AE Clause 10.5, 10.7.17")
if mibBuilder.loadTexts:
    secyIfAPAccessPCP.setDescription("The Access Priority Code Point for this SecY and User PCP. Defaults to the User PCP value. ")
_SecyTSCTable_Object = MibTable
secyTSCTable = _SecyTSCTable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 10)
)
if mibBuilder.loadTexts:
    secyTSCTable.setStatus("current")
if mibBuilder.loadTexts:
    secyTSCTable.setReference("IEEE 802.1AE Clause 7.1.2, 10.7.17, 10.7.20")
if mibBuilder.loadTexts:
    secyTSCTable.setDescription("A table of entries for each SecY's traffic class SCs.")
_SecyTSCEntry_Object = MibTableRow
secyTSCEntry = _SecyTSCEntry_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 10, 1)
)
secyTSCEntry.setIndexNames(
    (0, "IEEE8021-SECY-MIB", "secyIfInterfaceIndex"),
    (0, "IEEE8021-SECY-MIB", "secyTSCI"),
)
if mibBuilder.loadTexts:
    secyTSCEntry.setStatus("current")
if mibBuilder.loadTexts:
    secyTSCEntry.setDescription("An entry with transmit SC information for one of the system's SecYs and one of its traffic classes.")
_SecyTSCI_Type = SecySCI
_SecyTSCI_Object = MibTableColumn
secyTSCI = _SecyTSCI_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 10, 1, 1),
    _SecyTSCI_Type()
)
secyTSCI.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    secyTSCI.setStatus("current")
if mibBuilder.loadTexts:
    secyTSCI.setReference("IEEE 802.1AE Clause 7.1.2, 10.7.17, 10.7.20")
if mibBuilder.loadTexts:
    secyTSCI.setDescription("The SCI for the transmit SC for this SecY and traffic class.")


class _SecyTSCState_Type(Integer32):
    """Custom type secyTSCState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("inUse", 1),
          ("notInUse", 2))
    )


_SecyTSCState_Type.__name__ = "Integer32"
_SecyTSCState_Object = MibTableColumn
secyTSCState = _SecyTSCState_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 10, 1, 2),
    _SecyTSCState_Type()
)
secyTSCState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTSCState.setStatus("current")
if mibBuilder.loadTexts:
    secyTSCState.setReference("IEEE 802.1AE Clause 10.7.20")
if mibBuilder.loadTexts:
    secyTSCState.setDescription("The state of the transmit SC for this SecY and traffic class. inUse(1) : one or more SAs for the traffic class SC are in use. notInUse(2) : no SAs for the traffic class SC are in use.")
_SecyTSCEncodingSA_Type = RowPointer
_SecyTSCEncodingSA_Object = MibTableColumn
secyTSCEncodingSA = _SecyTSCEncodingSA_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 10, 1, 3),
    _SecyTSCEncodingSA_Type()
)
secyTSCEncodingSA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTSCEncodingSA.setStatus("current")
if mibBuilder.loadTexts:
    secyTSCEncodingSA.setReference("IEEE 802.1AE Clause 10.5.1, 10.7.21")
if mibBuilder.loadTexts:
    secyTSCEncodingSA.setDescription("The SA currently used to encode the SecTAG for frames awaiting transmission. The row pointer will point to an entry in the secyTxSATable. If no such information is available, the value shall be the OBJECT IDENTIFIER { 0 0 }.")
_SecyTSCCreatedTime_Type = TimeStamp
_SecyTSCCreatedTime_Object = MibTableColumn
secyTSCCreatedTime = _SecyTSCCreatedTime_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 10, 1, 4),
    _SecyTSCCreatedTime_Type()
)
secyTSCCreatedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTSCCreatedTime.setStatus("current")
if mibBuilder.loadTexts:
    secyTSCCreatedTime.setReference("IEEE 802.1AE Clause 10.7.21")
if mibBuilder.loadTexts:
    secyTSCCreatedTime.setDescription("The system time when this transmitting SC was created.")
_SecyTSCStartedTime_Type = TimeStamp
_SecyTSCStartedTime_Object = MibTableColumn
secyTSCStartedTime = _SecyTSCStartedTime_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 10, 1, 5),
    _SecyTSCStartedTime_Type()
)
secyTSCStartedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTSCStartedTime.setStatus("current")
if mibBuilder.loadTexts:
    secyTSCStartedTime.setReference("IEEE 802.1AE Clause 10.7.21")
if mibBuilder.loadTexts:
    secyTSCStartedTime.setDescription("The system time when this transmitting SC last started transmitting MACsec frames.")
_SecyTSCStoppedTime_Type = TimeStamp
_SecyTSCStoppedTime_Object = MibTableColumn
secyTSCStoppedTime = _SecyTSCStoppedTime_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 10, 1, 6),
    _SecyTSCStoppedTime_Type()
)
secyTSCStoppedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTSCStoppedTime.setStatus("current")
if mibBuilder.loadTexts:
    secyTSCStoppedTime.setReference("IEEE 802.1AE Clause 10.7.21")
if mibBuilder.loadTexts:
    secyTSCStoppedTime.setDescription("The system time when this transmitting SC last stopped transmitting MACsec frames.")
_SecyTSATable_Object = MibTable
secyTSATable = _SecyTSATable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 11)
)
if mibBuilder.loadTexts:
    secyTSATable.setStatus("current")
if mibBuilder.loadTexts:
    secyTSATable.setReference("IEEE 802.1AE Clause 10.7.22, Table 13-2")
if mibBuilder.loadTexts:
    secyTSATable.setDescription("A table with an entry for each transmit SA for each of the system's SecYs.")
_SecyTSAEntry_Object = MibTableRow
secyTSAEntry = _SecyTSAEntry_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 11, 1)
)
secyTSAEntry.setIndexNames(
    (0, "IEEE8021-SECY-MIB", "secyIfInterfaceIndex"),
    (0, "IEEE8021-SECY-MIB", "secyTSCI"),
    (0, "IEEE8021-SECY-MIB", "secyTSA"),
)
if mibBuilder.loadTexts:
    secyTSAEntry.setStatus("current")
if mibBuilder.loadTexts:
    secyTSAEntry.setDescription("An entry for a transmit SA.")
_SecyTSA_Type = SecyAN
_SecyTSA_Object = MibTableColumn
secyTSA = _SecyTSA_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 11, 1, 1),
    _SecyTSA_Type()
)
secyTSA.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    secyTSA.setStatus("current")
if mibBuilder.loadTexts:
    secyTSA.setReference("IEEE 802.1AE Clause 10.7.22")
if mibBuilder.loadTexts:
    secyTSA.setDescription("The association number (AN) for this transmit SA.")


class _SecyTSAState_Type(Integer32):
    """Custom type secyTSAState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("inUse", 1),
          ("notInUse", 2))
    )


_SecyTSAState_Type.__name__ = "Integer32"
_SecyTSAState_Object = MibTableColumn
secyTSAState = _SecyTSAState_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 11, 1, 2),
    _SecyTSAState_Type()
)
secyTSAState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTSAState.setStatus("current")
if mibBuilder.loadTexts:
    secyTSAState.setReference("IEEE 802.1AE Clause 10.7.23")
if mibBuilder.loadTexts:
    secyTSAState.setDescription("The current status of the transmit SA. inUse(1) : this SA is in use. notInUse(2) : this SA is not in use.")
_SecyTSANextXPN_Type = Counter64
_SecyTSANextXPN_Object = MibTableColumn
secyTSANextXPN = _SecyTSANextXPN_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 11, 1, 3),
    _SecyTSANextXPN_Type()
)
secyTSANextXPN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTSANextXPN.setStatus("current")
if mibBuilder.loadTexts:
    secyTSANextXPN.setReference("IEEE 802.1AE Clause 10.5, 10.7.23")
if mibBuilder.loadTexts:
    secyTSANextXPN.setDescription("The next packet number (PN) for this SA.")
_SecyTSAConfidentiality_Type = TruthValue
_SecyTSAConfidentiality_Object = MibTableColumn
secyTSAConfidentiality = _SecyTSAConfidentiality_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 11, 1, 4),
    _SecyTSAConfidentiality_Type()
)
secyTSAConfidentiality.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTSAConfidentiality.setStatus("current")
if mibBuilder.loadTexts:
    secyTSAConfidentiality.setReference("IEEE 802.1AE Clause 10.7.23")
if mibBuilder.loadTexts:
    secyTSAConfidentiality.setDescription("True if the SA provides confidentiality as well as integrity for transmitted frames.")


class _SecyTSAKeyIdentifier_Type(SnmpAdminString):
    """Custom type secyTSAKeyIdentifier based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_SecyTSAKeyIdentifier_Type.__name__ = "SnmpAdminString"
_SecyTSAKeyIdentifier_Object = MibTableColumn
secyTSAKeyIdentifier = _SecyTSAKeyIdentifier_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 11, 1, 5),
    _SecyTSAKeyIdentifier_Type()
)
secyTSAKeyIdentifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTSAKeyIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    secyTSAKeyIdentifier.setReference("IEEE 802.1X, IEEE 802.1AE Clause 10.7.23")
if mibBuilder.loadTexts:
    secyTSAKeyIdentifier.setDescription("The Key Identifier (KI) for the SAK for this SA.")
_SecyTSASSCI_Type = Integer32
_SecyTSASSCI_Object = MibTableColumn
secyTSASSCI = _SecyTSASSCI_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 11, 1, 6),
    _SecyTSASSCI_Type()
)
secyTSASSCI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTSASSCI.setStatus("current")
if mibBuilder.loadTexts:
    secyTSASSCI.setReference("IEEE 802.1X, IEEE 802.1AE Clause 10.7.23")
if mibBuilder.loadTexts:
    secyTSASSCI.setDescription("The SSCI for this SA, 0 if an XPN Cipher Suite is not being used.")
_SecyTSACreatedTime_Type = TimeStamp
_SecyTSACreatedTime_Object = MibTableColumn
secyTSACreatedTime = _SecyTSACreatedTime_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 11, 1, 7),
    _SecyTSACreatedTime_Type()
)
secyTSACreatedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTSACreatedTime.setStatus("current")
if mibBuilder.loadTexts:
    secyTSACreatedTime.setReference("IEEE 802.1AE Clause 10.7.23")
if mibBuilder.loadTexts:
    secyTSACreatedTime.setDescription("The system time when this transmit SA was created.")
_SecyTSAStartedTime_Type = TimeStamp
_SecyTSAStartedTime_Object = MibTableColumn
secyTSAStartedTime = _SecyTSAStartedTime_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 11, 1, 8),
    _SecyTSAStartedTime_Type()
)
secyTSAStartedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTSAStartedTime.setStatus("current")
if mibBuilder.loadTexts:
    secyTSAStartedTime.setReference("IEEE 802.1AE Clause 10.7.23")
if mibBuilder.loadTexts:
    secyTSAStartedTime.setDescription("The system time when this transmit SA last started transmitting MACsec frames.")
_SecyTSAStoppedTime_Type = TimeStamp
_SecyTSAStoppedTime_Object = MibTableColumn
secyTSAStoppedTime = _SecyTSAStoppedTime_Object(
    (1, 0, 8802, 1, 1, 3, 1, 1, 11, 1, 9),
    _SecyTSAStoppedTime_Type()
)
secyTSAStoppedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTSAStoppedTime.setStatus("current")
if mibBuilder.loadTexts:
    secyTSAStoppedTime.setReference("IEEE 802.1AE Clause 10.7.23")
if mibBuilder.loadTexts:
    secyTSAStoppedTime.setDescription("The system time when this transmit SA last stopped transmitting MACsec frames.")
_SecyStatsMIBObjects_ObjectIdentity = ObjectIdentity
secyStatsMIBObjects = _SecyStatsMIBObjects_ObjectIdentity(
    (1, 0, 8802, 1, 1, 3, 1, 2)
)
_SecyTxSAStatsTable_Object = MibTable
secyTxSAStatsTable = _SecyTxSAStatsTable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 1)
)
if mibBuilder.loadTexts:
    secyTxSAStatsTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyTxSAStatsTable.setReference("IEEE 802.1AE Clause 10.7.18, figure 10-4")
if mibBuilder.loadTexts:
    secyTxSAStatsTable.setDescription("A table of statistics for each transmit SA for each of the system's SecYs.")
_SecyTxSAStatsEntry_Object = MibTableRow
secyTxSAStatsEntry = _SecyTxSAStatsEntry_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    secyTxSAStatsEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyTxSAStatsEntry.setDescription("An entry with statistics for a transmit SA. The AN that identifies an SA (for a given SC) and this corresponding entry can be reused. When creating the SA and before (re)using the entry, the SA counters are (re)set to 0. When the SA is stopped (secyTxSA notInuse) the counters will be stop incrementing. The secyTxSATable timestamps SA creation, start, and stop.")
_SecyTxSAStatsProtectedPkts_Type = Counter32
_SecyTxSAStatsProtectedPkts_Object = MibTableColumn
secyTxSAStatsProtectedPkts = _SecyTxSAStatsProtectedPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 1, 1, 1),
    _SecyTxSAStatsProtectedPkts_Type()
)
secyTxSAStatsProtectedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSAStatsProtectedPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyTxSAStatsProtectedPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyTxSAStatsProtectedPkts.setReference("IEEE 802.1AE Clause 10.7.18, figure 10-4")
if mibBuilder.loadTexts:
    secyTxSAStatsProtectedPkts.setDescription("The number of integrity protected but not encrypted packets for this transmit SA. Zero if secyTxSAConfidentiality is True, and one less than secyTxSANextPN otherwise.")
_SecyTxSAStatsEncryptedPkts_Type = Counter32
_SecyTxSAStatsEncryptedPkts_Object = MibTableColumn
secyTxSAStatsEncryptedPkts = _SecyTxSAStatsEncryptedPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 1, 1, 2),
    _SecyTxSAStatsEncryptedPkts_Type()
)
secyTxSAStatsEncryptedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSAStatsEncryptedPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyTxSAStatsEncryptedPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyTxSAStatsEncryptedPkts.setReference("IEEE 802.1AE Clause 10.7.18, Figure 10-4")
if mibBuilder.loadTexts:
    secyTxSAStatsEncryptedPkts.setDescription("The number of integrity protected and encrypted packets for this transmit SA. Zero if secyTxSAConfidentiality is False, and one less than secyTxSANextPN otherwise.")
_SecyTxSCStatsTable_Object = MibTable
secyTxSCStatsTable = _SecyTxSCStatsTable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 2)
)
if mibBuilder.loadTexts:
    secyTxSCStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSCStatsTable.setReference("IEEE 802.1AE Clause 10.7.18, 10.7.19, Figure 10-3")
if mibBuilder.loadTexts:
    secyTxSCStatsTable.setDescription("A table of statistics for each SecY's transmit SC.")
_SecyTxSCStatsEntry_Object = MibTableRow
secyTxSCStatsEntry = _SecyTxSCStatsEntry_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 2, 1)
)
if mibBuilder.loadTexts:
    secyTxSCStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSCStatsEntry.setDescription("An entry containing counts for a transmit SC. SA counters are reset when the SA's AN is reused, so these SC counts are a summation for all current and prior SAs belonging to the SC.")
_SecyTxSCStatsProtectedPkts_Type = Counter64
_SecyTxSCStatsProtectedPkts_Object = MibTableColumn
secyTxSCStatsProtectedPkts = _SecyTxSCStatsProtectedPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 2, 1, 1),
    _SecyTxSCStatsProtectedPkts_Type()
)
secyTxSCStatsProtectedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSCStatsProtectedPkts.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSCStatsProtectedPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyTxSCStatsProtectedPkts.setReference("IEEE 802.1AE Clause 10.7.18, Figure 10-3")
if mibBuilder.loadTexts:
    secyTxSCStatsProtectedPkts.setDescription("The number of integrity protected but not encrypted packets for this transmit SC.")
_SecyTxSCStatsEncryptedPkts_Type = Counter64
_SecyTxSCStatsEncryptedPkts_Object = MibTableColumn
secyTxSCStatsEncryptedPkts = _SecyTxSCStatsEncryptedPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 2, 1, 4),
    _SecyTxSCStatsEncryptedPkts_Type()
)
secyTxSCStatsEncryptedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSCStatsEncryptedPkts.setStatus("current")
if mibBuilder.loadTexts:
    secyTxSCStatsEncryptedPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyTxSCStatsEncryptedPkts.setReference("IEEE 802.1AE Clause 10.7.18, Figure 10-3")
if mibBuilder.loadTexts:
    secyTxSCStatsEncryptedPkts.setDescription("The number of integrity protected and encrypted packets for this transmit SC.")
_SecyTxSCStatsOctetsProtected_Type = Counter64
_SecyTxSCStatsOctetsProtected_Object = MibTableColumn
secyTxSCStatsOctetsProtected = _SecyTxSCStatsOctetsProtected_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 2, 1, 10),
    _SecyTxSCStatsOctetsProtected_Type()
)
secyTxSCStatsOctetsProtected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSCStatsOctetsProtected.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyTxSCStatsOctetsProtected.setUnits("Octets")
if mibBuilder.loadTexts:
    secyTxSCStatsOctetsProtected.setReference("IEEE 802.1AE Clause 10.7.19, Figure 10-3")
if mibBuilder.loadTexts:
    secyTxSCStatsOctetsProtected.setDescription("The number of plain text octets that are integrity protected but not encrypted for this transmit SC.")
_SecyTxSCStatsOctetsEncrypted_Type = Counter64
_SecyTxSCStatsOctetsEncrypted_Object = MibTableColumn
secyTxSCStatsOctetsEncrypted = _SecyTxSCStatsOctetsEncrypted_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 2, 1, 11),
    _SecyTxSCStatsOctetsEncrypted_Type()
)
secyTxSCStatsOctetsEncrypted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTxSCStatsOctetsEncrypted.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyTxSCStatsOctetsEncrypted.setUnits("Octets")
if mibBuilder.loadTexts:
    secyTxSCStatsOctetsEncrypted.setReference("IEEE 802.1AE Clause 10.7.19, Figure 10-3")
if mibBuilder.loadTexts:
    secyTxSCStatsOctetsEncrypted.setDescription("The number of plain text octets that are integrity protected and encrypted on the transmit SC.")
_SecyRxSAStatsTable_Object = MibTable
secyRxSAStatsTable = _SecyRxSAStatsTable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 3)
)
if mibBuilder.loadTexts:
    secyRxSAStatsTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyRxSAStatsTable.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyRxSAStatsTable.setDescription("A table that contains the statistics objects for each receiving SA in the MAC security entity.")
_SecyRxSAStatsEntry_Object = MibTableRow
secyRxSAStatsEntry = _SecyRxSAStatsEntry_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 3, 1)
)
if mibBuilder.loadTexts:
    secyRxSAStatsEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyRxSAStatsEntry.setDescription("An entry with statistics for a receive SA. The AN that identifies an SA (for a given SC) and this corresponding entry can be reused. When creating the SA and before (re)using the entry, the SA counters are (re)set to 0. When the SA is stopped (secyRxSA notInuse) the counters will be stop incrementing. The secyRxSATable timestamps SA creation, start, and stop.")
_SecyRxSAStatsUnusedSAPkts_Type = Counter32
_SecyRxSAStatsUnusedSAPkts_Object = MibTableColumn
secyRxSAStatsUnusedSAPkts = _SecyRxSAStatsUnusedSAPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 3, 1, 1),
    _SecyRxSAStatsUnusedSAPkts_Type()
)
secyRxSAStatsUnusedSAPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSAStatsUnusedSAPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyRxSAStatsUnusedSAPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyRxSAStatsUnusedSAPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyRxSAStatsUnusedSAPkts.setDescription("For this SA which is not currently in use, the number of received, unencrypted, packets with secyValidateFrames not in the strict mode.")
_SecyRxSAStatsNoUsingSAPkts_Type = Counter32
_SecyRxSAStatsNoUsingSAPkts_Object = MibTableColumn
secyRxSAStatsNoUsingSAPkts = _SecyRxSAStatsNoUsingSAPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 3, 1, 4),
    _SecyRxSAStatsNoUsingSAPkts_Type()
)
secyRxSAStatsNoUsingSAPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSAStatsNoUsingSAPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyRxSAStatsNoUsingSAPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyRxSAStatsNoUsingSAPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyRxSAStatsNoUsingSAPkts.setDescription("For this SA which is not currently in use, the number of received packets that have been discarded, and have either the packets encrypted or secyValidateFrames set to strict mode.")
_SecyRxSAStatsNotValidPkts_Type = Counter32
_SecyRxSAStatsNotValidPkts_Object = MibTableColumn
secyRxSAStatsNotValidPkts = _SecyRxSAStatsNotValidPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 3, 1, 13),
    _SecyRxSAStatsNotValidPkts_Type()
)
secyRxSAStatsNotValidPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSAStatsNotValidPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyRxSAStatsNotValidPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyRxSAStatsNotValidPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyRxSAStatsNotValidPkts.setDescription("For this SA, the number discarded packets with the condition that the packets are not valid and one of the following conditions are true: either secyValidateFrames in strict mode or the packets encrypted.")
_SecyRxSAStatsInvalidPkts_Type = Counter32
_SecyRxSAStatsInvalidPkts_Object = MibTableColumn
secyRxSAStatsInvalidPkts = _SecyRxSAStatsInvalidPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 3, 1, 16),
    _SecyRxSAStatsInvalidPkts_Type()
)
secyRxSAStatsInvalidPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSAStatsInvalidPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyRxSAStatsInvalidPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyRxSAStatsInvalidPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyRxSAStatsInvalidPkts.setDescription("For this SA, the number of packets with the condition that the packets are not valid and secyValidateFrames is in check mode.")
_SecyRxSAStatsOKPkts_Type = Counter32
_SecyRxSAStatsOKPkts_Object = MibTableColumn
secyRxSAStatsOKPkts = _SecyRxSAStatsOKPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 3, 1, 25),
    _SecyRxSAStatsOKPkts_Type()
)
secyRxSAStatsOKPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSAStatsOKPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyRxSAStatsOKPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyRxSAStatsOKPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyRxSAStatsOKPkts.setDescription("For this SA, the number of validated packets.")
_SecyRxSCStatsTable_Object = MibTable
secyRxSCStatsTable = _SecyRxSCStatsTable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 4)
)
if mibBuilder.loadTexts:
    secyRxSCStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSCStatsTable.setReference("IEEE 802.1AE Clause 10.7.9, 10.7.10, Figure 10-4")
if mibBuilder.loadTexts:
    secyRxSCStatsTable.setDescription("A table of statistics for each receive SC for each of the system's SecYs.")
_SecyRxSCStatsEntry_Object = MibTableRow
secyRxSCStatsEntry = _SecyRxSCStatsEntry_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 4, 1)
)
if mibBuilder.loadTexts:
    secyRxSCStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSCStatsEntry.setDescription("An entry containing counts for a receive SC. SA counters are reset when the SA's AN is reused, so these SC counts are a summation for all current and prior SAs belonging to the SC.")
_SecyRxSCStatsUnusedSAPkts_Type = Counter64
_SecyRxSCStatsUnusedSAPkts_Object = MibTableColumn
secyRxSCStatsUnusedSAPkts = _SecyRxSCStatsUnusedSAPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 4, 1, 1),
    _SecyRxSCStatsUnusedSAPkts_Type()
)
secyRxSCStatsUnusedSAPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSCStatsUnusedSAPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyRxSCStatsUnusedSAPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyRxSCStatsUnusedSAPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyRxSCStatsUnusedSAPkts.setDescription("The sum of secyRxSAStatsUnusedSAPkts counts for all current and prior SAs belonging to this SC.")
_SecyRxSCStatsNoUsingSAPkts_Type = Counter64
_SecyRxSCStatsNoUsingSAPkts_Object = MibTableColumn
secyRxSCStatsNoUsingSAPkts = _SecyRxSCStatsNoUsingSAPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 4, 1, 2),
    _SecyRxSCStatsNoUsingSAPkts_Type()
)
secyRxSCStatsNoUsingSAPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSCStatsNoUsingSAPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyRxSCStatsNoUsingSAPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyRxSCStatsNoUsingSAPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyRxSCStatsNoUsingSAPkts.setDescription("The sum of secyRxSAStatsNoUsingSAPkts counts for all current and prior SAs belonging to this SC.")
_SecyRxSCStatsLatePkts_Type = Counter64
_SecyRxSCStatsLatePkts_Object = MibTableColumn
secyRxSCStatsLatePkts = _SecyRxSCStatsLatePkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 4, 1, 3),
    _SecyRxSCStatsLatePkts_Type()
)
secyRxSCStatsLatePkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSCStatsLatePkts.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSCStatsLatePkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyRxSCStatsLatePkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyRxSCStatsLatePkts.setDescription("The number of packets discarded, for this SC, because the the received PN was lower than the lowest acceptable PN (secyRxSALowestXPN) and secyIfReplayProtectEnable was true.")
_SecyRxSCStatsNotValidPkts_Type = Counter64
_SecyRxSCStatsNotValidPkts_Object = MibTableColumn
secyRxSCStatsNotValidPkts = _SecyRxSCStatsNotValidPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 4, 1, 4),
    _SecyRxSCStatsNotValidPkts_Type()
)
secyRxSCStatsNotValidPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSCStatsNotValidPkts.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSCStatsNotValidPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyRxSCStatsNotValidPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyRxSCStatsNotValidPkts.setDescription("The number of packets discarded, for this SC, because validation failed and secyIfvalidateFrames was 'strict' or the data was encrypted (so the original frame could not be recovered).")
_SecyRxSCStatsInvalidPkts_Type = Counter64
_SecyRxSCStatsInvalidPkts_Object = MibTableColumn
secyRxSCStatsInvalidPkts = _SecyRxSCStatsInvalidPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 4, 1, 5),
    _SecyRxSCStatsInvalidPkts_Type()
)
secyRxSCStatsInvalidPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSCStatsInvalidPkts.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSCStatsInvalidPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyRxSCStatsInvalidPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyRxSCStatsInvalidPkts.setDescription("The number of packets, for this SC, that failed validation but could be received because secyIfvalidateFrames was 'check' and the data was not encrypted (so the original frame could be recovered).")
_SecyRxSCStatsDelayedPkts_Type = Counter64
_SecyRxSCStatsDelayedPkts_Object = MibTableColumn
secyRxSCStatsDelayedPkts = _SecyRxSCStatsDelayedPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 4, 1, 6),
    _SecyRxSCStatsDelayedPkts_Type()
)
secyRxSCStatsDelayedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSCStatsDelayedPkts.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSCStatsDelayedPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyRxSCStatsDelayedPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyRxSCStatsDelayedPkts.setDescription("The number of received packets, for this SC, with PN lower than the lowest acceptable PN (secyRxSALowestXPN) and secyIfReplayProtectEnable false.")
_SecyRxSCStatsUncheckedPkts_Type = Counter64
_SecyRxSCStatsUncheckedPkts_Object = MibTableColumn
secyRxSCStatsUncheckedPkts = _SecyRxSCStatsUncheckedPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 4, 1, 7),
    _SecyRxSCStatsUncheckedPkts_Type()
)
secyRxSCStatsUncheckedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSCStatsUncheckedPkts.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSCStatsUncheckedPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyRxSCStatsUncheckedPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyRxSCStatsUncheckedPkts.setDescription("The number of packets received for this SC, while secyValidateFrames was 'disabled'.")
_SecyRxSCStatsOKPkts_Type = Counter64
_SecyRxSCStatsOKPkts_Object = MibTableColumn
secyRxSCStatsOKPkts = _SecyRxSCStatsOKPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 4, 1, 8),
    _SecyRxSCStatsOKPkts_Type()
)
secyRxSCStatsOKPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSCStatsOKPkts.setStatus("current")
if mibBuilder.loadTexts:
    secyRxSCStatsOKPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyRxSCStatsOKPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyRxSCStatsOKPkts.setDescription("The number of packets received for this SC successfully validated and within the replay window.")
_SecyRxSCStatsOctetsValidated_Type = Counter64
_SecyRxSCStatsOctetsValidated_Object = MibTableColumn
secyRxSCStatsOctetsValidated = _SecyRxSCStatsOctetsValidated_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 4, 1, 9),
    _SecyRxSCStatsOctetsValidated_Type()
)
secyRxSCStatsOctetsValidated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSCStatsOctetsValidated.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyRxSCStatsOctetsValidated.setUnits("Octets")
if mibBuilder.loadTexts:
    secyRxSCStatsOctetsValidated.setReference("Deprecated, the secyIsStatsTable has per SecY counts for cryptographic performance management.")
if mibBuilder.loadTexts:
    secyRxSCStatsOctetsValidated.setDescription("The number of plaintext octets recovered from packets that were integrity protected but not encrypted.")
_SecyRxSCStatsOctetsDecrypted_Type = Counter64
_SecyRxSCStatsOctetsDecrypted_Object = MibTableColumn
secyRxSCStatsOctetsDecrypted = _SecyRxSCStatsOctetsDecrypted_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 4, 1, 10),
    _SecyRxSCStatsOctetsDecrypted_Type()
)
secyRxSCStatsOctetsDecrypted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyRxSCStatsOctetsDecrypted.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyRxSCStatsOctetsDecrypted.setUnits("Octets")
if mibBuilder.loadTexts:
    secyRxSCStatsOctetsDecrypted.setReference("Deprecated, the secyIsStatsTable has per SecY counts for cryptographic performance management.")
if mibBuilder.loadTexts:
    secyRxSCStatsOctetsDecrypted.setDescription("The number of plaintext octets recovered from packets that were integrity protected and encrypted.")
_SecyStatsTable_Object = MibTable
secyStatsTable = _SecyStatsTable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 5)
)
if mibBuilder.loadTexts:
    secyStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    secyStatsTable.setReference("IEEE 802.1AE Clause 10.7.9, 10.7.18, Figure 10-3, 10.5")
if mibBuilder.loadTexts:
    secyStatsTable.setDescription("A table of statistics for each of the system's SecYs.")
_SecyStatsEntry_Object = MibTableRow
secyStatsEntry = _SecyStatsEntry_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 5, 1)
)
if mibBuilder.loadTexts:
    secyStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    secyStatsEntry.setDescription("An entry containing counts for a SecY.")
_SecyStatsTxUntaggedPkts_Type = Counter64
_SecyStatsTxUntaggedPkts_Object = MibTableColumn
secyStatsTxUntaggedPkts = _SecyStatsTxUntaggedPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 5, 1, 1),
    _SecyStatsTxUntaggedPkts_Type()
)
secyStatsTxUntaggedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyStatsTxUntaggedPkts.setStatus("current")
if mibBuilder.loadTexts:
    secyStatsTxUntaggedPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyStatsTxUntaggedPkts.setReference("IEEE 802.1AE Clause 10.7.18, Figure 10-3")
if mibBuilder.loadTexts:
    secyStatsTxUntaggedPkts.setDescription("The number of packets transmitted without a SecTAG because secyProtectFramesEnable is configured false.")
_SecyStatsTxTooLongPkts_Type = Counter64
_SecyStatsTxTooLongPkts_Object = MibTableColumn
secyStatsTxTooLongPkts = _SecyStatsTxTooLongPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 5, 1, 2),
    _SecyStatsTxTooLongPkts_Type()
)
secyStatsTxTooLongPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyStatsTxTooLongPkts.setStatus("current")
if mibBuilder.loadTexts:
    secyStatsTxTooLongPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyStatsTxTooLongPkts.setReference("IEEE 802.1AE Clause 10.7.18, Figure 10-3")
if mibBuilder.loadTexts:
    secyStatsTxTooLongPkts.setDescription("The number of transmit packets discarded because their length is greater than the ifMtu of the Common Port.")
_SecyStatsRxUntaggedPkts_Type = Counter64
_SecyStatsRxUntaggedPkts_Object = MibTableColumn
secyStatsRxUntaggedPkts = _SecyStatsRxUntaggedPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 5, 1, 3),
    _SecyStatsRxUntaggedPkts_Type()
)
secyStatsRxUntaggedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyStatsRxUntaggedPkts.setStatus("current")
if mibBuilder.loadTexts:
    secyStatsRxUntaggedPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyStatsRxUntaggedPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyStatsRxUntaggedPkts.setDescription("The number of packets without the MACsec tag (SecTAG) received while secyValidateFrames was not 'strict'.")
_SecyStatsRxNoTagPkts_Type = Counter64
_SecyStatsRxNoTagPkts_Object = MibTableColumn
secyStatsRxNoTagPkts = _SecyStatsRxNoTagPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 5, 1, 4),
    _SecyStatsRxNoTagPkts_Type()
)
secyStatsRxNoTagPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyStatsRxNoTagPkts.setStatus("current")
if mibBuilder.loadTexts:
    secyStatsRxNoTagPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyStatsRxNoTagPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyStatsRxNoTagPkts.setDescription("The number of received packets without a SecTAG discarded because secyValidateFrames was 'strict'.")
_SecyStatsRxBadTagPkts_Type = Counter64
_SecyStatsRxBadTagPkts_Object = MibTableColumn
secyStatsRxBadTagPkts = _SecyStatsRxBadTagPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 5, 1, 5),
    _SecyStatsRxBadTagPkts_Type()
)
secyStatsRxBadTagPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyStatsRxBadTagPkts.setStatus("current")
if mibBuilder.loadTexts:
    secyStatsRxBadTagPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyStatsRxBadTagPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyStatsRxBadTagPkts.setDescription("The number of received packets discarded with an invalid SecTAG, zero value PN, or invalid ICV.")
_SecyStatsRxUnknownSCIPkts_Type = Counter64
_SecyStatsRxUnknownSCIPkts_Object = MibTableColumn
secyStatsRxUnknownSCIPkts = _SecyStatsRxUnknownSCIPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 5, 1, 6),
    _SecyStatsRxUnknownSCIPkts_Type()
)
secyStatsRxUnknownSCIPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyStatsRxUnknownSCIPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyStatsRxUnknownSCIPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyStatsRxUnknownSCIPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyStatsRxUnknownSCIPkts.setDescription("The number of received packets with an unknown SCI.")
_SecyStatsRxNoSCIPkts_Type = Counter64
_SecyStatsRxNoSCIPkts_Object = MibTableColumn
secyStatsRxNoSCIPkts = _SecyStatsRxNoSCIPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 5, 1, 7),
    _SecyStatsRxNoSCIPkts_Type()
)
secyStatsRxNoSCIPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyStatsRxNoSCIPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyStatsRxNoSCIPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyStatsRxNoSCIPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyStatsRxNoSCIPkts.setDescription("The number of discarded packets with an unknown SCI.")
_SecyStatsRxOverrunPkts_Type = Counter64
_SecyStatsRxOverrunPkts_Object = MibTableColumn
secyStatsRxOverrunPkts = _SecyStatsRxOverrunPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 5, 1, 8),
    _SecyStatsRxOverrunPkts_Type()
)
secyStatsRxOverrunPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyStatsRxOverrunPkts.setStatus("current")
if mibBuilder.loadTexts:
    secyStatsRxOverrunPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyStatsRxOverrunPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyStatsRxOverrunPkts.setDescription("The number of packets discarded because they exceeded cryptographic performance capabilities.")
_SecyStatsRxNoSAPkts_Type = Counter64
_SecyStatsRxNoSAPkts_Object = MibTableColumn
secyStatsRxNoSAPkts = _SecyStatsRxNoSAPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 5, 1, 9),
    _SecyStatsRxNoSAPkts_Type()
)
secyStatsRxNoSAPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyStatsRxNoSAPkts.setStatus("current")
if mibBuilder.loadTexts:
    secyStatsRxNoSAPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyStatsRxNoSAPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyStatsRxNoSAPkts.setDescription("The number of received packets with an unknown SCI or for an unused SA.")
_SecyStatsRxNoSAErrorPkts_Type = Counter64
_SecyStatsRxNoSAErrorPkts_Object = MibTableColumn
secyStatsRxNoSAErrorPkts = _SecyStatsRxNoSAErrorPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 5, 1, 10),
    _SecyStatsRxNoSAErrorPkts_Type()
)
secyStatsRxNoSAErrorPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyStatsRxNoSAErrorPkts.setStatus("current")
if mibBuilder.loadTexts:
    secyStatsRxNoSAErrorPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyStatsRxNoSAErrorPkts.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyStatsRxNoSAErrorPkts.setDescription("The number of packets discarded because the received SCI is unknown or the SA is not in use.")
_SecyStatsTxOctetsProtected_Type = Counter64
_SecyStatsTxOctetsProtected_Object = MibTableColumn
secyStatsTxOctetsProtected = _SecyStatsTxOctetsProtected_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 5, 1, 11),
    _SecyStatsTxOctetsProtected_Type()
)
secyStatsTxOctetsProtected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyStatsTxOctetsProtected.setStatus("current")
if mibBuilder.loadTexts:
    secyStatsTxOctetsProtected.setUnits("Octets")
if mibBuilder.loadTexts:
    secyStatsTxOctetsProtected.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyStatsTxOctetsProtected.setDescription("The number of plain text octets integrity protected but not encrypted in transmitted frames.")
_SecyStatsTxOctetsEncrypted_Type = Counter64
_SecyStatsTxOctetsEncrypted_Object = MibTableColumn
secyStatsTxOctetsEncrypted = _SecyStatsTxOctetsEncrypted_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 5, 1, 12),
    _SecyStatsTxOctetsEncrypted_Type()
)
secyStatsTxOctetsEncrypted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyStatsTxOctetsEncrypted.setStatus("current")
if mibBuilder.loadTexts:
    secyStatsTxOctetsEncrypted.setUnits("Octets")
if mibBuilder.loadTexts:
    secyStatsTxOctetsEncrypted.setReference("IEEE 802.1AE Clause 10.7.9, Figure 10-4")
if mibBuilder.loadTexts:
    secyStatsTxOctetsEncrypted.setDescription("The number of plain text octets integrity protected and encrypted in transmitted frames.")
_SecyStatsRxOctetsValidated_Type = Counter64
_SecyStatsRxOctetsValidated_Object = MibTableColumn
secyStatsRxOctetsValidated = _SecyStatsRxOctetsValidated_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 5, 1, 13),
    _SecyStatsRxOctetsValidated_Type()
)
secyStatsRxOctetsValidated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyStatsRxOctetsValidated.setStatus("current")
if mibBuilder.loadTexts:
    secyStatsRxOctetsValidated.setUnits("Octets")
if mibBuilder.loadTexts:
    secyStatsRxOctetsValidated.setReference("IEEE 802.1AE Clause 10.6.3, Figure 10-3")
if mibBuilder.loadTexts:
    secyStatsRxOctetsValidated.setDescription("The number of plaintext octets recovered from packets that were integrity protected but not encrypted.")
_SecyStatsRxOctetsDecrypted_Type = Counter64
_SecyStatsRxOctetsDecrypted_Object = MibTableColumn
secyStatsRxOctetsDecrypted = _SecyStatsRxOctetsDecrypted_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 5, 1, 14),
    _SecyStatsRxOctetsDecrypted_Type()
)
secyStatsRxOctetsDecrypted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyStatsRxOctetsDecrypted.setStatus("current")
if mibBuilder.loadTexts:
    secyStatsRxOctetsDecrypted.setUnits("Octets")
if mibBuilder.loadTexts:
    secyStatsRxOctetsDecrypted.setReference("IEEE 802.1AE Clause 10.6.3, Figure 10-3")
if mibBuilder.loadTexts:
    secyStatsRxOctetsDecrypted.setDescription("The number of plaintext octets recovered from packets that were integrity protected and encrypted.")
_SecyTSCStatsTable_Object = MibTable
secyTSCStatsTable = _SecyTSCStatsTable_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 12)
)
if mibBuilder.loadTexts:
    secyTSCStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    secyTSCStatsTable.setReference("IEEE 802.1AE Clause 10.7.18, 10.7.19, Figure 10-3")
if mibBuilder.loadTexts:
    secyTSCStatsTable.setDescription("A table of statistics for each SecY's transmit SCs.")
_SecyTSCStatsEntry_Object = MibTableRow
secyTSCStatsEntry = _SecyTSCStatsEntry_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 12, 1)
)
if mibBuilder.loadTexts:
    secyTSCStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    secyTSCStatsEntry.setDescription("A entry containing counts for a transmit SC, since SA counters are reset when the SA's AN is reused these are a summation for all current and prior SAs belonging to the SC.")
_SecyTSCStatsProtectedPkts_Type = Counter64
_SecyTSCStatsProtectedPkts_Object = MibTableColumn
secyTSCStatsProtectedPkts = _SecyTSCStatsProtectedPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 12, 1, 1),
    _SecyTSCStatsProtectedPkts_Type()
)
secyTSCStatsProtectedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTSCStatsProtectedPkts.setStatus("current")
if mibBuilder.loadTexts:
    secyTSCStatsProtectedPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyTSCStatsProtectedPkts.setReference("IEEE 802.1AE Clause 10.7.18, Figure 10-3")
if mibBuilder.loadTexts:
    secyTSCStatsProtectedPkts.setDescription("The number of integrity protected but not encrypted packets for this transmit SC.")
_SecyTSCStatsEncryptedPkts_Type = Counter64
_SecyTSCStatsEncryptedPkts_Object = MibTableColumn
secyTSCStatsEncryptedPkts = _SecyTSCStatsEncryptedPkts_Object(
    (1, 0, 8802, 1, 1, 3, 1, 2, 12, 1, 2),
    _SecyTSCStatsEncryptedPkts_Type()
)
secyTSCStatsEncryptedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    secyTSCStatsEncryptedPkts.setStatus("current")
if mibBuilder.loadTexts:
    secyTSCStatsEncryptedPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    secyTSCStatsEncryptedPkts.setReference("IEEE 802.1AE Clause 10.7.18, Figure 10-3")
if mibBuilder.loadTexts:
    secyTSCStatsEncryptedPkts.setDescription("The number of integrity protected and encrypted packets for this transmit SC.")
_SecyMIBConformance_ObjectIdentity = ObjectIdentity
secyMIBConformance = _SecyMIBConformance_ObjectIdentity(
    (1, 0, 8802, 1, 1, 3, 2)
)
_SecyMIBCompliances_ObjectIdentity = ObjectIdentity
secyMIBCompliances = _SecyMIBCompliances_ObjectIdentity(
    (1, 0, 8802, 1, 1, 3, 2, 1)
)
_SecyMIBGroups_ObjectIdentity = ObjectIdentity
secyMIBGroups = _SecyMIBGroups_ObjectIdentity(
    (1, 0, 8802, 1, 1, 3, 2, 2)
)
secyTxSAEntry.registerAugmentions(
    ("IEEE8021-SECY-MIB",
     "secyTxSAStatsEntry")
)
secyTxSAStatsEntry.setIndexNames(*secyTxSAEntry.getIndexNames())
secyTxSCEntry.registerAugmentions(
    ("IEEE8021-SECY-MIB",
     "secyTxSCStatsEntry")
)
secyTxSCStatsEntry.setIndexNames(*secyTxSCEntry.getIndexNames())
secyRxSAEntry.registerAugmentions(
    ("IEEE8021-SECY-MIB",
     "secyRxSAStatsEntry")
)
secyRxSAStatsEntry.setIndexNames(*secyRxSAEntry.getIndexNames())
secyRxSCEntry.registerAugmentions(
    ("IEEE8021-SECY-MIB",
     "secyRxSCStatsEntry")
)
secyRxSCStatsEntry.setIndexNames(*secyRxSCEntry.getIndexNames())
secyIfEntry.registerAugmentions(
    ("IEEE8021-SECY-MIB",
     "secyStatsEntry")
)
secyStatsEntry.setIndexNames(*secyIfEntry.getIndexNames())
secyTSCEntry.registerAugmentions(
    ("IEEE8021-SECY-MIB",
     "secyTSCStatsEntry")
)
secyTSCStatsEntry.setIndexNames(*secyTSCEntry.getIndexNames())

# Managed Objects groups

secyIfCtrlGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 1)
)
secyIfCtrlGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyIfMaxPeerSCs"),
        ("IEEE8021-SECY-MIB", "secyIfRxMaxKeys"),
        ("IEEE8021-SECY-MIB", "secyIfTxMaxKeys"),
        ("IEEE8021-SECY-MIB", "secyIfProtectFramesEnable"),
        ("IEEE8021-SECY-MIB", "secyIfValidateFrames"),
        ("IEEE8021-SECY-MIB", "secyIfReplayProtectEnable"),
        ("IEEE8021-SECY-MIB", "secyIfReplayProtectWindow"),
        ("IEEE8021-SECY-MIB", "secyIfCurrentCipherSuite"),
        ("IEEE8021-SECY-MIB", "secyIfAdminPt2PtMAC"),
        ("IEEE8021-SECY-MIB", "secyIfOperPt2PtMAC"),
        ("IEEE8021-SECY-MIB", "secyIfIncludeSCIEnable"),
        ("IEEE8021-SECY-MIB", "secyIfUseESEnable"),
        ("IEEE8021-SECY-MIB", "secyIfUseSCBEnable"))
)
if mibBuilder.loadTexts:
    secyIfCtrlGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyIfCtrlGroup.setDescription("SecY service management (secyIfTable) objects.")

secyTxSCGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 2)
)
secyTxSCGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyTxSCI"),
        ("IEEE8021-SECY-MIB", "secyTxSCState"),
        ("IEEE8021-SECY-MIB", "secyTxSCEncodingSA"),
        ("IEEE8021-SECY-MIB", "secyTxSCEncipheringSA"),
        ("IEEE8021-SECY-MIB", "secyTxSCCreatedTime"),
        ("IEEE8021-SECY-MIB", "secyTxSCStartedTime"),
        ("IEEE8021-SECY-MIB", "secyTxSCStoppedTime"))
)
if mibBuilder.loadTexts:
    secyTxSCGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyTxSCGroup.setDescription("Transmit SC management objects (for systems without traffic class SC capabilities).")

secyTxSAGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 3)
)
secyTxSAGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyTxSAState"),
        ("IEEE8021-SECY-MIB", "secyTxSANextPN"),
        ("IEEE8021-SECY-MIB", "secyTxSAConfidentiality"),
        ("IEEE8021-SECY-MIB", "secyTxSASAKUnchanged"),
        ("IEEE8021-SECY-MIB", "secyTxSACreatedTime"),
        ("IEEE8021-SECY-MIB", "secyTxSAStartedTime"),
        ("IEEE8021-SECY-MIB", "secyTxSAStoppedTime"))
)
if mibBuilder.loadTexts:
    secyTxSAGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyTxSAGroup.setDescription("Transmit SA management objects (for systems without traffic class SC capabilities).")

secyRxSCGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 4)
)
secyRxSCGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyRxSCState"),
        ("IEEE8021-SECY-MIB", "secyRxSCCurrentSA"),
        ("IEEE8021-SECY-MIB", "secyRxSCCreatedTime"),
        ("IEEE8021-SECY-MIB", "secyRxSCStartedTime"),
        ("IEEE8021-SECY-MIB", "secyRxSCStoppedTime"))
)
if mibBuilder.loadTexts:
    secyRxSCGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyRxSCGroup.setDescription("Receive SC management objects.")

secyRxSAGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 5)
)
secyRxSAGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyRxSAState"),
        ("IEEE8021-SECY-MIB", "secyRxSANextPN"),
        ("IEEE8021-SECY-MIB", "secyRxSASAKUnchanged"),
        ("IEEE8021-SECY-MIB", "secyRxSACreatedTime"),
        ("IEEE8021-SECY-MIB", "secyRxSAStartedTime"),
        ("IEEE8021-SECY-MIB", "secyRxSAStoppedTime"))
)
if mibBuilder.loadTexts:
    secyRxSAGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyRxSAGroup.setDescription("Receive SA management objects.")

secyCipherSuiteGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 6)
)
secyCipherSuiteGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyCipherSuiteId"),
        ("IEEE8021-SECY-MIB", "secyCipherSuiteName"),
        ("IEEE8021-SECY-MIB", "secyCipherSuiteCapability"),
        ("IEEE8021-SECY-MIB", "secyCipherSuiteProtection"),
        ("IEEE8021-SECY-MIB", "secyCipherSuiteProtectionOffset"),
        ("IEEE8021-SECY-MIB", "secyCipherSuiteDataLengthChange"),
        ("IEEE8021-SECY-MIB", "secyCipherSuiteICVLength"),
        ("IEEE8021-SECY-MIB", "secyCipherSuiteRowStatus"))
)
if mibBuilder.loadTexts:
    secyCipherSuiteGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyCipherSuiteGroup.setDescription("Cipher Suite information objects.")

secyTxSAStatsGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 7)
)
secyTxSAStatsGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyTxSAStatsProtectedPkts"),
        ("IEEE8021-SECY-MIB", "secyTxSAStatsEncryptedPkts"))
)
if mibBuilder.loadTexts:
    secyTxSAStatsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyTxSAStatsGroup.setDescription("Transmit SA statistics objects.")

secyRxSAStatsGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 8)
)
secyRxSAStatsGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyRxSAStatsUnusedSAPkts"),
        ("IEEE8021-SECY-MIB", "secyRxSAStatsNoUsingSAPkts"),
        ("IEEE8021-SECY-MIB", "secyRxSAStatsNotValidPkts"),
        ("IEEE8021-SECY-MIB", "secyRxSAStatsInvalidPkts"),
        ("IEEE8021-SECY-MIB", "secyRxSAStatsOKPkts"))
)
if mibBuilder.loadTexts:
    secyRxSAStatsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyRxSAStatsGroup.setDescription("Receive SA statistics objects.")

secyTxSCStatsGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 9)
)
secyTxSCStatsGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyTxSCStatsProtectedPkts"),
        ("IEEE8021-SECY-MIB", "secyTxSCStatsEncryptedPkts"),
        ("IEEE8021-SECY-MIB", "secyTxSCStatsOctetsProtected"),
        ("IEEE8021-SECY-MIB", "secyTxSCStatsOctetsEncrypted"))
)
if mibBuilder.loadTexts:
    secyTxSCStatsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyTxSCStatsGroup.setDescription("Transmit SC statistics objects.")

secyRxSCStatsGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 10)
)
secyRxSCStatsGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyRxSCStatsUnusedSAPkts"),
        ("IEEE8021-SECY-MIB", "secyRxSCStatsNoUsingSAPkts"),
        ("IEEE8021-SECY-MIB", "secyRxSCStatsLatePkts"),
        ("IEEE8021-SECY-MIB", "secyRxSCStatsNotValidPkts"),
        ("IEEE8021-SECY-MIB", "secyRxSCStatsInvalidPkts"),
        ("IEEE8021-SECY-MIB", "secyRxSCStatsDelayedPkts"),
        ("IEEE8021-SECY-MIB", "secyRxSCStatsUncheckedPkts"),
        ("IEEE8021-SECY-MIB", "secyRxSCStatsOKPkts"),
        ("IEEE8021-SECY-MIB", "secyRxSCStatsOctetsValidated"),
        ("IEEE8021-SECY-MIB", "secyRxSCStatsOctetsDecrypted"))
)
if mibBuilder.loadTexts:
    secyRxSCStatsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyRxSCStatsGroup.setDescription("Receive SC statistics objects.")

secyStatsGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 11)
)
secyStatsGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyStatsTxUntaggedPkts"),
        ("IEEE8021-SECY-MIB", "secyStatsTxTooLongPkts"),
        ("IEEE8021-SECY-MIB", "secyStatsRxUntaggedPkts"),
        ("IEEE8021-SECY-MIB", "secyStatsRxNoTagPkts"),
        ("IEEE8021-SECY-MIB", "secyStatsRxBadTagPkts"),
        ("IEEE8021-SECY-MIB", "secyStatsRxUnknownSCIPkts"),
        ("IEEE8021-SECY-MIB", "secyStatsRxNoSCIPkts"),
        ("IEEE8021-SECY-MIB", "secyStatsRxOverrunPkts"))
)
if mibBuilder.loadTexts:
    secyStatsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    secyStatsGroup.setDescription("SecY statistics objects.")

secyIfGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 12)
)
secyIfGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyIfMaxPeerSCs"),
        ("IEEE8021-SECY-MIB", "secyIfRxMaxKeys"),
        ("IEEE8021-SECY-MIB", "secyIfTxMaxKeys"),
        ("IEEE8021-SECY-MIB", "secyIfProtectFramesEnable"),
        ("IEEE8021-SECY-MIB", "secyIfValidateFrames"),
        ("IEEE8021-SECY-MIB", "secyIfReplayProtectEnable"),
        ("IEEE8021-SECY-MIB", "secyIfReplayProtectWindow"),
        ("IEEE8021-SECY-MIB", "secyIfCurrentCipherSuite"),
        ("IEEE8021-SECY-MIB", "secyIfAdminPt2PtMAC"),
        ("IEEE8021-SECY-MIB", "secyIfOperPt2PtMAC"),
        ("IEEE8021-SECY-MIB", "secyIfIncludeSCIEnable"),
        ("IEEE8021-SECY-MIB", "secyIfUseESEnable"),
        ("IEEE8021-SECY-MIB", "secyIfUseSCBEnable"),
        ("IEEE8021-SECY-MIB", "secyIfSCI"),
        ("IEEE8021-SECY-MIB", "secyIfIncludingSCI"),
        ("IEEE8021-SECY-MIB", "secyIfMaxTSCs"))
)
if mibBuilder.loadTexts:
    secyIfGroup.setStatus("current")
if mibBuilder.loadTexts:
    secyIfGroup.setDescription("SecY service management (secyIfTable objects) for systems supporting traffic class SCs.")

secyIfCipherGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 13)
)
secyIfCipherGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyIfCipherImplemented"),
        ("IEEE8021-SECY-MIB", "secyIfCipherEnableUse"),
        ("IEEE8021-SECY-MIB", "secyIfCipherRqConfidentiality"))
)
if mibBuilder.loadTexts:
    secyIfCipherGroup.setStatus("current")
if mibBuilder.loadTexts:
    secyIfCipherGroup.setDescription("Cipher Suite use control (secyIfCipherTable objects).")

secyIfTCGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 14)
)
secyIfTCGroup.setObjects(
    ("IEEE8021-SECY-MIB", "secyIfTCTrafficClass")
)
if mibBuilder.loadTexts:
    secyIfTCGroup.setStatus("current")
if mibBuilder.loadTexts:
    secyIfTCGroup.setDescription("Traffic class control (secyIfTCTable).")

secyIfAPGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 15)
)
secyIfAPGroup.setObjects(
    ("IEEE8021-SECY-MIB", "secyIfAPAccessPCP")
)
if mibBuilder.loadTexts:
    secyIfAPGroup.setStatus("current")
if mibBuilder.loadTexts:
    secyIfAPGroup.setDescription("Access Priority Code Point control (secyIfAPTable).")

secyTSCGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 16)
)
secyTSCGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyTSCState"),
        ("IEEE8021-SECY-MIB", "secyTSCEncodingSA"),
        ("IEEE8021-SECY-MIB", "secyTSCCreatedTime"),
        ("IEEE8021-SECY-MIB", "secyTSCStartedTime"),
        ("IEEE8021-SECY-MIB", "secyTSCStoppedTime"))
)
if mibBuilder.loadTexts:
    secyTSCGroup.setStatus("current")
if mibBuilder.loadTexts:
    secyTSCGroup.setDescription("Transmit SC management (secyTSCTable objects) for systems supporting traffic class SCs.")

secyTSAGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 17)
)
secyTSAGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyTSAState"),
        ("IEEE8021-SECY-MIB", "secyTSANextXPN"),
        ("IEEE8021-SECY-MIB", "secyTSAConfidentiality"),
        ("IEEE8021-SECY-MIB", "secyTSAKeyIdentifier"),
        ("IEEE8021-SECY-MIB", "secyTSASSCI"),
        ("IEEE8021-SECY-MIB", "secyTSACreatedTime"),
        ("IEEE8021-SECY-MIB", "secyTSAStartedTime"),
        ("IEEE8021-SECY-MIB", "secyTSAStoppedTime"))
)
if mibBuilder.loadTexts:
    secyTSAGroup.setStatus("current")
if mibBuilder.loadTexts:
    secyTSAGroup.setDescription("Transmit SA management (secyTSATable objects) for systems supporting traffic class SCs.")

secyRSCGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 18)
)
secyRSCGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyRxSCState"),
        ("IEEE8021-SECY-MIB", "secyRxSCCreatedTime"),
        ("IEEE8021-SECY-MIB", "secyRxSCStartedTime"),
        ("IEEE8021-SECY-MIB", "secyRxSCStoppedTime"))
)
if mibBuilder.loadTexts:
    secyRSCGroup.setStatus("current")
if mibBuilder.loadTexts:
    secyRSCGroup.setDescription("Receive SC management (secyRxSCTable objects).")

secyRSAGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 19)
)
secyRSAGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyRxSAState"),
        ("IEEE8021-SECY-MIB", "secyRxSANextXPN"),
        ("IEEE8021-SECY-MIB", "secyRxSALowestXPN"),
        ("IEEE8021-SECY-MIB", "secyRxSAKeyIdentifier"),
        ("IEEE8021-SECY-MIB", "secyRxSASSCI"),
        ("IEEE8021-SECY-MIB", "secyRxSACreatedTime"),
        ("IEEE8021-SECY-MIB", "secyRxSAStartedTime"),
        ("IEEE8021-SECY-MIB", "secyRxSAStoppedTime"))
)
if mibBuilder.loadTexts:
    secyRSAGroup.setStatus("current")
if mibBuilder.loadTexts:
    secyRSAGroup.setDescription("Receive SA (secyRxSATable objects).")

secyIfStatsGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 20)
)
secyIfStatsGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyStatsTxUntaggedPkts"),
        ("IEEE8021-SECY-MIB", "secyStatsTxTooLongPkts"),
        ("IEEE8021-SECY-MIB", "secyStatsRxUntaggedPkts"),
        ("IEEE8021-SECY-MIB", "secyStatsRxNoTagPkts"),
        ("IEEE8021-SECY-MIB", "secyStatsRxBadTagPkts"),
        ("IEEE8021-SECY-MIB", "secyStatsRxNoSAPkts"),
        ("IEEE8021-SECY-MIB", "secyStatsRxNoSAErrorPkts"),
        ("IEEE8021-SECY-MIB", "secyStatsRxOverrunPkts"))
)
if mibBuilder.loadTexts:
    secyIfStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    secyIfStatsGroup.setDescription("SecY statistics (secyStatsTable objects).")

secyCipherInfoGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 21)
)
secyCipherInfoGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyCipherSuiteId"),
        ("IEEE8021-SECY-MIB", "secyCipherSuiteName"),
        ("IEEE8021-SECY-MIB", "secyCipherSuiteCapability"),
        ("IEEE8021-SECY-MIB", "secyCipherSuiteDataLengthChange"),
        ("IEEE8021-SECY-MIB", "secyCipherSuiteICVLength"))
)
if mibBuilder.loadTexts:
    secyCipherInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    secyCipherInfoGroup.setDescription("Cipher Suite implementation information (secyCipherSuiteTable objects).")

secyTSCStatsGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 22)
)
secyTSCStatsGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyTSCStatsProtectedPkts"),
        ("IEEE8021-SECY-MIB", "secyTSCStatsEncryptedPkts"))
)
if mibBuilder.loadTexts:
    secyTSCStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    secyTSCStatsGroup.setDescription("Transmit SC statistics (secyTSCStatsTable objects).")

secyRSCStatsGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 23)
)
secyRSCStatsGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyRxSCStatsLatePkts"),
        ("IEEE8021-SECY-MIB", "secyRxSCStatsNotValidPkts"),
        ("IEEE8021-SECY-MIB", "secyRxSCStatsInvalidPkts"),
        ("IEEE8021-SECY-MIB", "secyRxSCStatsDelayedPkts"),
        ("IEEE8021-SECY-MIB", "secyRxSCStatsUncheckedPkts"),
        ("IEEE8021-SECY-MIB", "secyRxSCStatsOKPkts"))
)
if mibBuilder.loadTexts:
    secyRSCStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    secyRSCStatsGroup.setDescription("Receive SC statistics (secyRxSCStatsTable objects).")

secyCipherStatsGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 3, 2, 2, 24)
)
secyCipherStatsGroup.setObjects(
      *(("IEEE8021-SECY-MIB", "secyStatsTxOctetsProtected"),
        ("IEEE8021-SECY-MIB", "secyStatsTxOctetsEncrypted"),
        ("IEEE8021-SECY-MIB", "secyStatsRxOctetsValidated"),
        ("IEEE8021-SECY-MIB", "secyStatsRxOctetsDecrypted"))
)
if mibBuilder.loadTexts:
    secyCipherStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    secyCipherStatsGroup.setDescription("Cipher Suite performance statistics (from secyStatsTable).")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

secyMIBCompliance = ModuleCompliance(
    (1, 0, 8802, 1, 1, 3, 2, 1, 1)
)
secyMIBCompliance.setObjects(
      *(("IEEE8021-SECY-MIB", "secyIfCtrlGroup"),
        ("IEEE8021-SECY-MIB", "secyTxSCGroup"),
        ("IEEE8021-SECY-MIB", "secyTxSAGroup"),
        ("IEEE8021-SECY-MIB", "secyRxSCGroup"),
        ("IEEE8021-SECY-MIB", "secyRxSAGroup"),
        ("IEEE8021-SECY-MIB", "secyCipherSuiteGroup"),
        ("IEEE8021-SECY-MIB", "secyTxSAStatsGroup"),
        ("IEEE8021-SECY-MIB", "secyTxSCStatsGroup"),
        ("IEEE8021-SECY-MIB", "secyRxSAStatsGroup"),
        ("IEEE8021-SECY-MIB", "secyRxSCStatsGroup"),
        ("IEEE8021-SECY-MIB", "secyStatsGroup"))
)
if mibBuilder.loadTexts:
    secyMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    secyMIBCompliance.setDescription("The compliance statement for the IEEE8021-SECY-MIB as specified in IEEE Std 802.1AE-2006.")

secyMIBTcCompliance = ModuleCompliance(
    (1, 0, 8802, 1, 1, 3, 2, 1, 2)
)
secyMIBTcCompliance.setObjects(
      *(("IF-MIB", "ifCounterDiscontinuityGroup"),
        ("IEEE8021-SECY-MIB", "secyIfGroup"),
        ("IEEE8021-SECY-MIB", "secyIfCipherGroup"),
        ("IEEE8021-SECY-MIB", "secyIfTCGroup"),
        ("IEEE8021-SECY-MIB", "secyIfAPGroup"),
        ("IEEE8021-SECY-MIB", "secyTSCGroup"),
        ("IEEE8021-SECY-MIB", "secyTSAGroup"),
        ("IEEE8021-SECY-MIB", "secyRSCGroup"),
        ("IEEE8021-SECY-MIB", "secyRSAGroup"),
        ("IEEE8021-SECY-MIB", "secyCipherInfoGroup"),
        ("IEEE8021-SECY-MIB", "secyCipherStatsGroup"),
        ("IEEE8021-SECY-MIB", "secyTSCStatsGroup"),
        ("IEEE8021-SECY-MIB", "secyRSCStatsGroup"),
        ("IEEE8021-SECY-MIB", "secyIfStatsGroup"))
)
if mibBuilder.loadTexts:
    secyMIBTcCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    secyMIBTcCompliance.setDescription("The compliance statement for an IEEE8021-SECY-MIB supporting traffic class transmit SCs, added by IEEE 802.1AEcg.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "IEEE8021-SECY-MIB",
    **{"SecySCI": SecySCI,
       "SecyAN": SecyAN,
       "ieee8021SecyMIB": ieee8021SecyMIB,
       "secyMIBNotifications": secyMIBNotifications,
       "secyMIBObjects": secyMIBObjects,
       "secyMgmtMIBObjects": secyMgmtMIBObjects,
       "secyIfTable": secyIfTable,
       "secyIfEntry": secyIfEntry,
       "secyIfInterfaceIndex": secyIfInterfaceIndex,
       "secyIfMaxPeerSCs": secyIfMaxPeerSCs,
       "secyIfRxMaxKeys": secyIfRxMaxKeys,
       "secyIfTxMaxKeys": secyIfTxMaxKeys,
       "secyIfProtectFramesEnable": secyIfProtectFramesEnable,
       "secyIfValidateFrames": secyIfValidateFrames,
       "secyIfReplayProtectEnable": secyIfReplayProtectEnable,
       "secyIfReplayProtectWindow": secyIfReplayProtectWindow,
       "secyIfCurrentCipherSuite": secyIfCurrentCipherSuite,
       "secyIfAdminPt2PtMAC": secyIfAdminPt2PtMAC,
       "secyIfOperPt2PtMAC": secyIfOperPt2PtMAC,
       "secyIfIncludeSCIEnable": secyIfIncludeSCIEnable,
       "secyIfUseESEnable": secyIfUseESEnable,
       "secyIfUseSCBEnable": secyIfUseSCBEnable,
       "secyIfSCI": secyIfSCI,
       "secyIfIncludingSCI": secyIfIncludingSCI,
       "secyIfMaxTSCs": secyIfMaxTSCs,
       "secyTxSCTable": secyTxSCTable,
       "secyTxSCEntry": secyTxSCEntry,
       "secyTxSCI": secyTxSCI,
       "secyTxSCState": secyTxSCState,
       "secyTxSCEncodingSA": secyTxSCEncodingSA,
       "secyTxSCEncipheringSA": secyTxSCEncipheringSA,
       "secyTxSCCreatedTime": secyTxSCCreatedTime,
       "secyTxSCStartedTime": secyTxSCStartedTime,
       "secyTxSCStoppedTime": secyTxSCStoppedTime,
       "secyTxSATable": secyTxSATable,
       "secyTxSAEntry": secyTxSAEntry,
       "secyTxSA": secyTxSA,
       "secyTxSAState": secyTxSAState,
       "secyTxSANextPN": secyTxSANextPN,
       "secyTxSAConfidentiality": secyTxSAConfidentiality,
       "secyTxSASAKUnchanged": secyTxSASAKUnchanged,
       "secyTxSACreatedTime": secyTxSACreatedTime,
       "secyTxSAStartedTime": secyTxSAStartedTime,
       "secyTxSAStoppedTime": secyTxSAStoppedTime,
       "secyRxSCTable": secyRxSCTable,
       "secyRxSCEntry": secyRxSCEntry,
       "secyRxSCI": secyRxSCI,
       "secyRxSCState": secyRxSCState,
       "secyRxSCCurrentSA": secyRxSCCurrentSA,
       "secyRxSCCreatedTime": secyRxSCCreatedTime,
       "secyRxSCStartedTime": secyRxSCStartedTime,
       "secyRxSCStoppedTime": secyRxSCStoppedTime,
       "secyRxSATable": secyRxSATable,
       "secyRxSAEntry": secyRxSAEntry,
       "secyRxSA": secyRxSA,
       "secyRxSAState": secyRxSAState,
       "secyRxSANextPN": secyRxSANextPN,
       "secyRxSASAKUnchanged": secyRxSASAKUnchanged,
       "secyRxSACreatedTime": secyRxSACreatedTime,
       "secyRxSAStartedTime": secyRxSAStartedTime,
       "secyRxSAStoppedTime": secyRxSAStoppedTime,
       "secyRxSANextXPN": secyRxSANextXPN,
       "secyRxSALowestXPN": secyRxSALowestXPN,
       "secyRxSAKeyIdentifier": secyRxSAKeyIdentifier,
       "secyRxSASSCI": secyRxSASSCI,
       "secyCipherSuiteTable": secyCipherSuiteTable,
       "secyCipherSuiteEntry": secyCipherSuiteEntry,
       "secyCipherSuiteIndex": secyCipherSuiteIndex,
       "secyCipherSuiteId": secyCipherSuiteId,
       "secyCipherSuiteName": secyCipherSuiteName,
       "secyCipherSuiteCapability": secyCipherSuiteCapability,
       "secyCipherSuiteProtection": secyCipherSuiteProtection,
       "secyCipherSuiteProtectionOffset": secyCipherSuiteProtectionOffset,
       "secyCipherSuiteDataLengthChange": secyCipherSuiteDataLengthChange,
       "secyCipherSuiteICVLength": secyCipherSuiteICVLength,
       "secyCipherSuiteRowStatus": secyCipherSuiteRowStatus,
       "secyIfCipherTable": secyIfCipherTable,
       "secyIfCipherEntry": secyIfCipherEntry,
       "secyIfCipherImplemented": secyIfCipherImplemented,
       "secyIfCipherEnableUse": secyIfCipherEnableUse,
       "secyIfCipherRqConfidentiality": secyIfCipherRqConfidentiality,
       "secyIfTCTable": secyIfTCTable,
       "secyIfTCEntry": secyIfTCEntry,
       "secyIfTCUserPriority": secyIfTCUserPriority,
       "secyIfTCTrafficClass": secyIfTCTrafficClass,
       "secyIfAPTable": secyIfAPTable,
       "secyIfAPEntry": secyIfAPEntry,
       "secyIfAPUserPCP": secyIfAPUserPCP,
       "secyIfAPAccessPCP": secyIfAPAccessPCP,
       "secyTSCTable": secyTSCTable,
       "secyTSCEntry": secyTSCEntry,
       "secyTSCI": secyTSCI,
       "secyTSCState": secyTSCState,
       "secyTSCEncodingSA": secyTSCEncodingSA,
       "secyTSCCreatedTime": secyTSCCreatedTime,
       "secyTSCStartedTime": secyTSCStartedTime,
       "secyTSCStoppedTime": secyTSCStoppedTime,
       "secyTSATable": secyTSATable,
       "secyTSAEntry": secyTSAEntry,
       "secyTSA": secyTSA,
       "secyTSAState": secyTSAState,
       "secyTSANextXPN": secyTSANextXPN,
       "secyTSAConfidentiality": secyTSAConfidentiality,
       "secyTSAKeyIdentifier": secyTSAKeyIdentifier,
       "secyTSASSCI": secyTSASSCI,
       "secyTSACreatedTime": secyTSACreatedTime,
       "secyTSAStartedTime": secyTSAStartedTime,
       "secyTSAStoppedTime": secyTSAStoppedTime,
       "secyStatsMIBObjects": secyStatsMIBObjects,
       "secyTxSAStatsTable": secyTxSAStatsTable,
       "secyTxSAStatsEntry": secyTxSAStatsEntry,
       "secyTxSAStatsProtectedPkts": secyTxSAStatsProtectedPkts,
       "secyTxSAStatsEncryptedPkts": secyTxSAStatsEncryptedPkts,
       "secyTxSCStatsTable": secyTxSCStatsTable,
       "secyTxSCStatsEntry": secyTxSCStatsEntry,
       "secyTxSCStatsProtectedPkts": secyTxSCStatsProtectedPkts,
       "secyTxSCStatsEncryptedPkts": secyTxSCStatsEncryptedPkts,
       "secyTxSCStatsOctetsProtected": secyTxSCStatsOctetsProtected,
       "secyTxSCStatsOctetsEncrypted": secyTxSCStatsOctetsEncrypted,
       "secyRxSAStatsTable": secyRxSAStatsTable,
       "secyRxSAStatsEntry": secyRxSAStatsEntry,
       "secyRxSAStatsUnusedSAPkts": secyRxSAStatsUnusedSAPkts,
       "secyRxSAStatsNoUsingSAPkts": secyRxSAStatsNoUsingSAPkts,
       "secyRxSAStatsNotValidPkts": secyRxSAStatsNotValidPkts,
       "secyRxSAStatsInvalidPkts": secyRxSAStatsInvalidPkts,
       "secyRxSAStatsOKPkts": secyRxSAStatsOKPkts,
       "secyRxSCStatsTable": secyRxSCStatsTable,
       "secyRxSCStatsEntry": secyRxSCStatsEntry,
       "secyRxSCStatsUnusedSAPkts": secyRxSCStatsUnusedSAPkts,
       "secyRxSCStatsNoUsingSAPkts": secyRxSCStatsNoUsingSAPkts,
       "secyRxSCStatsLatePkts": secyRxSCStatsLatePkts,
       "secyRxSCStatsNotValidPkts": secyRxSCStatsNotValidPkts,
       "secyRxSCStatsInvalidPkts": secyRxSCStatsInvalidPkts,
       "secyRxSCStatsDelayedPkts": secyRxSCStatsDelayedPkts,
       "secyRxSCStatsUncheckedPkts": secyRxSCStatsUncheckedPkts,
       "secyRxSCStatsOKPkts": secyRxSCStatsOKPkts,
       "secyRxSCStatsOctetsValidated": secyRxSCStatsOctetsValidated,
       "secyRxSCStatsOctetsDecrypted": secyRxSCStatsOctetsDecrypted,
       "secyStatsTable": secyStatsTable,
       "secyStatsEntry": secyStatsEntry,
       "secyStatsTxUntaggedPkts": secyStatsTxUntaggedPkts,
       "secyStatsTxTooLongPkts": secyStatsTxTooLongPkts,
       "secyStatsRxUntaggedPkts": secyStatsRxUntaggedPkts,
       "secyStatsRxNoTagPkts": secyStatsRxNoTagPkts,
       "secyStatsRxBadTagPkts": secyStatsRxBadTagPkts,
       "secyStatsRxUnknownSCIPkts": secyStatsRxUnknownSCIPkts,
       "secyStatsRxNoSCIPkts": secyStatsRxNoSCIPkts,
       "secyStatsRxOverrunPkts": secyStatsRxOverrunPkts,
       "secyStatsRxNoSAPkts": secyStatsRxNoSAPkts,
       "secyStatsRxNoSAErrorPkts": secyStatsRxNoSAErrorPkts,
       "secyStatsTxOctetsProtected": secyStatsTxOctetsProtected,
       "secyStatsTxOctetsEncrypted": secyStatsTxOctetsEncrypted,
       "secyStatsRxOctetsValidated": secyStatsRxOctetsValidated,
       "secyStatsRxOctetsDecrypted": secyStatsRxOctetsDecrypted,
       "secyTSCStatsTable": secyTSCStatsTable,
       "secyTSCStatsEntry": secyTSCStatsEntry,
       "secyTSCStatsProtectedPkts": secyTSCStatsProtectedPkts,
       "secyTSCStatsEncryptedPkts": secyTSCStatsEncryptedPkts,
       "secyMIBConformance": secyMIBConformance,
       "secyMIBCompliances": secyMIBCompliances,
       "secyMIBCompliance": secyMIBCompliance,
       "secyMIBTcCompliance": secyMIBTcCompliance,
       "secyMIBGroups": secyMIBGroups,
       "secyIfCtrlGroup": secyIfCtrlGroup,
       "secyTxSCGroup": secyTxSCGroup,
       "secyTxSAGroup": secyTxSAGroup,
       "secyRxSCGroup": secyRxSCGroup,
       "secyRxSAGroup": secyRxSAGroup,
       "secyCipherSuiteGroup": secyCipherSuiteGroup,
       "secyTxSAStatsGroup": secyTxSAStatsGroup,
       "secyRxSAStatsGroup": secyRxSAStatsGroup,
       "secyTxSCStatsGroup": secyTxSCStatsGroup,
       "secyRxSCStatsGroup": secyRxSCStatsGroup,
       "secyStatsGroup": secyStatsGroup,
       "secyIfGroup": secyIfGroup,
       "secyIfCipherGroup": secyIfCipherGroup,
       "secyIfTCGroup": secyIfTCGroup,
       "secyIfAPGroup": secyIfAPGroup,
       "secyTSCGroup": secyTSCGroup,
       "secyTSAGroup": secyTSAGroup,
       "secyRSCGroup": secyRSCGroup,
       "secyRSAGroup": secyRSAGroup,
       "secyIfStatsGroup": secyIfStatsGroup,
       "secyCipherInfoGroup": secyCipherInfoGroup,
       "secyTSCStatsGroup": secyTSCStatsGroup,
       "secyRSCStatsGroup": secyRSCStatsGroup,
       "secyCipherStatsGroup": secyCipherStatsGroup}
)
