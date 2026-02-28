# SNMP MIB module (CISCO-WAN-LAPD-TRUNK-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-LAPD-TRUNK-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:19:41 2026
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

(voice,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "voice")

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoWanLapdTrunkMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 23)
)
if mibBuilder.loadTexts:
    ciscoWanLapdTrunkMIB.setRevisions(
        ("2003-12-11 00:00",
         "2003-07-17 00:00",
         "2003-07-11 00:00")
    )
if mibBuilder.loadTexts:
    ciscoWanLapdTrunkMIB.setLastUpdated("200312110000Z")
if mibBuilder.loadTexts:
    ciscoWanLapdTrunkMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanLapdTrunkMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-vism@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanLapdTrunkMIB.setDescription("The MIB module is defined for establishing a Trunk to transport PRI (Primary Rate Interface) signaling information over a RUDP (Reliable UDP) connection for CCS (Common Channel Signaling) VoIP(Voice Over IP) Trunking application.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_VismLapdGrp_ObjectIdentity = ObjectIdentity
vismLapdGrp = _VismLapdGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12)
)
_VismLapdTable_Object = MibTable
vismLapdTable = _VismLapdTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 1)
)
if mibBuilder.loadTexts:
    vismLapdTable.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTable.setDescription("This table is used for maintaining the configuration of the LAPD channel on VISM. ")
_VismLapdEntry_Object = MibTableRow
vismLapdEntry = _VismLapdEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 1, 1)
)
vismLapdEntry.setIndexNames(
    (0, "CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdIndex"),
)
if mibBuilder.loadTexts:
    vismLapdEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdEntry.setDescription("An entry for vismLapdTable.")


class _VismLapdIndex_Type(Integer32):
    """Custom type vismLapdIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 248),
    )


_VismLapdIndex_Type.__name__ = "Integer32"
_VismLapdIndex_Object = MibTableColumn
vismLapdIndex = _VismLapdIndex_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 1, 1, 1),
    _VismLapdIndex_Type()
)
vismLapdIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdIndex.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdIndex.setDescription("This is an index to vismLapdTable. This is derived from the following formula: index = 31 * (DS1# - 1) + DS0# where : DS1# - The T1/E1 line number in the range 1 - 8. DS0# - The DS0 channel number ranging from 1 to 24 for T1 and 1 to 31 for E1. ")


class _VismLapdAppType_Type(Integer32):
    """Custom type vismLapdAppType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("pri", 1),
          ("gr-303", 2))
    )


_VismLapdAppType_Type.__name__ = "Integer32"
_VismLapdAppType_Object = MibTableColumn
vismLapdAppType = _VismLapdAppType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 1, 1, 2),
    _VismLapdAppType_Type()
)
vismLapdAppType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismLapdAppType.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdAppType.setDescription("This object indicates the type of the LAPD interface. When the user creates a LAPD entry this object need to be specified. After creation it cannot be modified. 'pri' - level of service provided by ISDN(Integrated Services Digital Network) that carries voice, data, other services with control and signaling information in D-channel. 'gr-303' - standard interfaces for integrated digital loop carrier systems. ")


class _VismLapdWinSize_Type(Integer32):
    """Custom type vismLapdWinSize based on Integer32"""
    defaultValue = 7

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 127),
    )


_VismLapdWinSize_Type.__name__ = "Integer32"
_VismLapdWinSize_Object = MibTableColumn
vismLapdWinSize = _VismLapdWinSize_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 1, 1, 3),
    _VismLapdWinSize_Type()
)
vismLapdWinSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismLapdWinSize.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdWinSize.setDescription("The window size - maximum number of sequentially numbered I-frames that may be outstanding. ")


class _VismLapdN200_Type(Integer32):
    """Custom type vismLapdN200 based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_VismLapdN200_Type.__name__ = "Integer32"
_VismLapdN200_Object = MibTableColumn
vismLapdN200 = _VismLapdN200_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 1, 1, 4),
    _VismLapdN200_Type()
)
vismLapdN200.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismLapdN200.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdN200.setDescription("The maximum number of retransmissions of a frame. ")


class _VismLapdT200_Type(Integer32):
    """Custom type vismLapdT200 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1023000),
    )


_VismLapdT200_Type.__name__ = "Integer32"
_VismLapdT200_Object = MibTableColumn
vismLapdT200 = _VismLapdT200_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 1, 1, 5),
    _VismLapdT200_Type()
)
vismLapdT200.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismLapdT200.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdT200.setUnits("milliseconds")
if mibBuilder.loadTexts:
    vismLapdT200.setDescription("The maximum number of time in milliseconds to wait for acknowledgement for a transmit frame. This value should be less than vismLapdT203. For PRI, the range is 1000 ms to 1023000 ms. The default is 1000 ms. For GR-303, the range is 100 ms to 350 ms in increments of 50 ms. The default value is 150 ms. ")


class _VismLapdT203_Type(Integer32):
    """Custom type vismLapdT203 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1000, 1023000),
    )


_VismLapdT203_Type.__name__ = "Integer32"
_VismLapdT203_Object = MibTableColumn
vismLapdT203 = _VismLapdT203_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 1, 1, 6),
    _VismLapdT203_Type()
)
vismLapdT203.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismLapdT203.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdT203.setUnits("milliseconds")
if mibBuilder.loadTexts:
    vismLapdT203.setDescription("The maximum time (in milliseconds) allowed without frames being exchanged. This value should be greater than vismLapdT200. For PRI, the range is 1000 to 1023000 and the default is 10000 ms. For GR-303, the range is 10000 to 300000 ms in increments of 10000 ms. The default is 30000 ms. ")


class _VismLapdType_Type(Integer32):
    """Custom type vismLapdType based on Integer32"""
    defaultValue = 19

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              3,
              4,
              6,
              7,
              8,
              9,
              10,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19)
        )
    )
    namedValues = NamedValues(
        *(("ccitt", 1),
          ("att5EssPRA", 3),
          ("att4Ess", 4),
          ("ntDMS100PRA", 6),
          ("vn2or3", 7),
          ("insNet", 8),
          ("tr6MPC", 9),
          ("tr6PBX", 10),
          ("ausp", 12),
          ("ni1", 13),
          ("etsi", 14),
          ("bc303TMC", 15),
          ("bc303CSC", 16),
          ("ntDMS250", 17),
          ("bellcore", 18),
          ("ni2", 19))
    )


_VismLapdType_Type.__name__ = "Integer32"
_VismLapdType_Object = MibTableColumn
vismLapdType = _VismLapdType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 1, 1, 7),
    _VismLapdType_Type()
)
vismLapdType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismLapdType.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdType.setDescription("This object specifies what type of interface the LAPD stack will be used with. ccitt(1) : CCITT att5EssPRA(3) : AT&T 5ESS PRA att4Ess(4) : AT&T 4ESS ntDMS100PRA(6) : NT dms100 PRA vn2or3(7) : VN 2 or VN 3 insNet(8) : INS Net tr6MPC(9) : tr6 MPC tr6PBX(10) : tr6 PBX ausp(12) : Austel Primary ni1(13) : National ISDN-1 etsi(14) : ETSI bc303TMC(15) : Bellcorp tr303 tmc bc303CSC(16) : Bellcorp tr303 csc ntDMS250(17) : NT dms250 bellcore(18) : Bellcore ni2(19) : National ISDN-2 ")
_VismLapdRowStatus_Type = RowStatus
_VismLapdRowStatus_Object = MibTableColumn
vismLapdRowStatus = _VismLapdRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 1, 1, 8),
    _VismLapdRowStatus_Type()
)
vismLapdRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismLapdRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdRowStatus.setDescription("Row status allows users to create or delete a LAPD entry. 'createAndGo' - this option is use to create an entry in the table. Before a LAPD entry is created, the session manager should be set up(add a PRI backhaul session set, and session group between VISM and the call agent). Before creating a LAPD entry the entry in HDLC table will implicitly created first. If the DS0 has already been used then the request of creating a LAPD channel on the same DS0 on the same line will be rejected. After creating the LAPD entry the corresponding entry in vismLapdStatsTable will be implicitly created. 'active' - When an entry is created it becomes active. 'destroy' - Use this to delete an entry in this table. After implicitly deleting all the entries(if there is any) in vismLapdDlcEntry table for the specific D channel the entry in vismLapdEntry will be deleted, then the entry in vismLapdStatsTable will be implicitly deleted, followed by the deletion of the HDLC entry. ")


class _VismLapdSide_Type(Integer32):
    """Custom type vismLapdSide based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("network", 1),
          ("user", 2))
    )


_VismLapdSide_Type.__name__ = "Integer32"
_VismLapdSide_Object = MibTableColumn
vismLapdSide = _VismLapdSide_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 1, 1, 9),
    _VismLapdSide_Type()
)
vismLapdSide.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismLapdSide.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdSide.setDescription("This object specifies whether LAPD stack is on the user side or network side. This object can be set when the row is created. It cannot be modified for an existing row. ")


class _VismLapdTrunkType_Type(Integer32):
    """Custom type vismLapdTrunkType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("backhaul", 1),
          ("lapdTrunking", 2))
    )


_VismLapdTrunkType_Type.__name__ = "Integer32"
_VismLapdTrunkType_Object = MibTableColumn
vismLapdTrunkType = _VismLapdTrunkType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 1, 1, 10),
    _VismLapdTrunkType_Type()
)
vismLapdTrunkType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdTrunkType.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTrunkType.setDescription("This object indicates if the line is configured for Trunking or PRI Backhaul. This object is set to the appropriate type when the vismRudpSessionType (defined in CISCO-VISM-SESSION-MIB MIB) parameter in the vismRudpSessionCnfEntry(specify in the same MIB) table is set. The motivation to have similar such objects at two places is for convenience. ")
_VismLapdStatsTable_Object = MibTable
vismLapdStatsTable = _VismLapdStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2)
)
if mibBuilder.loadTexts:
    vismLapdStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdStatsTable.setDescription("This table contains statistics information for all LAPD (D channel Data Link) interfaces on VISM. ")
_VismLapdStatsEntry_Object = MibTableRow
vismLapdStatsEntry = _VismLapdStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1)
)
vismLapdStatsEntry.setIndexNames(
    (0, "CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdStatsIndex"),
)
if mibBuilder.loadTexts:
    vismLapdStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdStatsEntry.setDescription("An entry in the LAPD Table.")


class _VismLapdStatsIndex_Type(Integer32):
    """Custom type vismLapdStatsIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 248),
    )


_VismLapdStatsIndex_Type.__name__ = "Integer32"
_VismLapdStatsIndex_Object = MibTableColumn
vismLapdStatsIndex = _VismLapdStatsIndex_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 1),
    _VismLapdStatsIndex_Type()
)
vismLapdStatsIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdStatsIndex.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdStatsIndex.setDescription("This is the index for this table. It is the same as vismLapdIndex. An entry of this table will be implicitly created when a LAPD entry is added. ")
_VismLapdRxInfoFrames_Type = Counter32
_VismLapdRxInfoFrames_Object = MibTableColumn
vismLapdRxInfoFrames = _VismLapdRxInfoFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 2),
    _VismLapdRxInfoFrames_Type()
)
vismLapdRxInfoFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdRxInfoFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdRxInfoFrames.setDescription("This counter contains received information frames on a LAPD. ")
_VismLapdTxInfoFrames_Type = Counter32
_VismLapdTxInfoFrames_Object = MibTableColumn
vismLapdTxInfoFrames = _VismLapdTxInfoFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 3),
    _VismLapdTxInfoFrames_Type()
)
vismLapdTxInfoFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdTxInfoFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTxInfoFrames.setDescription("This counter contains information frames transmitted on a LAPD. ")
_VismLapdRxReadyFrames_Type = Counter32
_VismLapdRxReadyFrames_Object = MibTableColumn
vismLapdRxReadyFrames = _VismLapdRxReadyFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 4),
    _VismLapdRxReadyFrames_Type()
)
vismLapdRxReadyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdRxReadyFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdRxReadyFrames.setDescription("This counter contains Receiver Ready frames received on a LAPD. ")
_VismLapdTxReadyFrames_Type = Counter32
_VismLapdTxReadyFrames_Object = MibTableColumn
vismLapdTxReadyFrames = _VismLapdTxReadyFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 5),
    _VismLapdTxReadyFrames_Type()
)
vismLapdTxReadyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdTxReadyFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTxReadyFrames.setDescription("This counter contains Receiver Ready frames transmitted on LAPD. ")
_VismLapdRxNotReadyFrames_Type = Counter32
_VismLapdRxNotReadyFrames_Object = MibTableColumn
vismLapdRxNotReadyFrames = _VismLapdRxNotReadyFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 6),
    _VismLapdRxNotReadyFrames_Type()
)
vismLapdRxNotReadyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdRxNotReadyFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdRxNotReadyFrames.setDescription("This counter contains Receiver Not Ready frames received on LAPD. ")
_VismLapdTxNotReadyFrames_Type = Counter32
_VismLapdTxNotReadyFrames_Object = MibTableColumn
vismLapdTxNotReadyFrames = _VismLapdTxNotReadyFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 7),
    _VismLapdTxNotReadyFrames_Type()
)
vismLapdTxNotReadyFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdTxNotReadyFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTxNotReadyFrames.setDescription("This counter contains Receiver Not Ready frames transmitted on a LAPD. ")
_VismLapdRxSABMFrames_Type = Counter32
_VismLapdRxSABMFrames_Object = MibTableColumn
vismLapdRxSABMFrames = _VismLapdRxSABMFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 8),
    _VismLapdRxSABMFrames_Type()
)
vismLapdRxSABMFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdRxSABMFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdRxSABMFrames.setDescription("This counter contains Set Asynchronous Balanced Mode frames received on a LAPD. ")
_VismLapdTxSABMFrames_Type = Counter32
_VismLapdTxSABMFrames_Object = MibTableColumn
vismLapdTxSABMFrames = _VismLapdTxSABMFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 9),
    _VismLapdTxSABMFrames_Type()
)
vismLapdTxSABMFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdTxSABMFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTxSABMFrames.setDescription("This counter contains Set Asynchronous Balanced Mode frames transmitted on LAPD. ")
_VismLapdRxDisconFrames_Type = Counter32
_VismLapdRxDisconFrames_Object = MibTableColumn
vismLapdRxDisconFrames = _VismLapdRxDisconFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 10),
    _VismLapdRxDisconFrames_Type()
)
vismLapdRxDisconFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdRxDisconFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdRxDisconFrames.setDescription("This counter contains Disconnect frames received on LAPD. ")
_VismLapdTxDisconFrames_Type = Counter32
_VismLapdTxDisconFrames_Object = MibTableColumn
vismLapdTxDisconFrames = _VismLapdTxDisconFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 11),
    _VismLapdTxDisconFrames_Type()
)
vismLapdTxDisconFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdTxDisconFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTxDisconFrames.setDescription("This counter contains Disconnect frames transmitted on LAPD. ")
_VismLapdRxUAFrames_Type = Counter32
_VismLapdRxUAFrames_Object = MibTableColumn
vismLapdRxUAFrames = _VismLapdRxUAFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 12),
    _VismLapdRxUAFrames_Type()
)
vismLapdRxUAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdRxUAFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdRxUAFrames.setDescription("This counter contains Unnumbered Acknowledge frames received on a LAPD. ")
_VismLapdTxUAFrames_Type = Counter32
_VismLapdTxUAFrames_Object = MibTableColumn
vismLapdTxUAFrames = _VismLapdTxUAFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 13),
    _VismLapdTxUAFrames_Type()
)
vismLapdTxUAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdTxUAFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTxUAFrames.setDescription("This counter contains Unnumbered Acknowledge frames transmitted on a LAPD. ")
_VismLapdRxDiscModeFrames_Type = Counter32
_VismLapdRxDiscModeFrames_Object = MibTableColumn
vismLapdRxDiscModeFrames = _VismLapdRxDiscModeFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 14),
    _VismLapdRxDiscModeFrames_Type()
)
vismLapdRxDiscModeFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdRxDiscModeFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdRxDiscModeFrames.setDescription("This counter contains Disconnect Mode frames received on a LAPD. ")
_VismLapdTxDiscModeFrames_Type = Counter32
_VismLapdTxDiscModeFrames_Object = MibTableColumn
vismLapdTxDiscModeFrames = _VismLapdTxDiscModeFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 15),
    _VismLapdTxDiscModeFrames_Type()
)
vismLapdTxDiscModeFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdTxDiscModeFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTxDiscModeFrames.setDescription("This counter contains Disconnect Mode frames transmitted on a LAPD. ")
_VismLapdRxFrmRejectFrames_Type = Counter32
_VismLapdRxFrmRejectFrames_Object = MibTableColumn
vismLapdRxFrmRejectFrames = _VismLapdRxFrmRejectFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 16),
    _VismLapdRxFrmRejectFrames_Type()
)
vismLapdRxFrmRejectFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdRxFrmRejectFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdRxFrmRejectFrames.setDescription("This counter contains Frame Reject frames received on a LAPD. ")
_VismLapdTxFrmRejectFrames_Type = Counter32
_VismLapdTxFrmRejectFrames_Object = MibTableColumn
vismLapdTxFrmRejectFrames = _VismLapdTxFrmRejectFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 17),
    _VismLapdTxFrmRejectFrames_Type()
)
vismLapdTxFrmRejectFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdTxFrmRejectFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTxFrmRejectFrames.setDescription("This counter contains Frame Reject frames transmitted on a LAPD. ")
_VismLapdRxExchIdFrames_Type = Counter32
_VismLapdRxExchIdFrames_Object = MibTableColumn
vismLapdRxExchIdFrames = _VismLapdRxExchIdFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 18),
    _VismLapdRxExchIdFrames_Type()
)
vismLapdRxExchIdFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdRxExchIdFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdRxExchIdFrames.setDescription("This counter contains Exchange Id frames received on a LAPD. ")
_VismLapdTxExchIdFrames_Type = Counter32
_VismLapdTxExchIdFrames_Object = MibTableColumn
vismLapdTxExchIdFrames = _VismLapdTxExchIdFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 19),
    _VismLapdTxExchIdFrames_Type()
)
vismLapdTxExchIdFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdTxExchIdFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTxExchIdFrames.setDescription("This counter contains Exchange Id frames transmitted on a LAPD. ")
_VismLapdRxUnumInfoFrames_Type = Counter32
_VismLapdRxUnumInfoFrames_Object = MibTableColumn
vismLapdRxUnumInfoFrames = _VismLapdRxUnumInfoFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 20),
    _VismLapdRxUnumInfoFrames_Type()
)
vismLapdRxUnumInfoFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdRxUnumInfoFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdRxUnumInfoFrames.setDescription("This counter contains Unnumbered Information frames received on a LAPD. ")
_VismLapdTxUnumInfoFrames_Type = Counter32
_VismLapdTxUnumInfoFrames_Object = MibTableColumn
vismLapdTxUnumInfoFrames = _VismLapdTxUnumInfoFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 21),
    _VismLapdTxUnumInfoFrames_Type()
)
vismLapdTxUnumInfoFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdTxUnumInfoFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTxUnumInfoFrames.setDescription("This counter contains Unnumbered Information frames transmitted on a LAPD. ")
_VismLapdRxRejectFrames_Type = Counter32
_VismLapdRxRejectFrames_Object = MibTableColumn
vismLapdRxRejectFrames = _VismLapdRxRejectFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 22),
    _VismLapdRxRejectFrames_Type()
)
vismLapdRxRejectFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdRxRejectFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdRxRejectFrames.setDescription("This counter contains Received Reject Frames on a LAPD. ")
_VismLapdTxRejectFrames_Type = Counter32
_VismLapdTxRejectFrames_Object = MibTableColumn
vismLapdTxRejectFrames = _VismLapdTxRejectFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 23),
    _VismLapdTxRejectFrames_Type()
)
vismLapdTxRejectFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdTxRejectFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTxRejectFrames.setDescription("This counter contains Reject frames transmitted on LAPD. ")
_VismLapdRxInvalidFrames_Type = Counter32
_VismLapdRxInvalidFrames_Object = MibTableColumn
vismLapdRxInvalidFrames = _VismLapdRxInvalidFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 2, 1, 24),
    _VismLapdRxInvalidFrames_Type()
)
vismLapdRxInvalidFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdRxInvalidFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdRxInvalidFrames.setDescription("This counter contains Invalid frames received on a LAPD. ")
_VismLapdDlcTable_Object = MibTable
vismLapdDlcTable = _VismLapdDlcTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 3)
)
if mibBuilder.loadTexts:
    vismLapdDlcTable.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdDlcTable.setDescription("This table is used for maintaining the link state of different DLCs on a LAPD channel. An entry of this table will be implicitly created when a LAPD entry is added. ")
_VismLapdDlcEntry_Object = MibTableRow
vismLapdDlcEntry = _VismLapdDlcEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 3, 1)
)
vismLapdDlcEntry.setIndexNames(
    (0, "CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdDlcIndex"),
    (0, "CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdDlcSapi"),
    (0, "CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdDlcTei"),
)
if mibBuilder.loadTexts:
    vismLapdDlcEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdDlcEntry.setDescription("An entry for vismLapdDlcTable.")


class _VismLapdDlcIndex_Type(Integer32):
    """Custom type vismLapdDlcIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 248),
    )


_VismLapdDlcIndex_Type.__name__ = "Integer32"
_VismLapdDlcIndex_Object = MibTableColumn
vismLapdDlcIndex = _VismLapdDlcIndex_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 3, 1, 1),
    _VismLapdDlcIndex_Type()
)
vismLapdDlcIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdDlcIndex.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdDlcIndex.setDescription("This object identifies the corresponding LAPD index. It is the same as vismLapdIndex. ")


class _VismLapdDlcSapi_Type(Integer32):
    """Custom type vismLapdDlcSapi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismLapdDlcSapi_Type.__name__ = "Integer32"
_VismLapdDlcSapi_Object = MibTableColumn
vismLapdDlcSapi = _VismLapdDlcSapi_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 3, 1, 2),
    _VismLapdDlcSapi_Type()
)
vismLapdDlcSapi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdDlcSapi.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdDlcSapi.setDescription("This is the SAPI(Service Access Point Identifier) of a specific DLC(Data Link Control). ")


class _VismLapdDlcTei_Type(Integer32):
    """Custom type vismLapdDlcTei based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismLapdDlcTei_Type.__name__ = "Integer32"
_VismLapdDlcTei_Object = MibTableColumn
vismLapdDlcTei = _VismLapdDlcTei_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 3, 1, 3),
    _VismLapdDlcTei_Type()
)
vismLapdDlcTei.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdDlcTei.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdDlcTei.setDescription("This is the TEI(Terminal Endpoint Identifier) of a specific DLC. ")


class _VismLapdDlcLinkState_Type(Integer32):
    """Custom type vismLapdDlcLinkState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("unknown", 3))
    )


_VismLapdDlcLinkState_Type.__name__ = "Integer32"
_VismLapdDlcLinkState_Object = MibTableColumn
vismLapdDlcLinkState = _VismLapdDlcLinkState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 12, 3, 1, 4),
    _VismLapdDlcLinkState_Type()
)
vismLapdDlcLinkState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdDlcLinkState.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdDlcLinkState.setDescription("This object indicate the linking state on a given DLC. ")
_CiscoWanLapdTrunkMIBObjects_ObjectIdentity = ObjectIdentity
ciscoWanLapdTrunkMIBObjects = _CiscoWanLapdTrunkMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 23, 1)
)
_VismLapdTrunkGrp_ObjectIdentity = ObjectIdentity
vismLapdTrunkGrp = _VismLapdTrunkGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 23, 1, 1)
)
_VismLapdTrunkGrpTable_Object = MibTable
vismLapdTrunkGrpTable = _VismLapdTrunkGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 23, 1, 1, 1)
)
if mibBuilder.loadTexts:
    vismLapdTrunkGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTrunkGrpTable.setDescription("This table defines attributes used to set up a Trunked LAPD (Link Access Procedure on the D-channel) connection over RUDP between 2 VISM's to transport PRI D channel information. Such a Trunked connection over RUDP can only be created if the D-channel has already not been configured for PRI Backhaul. The object vismLapdTrunkType in vismLapdTable indicate PRI Backhaul or Trunking is configured, also an entry will be created for each D channel. PRI Backhaul and PRI Trunking can co-exist on the same card but not on the same line, a line (DS1) is associated with a LAPD RUDP through vismLapdTrunkRudpIndex. ")
_VismLapdTrunkGrpEntry_Object = MibTableRow
vismLapdTrunkGrpEntry = _VismLapdTrunkGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 23, 1, 1, 1, 1)
)
vismLapdTrunkGrpEntry.setIndexNames(
    (0, "CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdTrunkNum"),
)
if mibBuilder.loadTexts:
    vismLapdTrunkGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTrunkGrpEntry.setDescription("An entry in the vismLapdTrunkGrpTable. ")


class _VismLapdTrunkNum_Type(Integer32):
    """Custom type vismLapdTrunkNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismLapdTrunkNum_Type.__name__ = "Integer32"
_VismLapdTrunkNum_Object = MibTableColumn
vismLapdTrunkNum = _VismLapdTrunkNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 23, 1, 1, 1, 1, 1),
    _VismLapdTrunkNum_Type()
)
vismLapdTrunkNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vismLapdTrunkNum.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTrunkNum.setDescription("This is the index of vismLapdTrunkGrpTable. ")


class _VismLapdTrunkState_Type(Integer32):
    """Custom type vismLapdTrunkState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("oos", 1),
          ("is", 2),
          ("unknown", 3))
    )


_VismLapdTrunkState_Type.__name__ = "Integer32"
_VismLapdTrunkState_Object = MibTableColumn
vismLapdTrunkState = _VismLapdTrunkState_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 23, 1, 1, 1, 1, 2),
    _VismLapdTrunkState_Type()
)
vismLapdTrunkState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLapdTrunkState.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTrunkState.setDescription("'oos' - Out of service state. The LAPD Trunk state is independent of the RUDP session state in the sense that the LAPD state could be 'oos' while the RUDP session state is 'is' and vice versa. 'is' - In service state. 'unknown' - This is the state other than the above states. If the communication is lost between the 2 VISM's, the state of this connection becomes 'oos'. ")


class _VismLapdTrunkRudpIndex_Type(Integer32):
    """Custom type vismLapdTrunkRudpIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismLapdTrunkRudpIndex_Type.__name__ = "Integer32"
_VismLapdTrunkRudpIndex_Object = MibTableColumn
vismLapdTrunkRudpIndex = _VismLapdTrunkRudpIndex_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 23, 1, 1, 1, 1, 3),
    _VismLapdTrunkRudpIndex_Type()
)
vismLapdTrunkRudpIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismLapdTrunkRudpIndex.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTrunkRudpIndex.setDescription("All LAPD Trunk connections are over RUDP. Each RUDP connection is characterized by a set of negotiable and non-negotiable parameters. These parameters are in vismRudpSessionCnfEntry(defined in CISCO-VISM-SESSION-MIB MIB) table. This object is an index into that table. Before creating an entry in this table the corresponding RUDP session entry must be created in the vismRudpSessionCnfEntry table with the vismRudpSessionType(defined in the same MIB) as LAPD Trunking. The RUDP session cannot be deleted if the corresponding LAPD Trunk still exist. The LAPD Trunk needs to be deleted before deleting RUDP session as specified in CISCO-VISM-SESSION-MIB. ")
_VismLapdTrunkRowStatus_Type = RowStatus
_VismLapdTrunkRowStatus_Object = MibTableColumn
vismLapdTrunkRowStatus = _VismLapdTrunkRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 23, 1, 1, 1, 1, 4),
    _VismLapdTrunkRowStatus_Type()
)
vismLapdTrunkRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismLapdTrunkRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTrunkRowStatus.setDescription("This variable allows the user to add or delete the entry for this table. 'createAndGo': Use this to add a LAPD Trunk connection in this table. The vismLapdTrunkRudpIndex for this corresponding entry has to be specified also. 'active': This value is returned, once the row is created. 'destroy': Use this to delete a LAPD Trunk connection from this table. ")
_VismLapdTrunkNotificationPrefix_ObjectIdentity = ObjectIdentity
vismLapdTrunkNotificationPrefix = _VismLapdTrunkNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 23, 2)
)
_VismLapdTrunkNotifications_ObjectIdentity = ObjectIdentity
vismLapdTrunkNotifications = _VismLapdTrunkNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 23, 2, 0)
)
_VismLapdTrunkMIBConformance_ObjectIdentity = ObjectIdentity
vismLapdTrunkMIBConformance = _VismLapdTrunkMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 23, 3)
)
_VismLapdTrunkMIBCompliances_ObjectIdentity = ObjectIdentity
vismLapdTrunkMIBCompliances = _VismLapdTrunkMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 23, 3, 1)
)
_VismLapdTrunkMIBGroups_ObjectIdentity = ObjectIdentity
vismLapdTrunkMIBGroups = _VismLapdTrunkMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 23, 3, 2)
)

# Managed Objects groups

vismLapdTrunkGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 23, 3, 2, 1)
)
vismLapdTrunkGroup.setObjects(
      *(("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdTrunkState"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdTrunkRudpIndex"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdTrunkRowStatus"))
)
if mibBuilder.loadTexts:
    vismLapdTrunkGroup.setStatus("current")
if mibBuilder.loadTexts:
    vismLapdTrunkGroup.setDescription("This group contains objects related to configuration of LAPD Trunk connections over RUDP. ")

ciscoVismLapdGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 23, 3, 2, 2)
)
ciscoVismLapdGroup.setObjects(
      *(("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdIndex"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdAppType"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdWinSize"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdN200"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdT200"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdT203"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdType"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdRowStatus"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdSide"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdTrunkType"))
)
if mibBuilder.loadTexts:
    ciscoVismLapdGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismLapdGroup.setDescription("The collection of objects which are used to represent VISM LAPD information.")

ciscoVismLapdStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 23, 3, 2, 3)
)
ciscoVismLapdStatsGroup.setObjects(
      *(("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdStatsIndex"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdRxInfoFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdTxInfoFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdRxReadyFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdTxReadyFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdRxNotReadyFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdTxNotReadyFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdRxSABMFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdTxSABMFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdRxDisconFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdTxDisconFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdRxUAFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdTxUAFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdRxDiscModeFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdTxDiscModeFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdRxFrmRejectFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdTxFrmRejectFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdRxExchIdFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdTxExchIdFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdRxUnumInfoFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdTxUnumInfoFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdRxRejectFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdTxRejectFrames"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdRxInvalidFrames"))
)
if mibBuilder.loadTexts:
    ciscoVismLapdStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismLapdStatsGroup.setDescription("The collection of objects which are used to represent VISM LAPD Statistics information.")

ciscoVismLapdDlcTable = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 23, 3, 2, 4)
)
ciscoVismLapdDlcTable.setObjects(
      *(("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdDlcIndex"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdDlcSapi"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdDlcTei"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdDlcLinkState"))
)
if mibBuilder.loadTexts:
    ciscoVismLapdDlcTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismLapdDlcTable.setDescription("The collection of objects which are used to represent VISM LAPD link State of different DLCs on a LAPD channel.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

vismLapdTrunkMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 23, 3, 1, 1)
)
vismLapdTrunkMIBCompliance.setObjects(
      *(("CISCO-WAN-LAPD-TRUNK-MIB", "vismLapdTrunkGroup"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "ciscoVismLapdGroup"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "ciscoVismLapdStatsGroup"),
        ("CISCO-WAN-LAPD-TRUNK-MIB", "ciscoVismLapdDlcTable"))
)
if mibBuilder.loadTexts:
    vismLapdTrunkMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vismLapdTrunkMIBCompliance.setDescription(" The complaince statement for LAPD Trunk group which implements vismLapdTrunkGrp MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-LAPD-TRUNK-MIB",
    **{"vismLapdGrp": vismLapdGrp,
       "vismLapdTable": vismLapdTable,
       "vismLapdEntry": vismLapdEntry,
       "vismLapdIndex": vismLapdIndex,
       "vismLapdAppType": vismLapdAppType,
       "vismLapdWinSize": vismLapdWinSize,
       "vismLapdN200": vismLapdN200,
       "vismLapdT200": vismLapdT200,
       "vismLapdT203": vismLapdT203,
       "vismLapdType": vismLapdType,
       "vismLapdRowStatus": vismLapdRowStatus,
       "vismLapdSide": vismLapdSide,
       "vismLapdTrunkType": vismLapdTrunkType,
       "vismLapdStatsTable": vismLapdStatsTable,
       "vismLapdStatsEntry": vismLapdStatsEntry,
       "vismLapdStatsIndex": vismLapdStatsIndex,
       "vismLapdRxInfoFrames": vismLapdRxInfoFrames,
       "vismLapdTxInfoFrames": vismLapdTxInfoFrames,
       "vismLapdRxReadyFrames": vismLapdRxReadyFrames,
       "vismLapdTxReadyFrames": vismLapdTxReadyFrames,
       "vismLapdRxNotReadyFrames": vismLapdRxNotReadyFrames,
       "vismLapdTxNotReadyFrames": vismLapdTxNotReadyFrames,
       "vismLapdRxSABMFrames": vismLapdRxSABMFrames,
       "vismLapdTxSABMFrames": vismLapdTxSABMFrames,
       "vismLapdRxDisconFrames": vismLapdRxDisconFrames,
       "vismLapdTxDisconFrames": vismLapdTxDisconFrames,
       "vismLapdRxUAFrames": vismLapdRxUAFrames,
       "vismLapdTxUAFrames": vismLapdTxUAFrames,
       "vismLapdRxDiscModeFrames": vismLapdRxDiscModeFrames,
       "vismLapdTxDiscModeFrames": vismLapdTxDiscModeFrames,
       "vismLapdRxFrmRejectFrames": vismLapdRxFrmRejectFrames,
       "vismLapdTxFrmRejectFrames": vismLapdTxFrmRejectFrames,
       "vismLapdRxExchIdFrames": vismLapdRxExchIdFrames,
       "vismLapdTxExchIdFrames": vismLapdTxExchIdFrames,
       "vismLapdRxUnumInfoFrames": vismLapdRxUnumInfoFrames,
       "vismLapdTxUnumInfoFrames": vismLapdTxUnumInfoFrames,
       "vismLapdRxRejectFrames": vismLapdRxRejectFrames,
       "vismLapdTxRejectFrames": vismLapdTxRejectFrames,
       "vismLapdRxInvalidFrames": vismLapdRxInvalidFrames,
       "vismLapdDlcTable": vismLapdDlcTable,
       "vismLapdDlcEntry": vismLapdDlcEntry,
       "vismLapdDlcIndex": vismLapdDlcIndex,
       "vismLapdDlcSapi": vismLapdDlcSapi,
       "vismLapdDlcTei": vismLapdDlcTei,
       "vismLapdDlcLinkState": vismLapdDlcLinkState,
       "ciscoWanLapdTrunkMIB": ciscoWanLapdTrunkMIB,
       "ciscoWanLapdTrunkMIBObjects": ciscoWanLapdTrunkMIBObjects,
       "vismLapdTrunkGrp": vismLapdTrunkGrp,
       "vismLapdTrunkGrpTable": vismLapdTrunkGrpTable,
       "vismLapdTrunkGrpEntry": vismLapdTrunkGrpEntry,
       "vismLapdTrunkNum": vismLapdTrunkNum,
       "vismLapdTrunkState": vismLapdTrunkState,
       "vismLapdTrunkRudpIndex": vismLapdTrunkRudpIndex,
       "vismLapdTrunkRowStatus": vismLapdTrunkRowStatus,
       "vismLapdTrunkNotificationPrefix": vismLapdTrunkNotificationPrefix,
       "vismLapdTrunkNotifications": vismLapdTrunkNotifications,
       "vismLapdTrunkMIBConformance": vismLapdTrunkMIBConformance,
       "vismLapdTrunkMIBCompliances": vismLapdTrunkMIBCompliances,
       "vismLapdTrunkMIBCompliance": vismLapdTrunkMIBCompliance,
       "vismLapdTrunkMIBGroups": vismLapdTrunkMIBGroups,
       "vismLapdTrunkGroup": vismLapdTrunkGroup,
       "ciscoVismLapdGroup": ciscoVismLapdGroup,
       "ciscoVismLapdStatsGroup": ciscoVismLapdStatsGroup,
       "ciscoVismLapdDlcTable": ciscoVismLapdDlcTable}
)
