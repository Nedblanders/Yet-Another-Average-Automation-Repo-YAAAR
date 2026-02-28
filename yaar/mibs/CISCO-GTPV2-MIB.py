# SNMP MIB module (CISCO-GTPV2-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GTPV2-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:30:34 2026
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

(cGtpHistIndex,
 cGtpHistRemoteAddrType,
 cGtpHistRemoteAddress,
 cGtpHistRemotePort,
 cGtpPathAddress,
 cGtpPathAddressType,
 cGtpPathPort,
 cGtpPathStatisticsEntry,
 cGtpPathStatisticsHistEntry) = mibBuilder.importSymbols(
    "CISCO-GTP-MIB",
    "cGtpHistIndex",
    "cGtpHistRemoteAddrType",
    "cGtpHistRemoteAddress",
    "cGtpHistRemotePort",
    "cGtpPathAddress",
    "cGtpPathAddressType",
    "cGtpPathPort",
    "cGtpPathStatisticsEntry",
    "cGtpPathStatisticsHistEntry")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoGtpv2MIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 734)
)
if mibBuilder.loadTexts:
    ciscoGtpv2MIB.setRevisions(
        ("2010-05-24 00:00",
         "2010-04-27 00:00")
    )
if mibBuilder.loadTexts:
    ciscoGtpv2MIB.setLastUpdated("201005240000Z")
if mibBuilder.loadTexts:
    ciscoGtpv2MIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGtpv2MIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lte@cisco.com")
if mibBuilder.loadTexts:
    ciscoGtpv2MIB.setDescription("This MIB module manages the GPRS Tunneling Protocol version 2(GTPv2) statistics for the Evolved Packet Core(EPC) architecture. SGW and PGW are the key elements of EPC architecture. The PGW is the permanent IP point-of-attachment for access via the E-UTRAN. The PGW performs IP policy and charging enforcement on packet flows to and from mobile devices. The SGW is a local mobility anchor for E-UTRAN mobility, switching packets between the S5 interface and the GTP based S1-U interface for mobiles in connected mode. The following diagram illustrates the EPC logical architecture with the name of inter-node interface: +------------------------------------------------+ | | | | | +=======+__________ | | | UTRAN | |S12 | | | +======+ | | | +======| | | | | +======| SGSN |___ | | | | +======+ || | | | GERAN | | S4|| | | +=======+ |(GTP-C|| | | S3| VO,V1|| | | | GTPU|| | | |VO,V1)|| | | +======+ || | | ____| MME |__ || | | | +======+ ||| | | S1-MME| S11 ||| | | | GTP-C ||| | | | (V0,V1,V2) ||| | |+====+ +========+ +======+ +======+ | +===+ || UE |-|E-Utran | | SGW | | PGW |-SGi-|PDN| || | |(EnodeB)| | | | | | | | |+====+ +========+ +======+ +======+ | +===+ | | | | GTP-C | | | | | |(vo,v1,v2)| | | | | |GTP-C | | | | | | (vo,v1) | | | | GTP v2-u | | | | | ------------ ----------- | | (S1-U) S5 | | | +------------------------------------------------+ GTP is the protocol between SGW and PGW in the EPC backbone network. It includes both the GTP signaling and data transfer procedures. The GTP signaling provides control and support for the user data and is know as control plane messages. Where as the user data is known as user plane messages. SGW and PGW supports GTPv2, GTPv1 and GTPv0 simultaneously. GTPv2 has been introduced in this evolution. It is different from GTPv1 and GTPv0 in few respects, for E-UTRAN access to EPC, the PDN connectivity service is provided by EPS bearer. An EPS bearer uniquely identifies traffic flows between an UE and EPC. Acronyms and terms: 3GPP 3rd Generation Partnership Project EPC Evolved Packet Core EPS Evolved Packet System E-UTRAN Evolved UTRAN GPRS General Packet Radio Service GTP GPRS Tunneling Protocol PDN Public Data Network PGW PDN Gateway SGW Serving Gateway UE User Equipment UMTS Universal Mobile Telecommunications System UTRAN UMTS Radio Access Network REFERENCE [1] 3GPP: Evolved GPRS Tunneling Protocol for Control Plane (GTPv2-C). 3GPP TS 29.274 V1.3.1 [2] 3GPP: GPRS enhancements for EUTRAN access. 3GPP TS 23.401 V8.3.0")


# Types definitions


# TEXTUAL-CONVENTIONS



class CGtpv2Action(TextualConvention, Integer32):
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
        *(("cGtpv2Sent", 1),
          ("cGtpv2Received", 2),
          ("cGtpv2Rejected", 3))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the possible actions taken by a GTPv2 entity on GTP messages. The semantics are as follows. 'cGtpv2Sent' - The entity has sent a particular message. 'cGtpv2Received' - The entity has received a particular message. 'cGtpv2Rejected' - The entity has rejected a particular message."


# MIB Managed Objects in the order of their OIDs

_CGtpv2MIBObjects_ObjectIdentity = ObjectIdentity
cGtpv2MIBObjects = _CGtpv2MIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1)
)
_CGtpv2Statistics_ObjectIdentity = ObjectIdentity
cGtpv2Statistics = _CGtpv2Statistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1)
)
_CGtpv2SystemStatistics_ObjectIdentity = ObjectIdentity
cGtpv2SystemStatistics = _CGtpv2SystemStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1)
)
_CGtpv2DroppedSigMsgs_Type = Counter32
_CGtpv2DroppedSigMsgs_Object = MibScalar
cGtpv2DroppedSigMsgs = _CGtpv2DroppedSigMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 1),
    _CGtpv2DroppedSigMsgs_Type()
)
cGtpv2DroppedSigMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2DroppedSigMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2DroppedSigMsgs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2DroppedSigMsgs.setDescription("This object represents the total number of GTPv2 control plane messages dropped by the gateway.")
_CGtpv2ReservedValueIeMsgs_Type = Counter32
_CGtpv2ReservedValueIeMsgs_Object = MibScalar
cGtpv2ReservedValueIeMsgs = _CGtpv2ReservedValueIeMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 2),
    _CGtpv2ReservedValueIeMsgs_Type()
)
cGtpv2ReservedValueIeMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2ReservedValueIeMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2ReservedValueIeMsgs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2ReservedValueIeMsgs.setDescription("This object represents the total number of messages received by the gateway that has atleast one reserved Information Element.")
_CGtpv2ReqMsgStatsTable_Object = MibTable
cGtpv2ReqMsgStatsTable = _CGtpv2ReqMsgStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cGtpv2ReqMsgStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2ReqMsgStatsTable.setDescription("This table provides the statistics about the GTPv2 request messages handled by the gateway. A row is created when the EPC subsystem is initialized and deleted when the gateway is rebooted.")
_CGtpv2ReqMsgStatsEntry_Object = MibTableRow
cGtpv2ReqMsgStatsEntry = _CGtpv2ReqMsgStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1)
)
cGtpv2ReqMsgStatsEntry.setIndexNames(
    (0, "CISCO-GTPV2-MIB", "cGtpv2MsgReqAction"),
)
if mibBuilder.loadTexts:
    cGtpv2ReqMsgStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2ReqMsgStatsEntry.setDescription("Each entry represents a conceptual row in cGtpv2ReqMsgStatsTable and corresponds to the statistics related to the GTPv2 request messages handled by the gateway.")
_CGtpv2MsgReqAction_Type = CGtpv2Action
_CGtpv2MsgReqAction_Object = MibTableColumn
cGtpv2MsgReqAction = _CGtpv2MsgReqAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 1),
    _CGtpv2MsgReqAction_Type()
)
cGtpv2MsgReqAction.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGtpv2MsgReqAction.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2MsgReqAction.setDescription("This object represents a particular action taken by the gateway.")
_CGtpv2CreateSessReqs_Type = Counter32
_CGtpv2CreateSessReqs_Object = MibTableColumn
cGtpv2CreateSessReqs = _CGtpv2CreateSessReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 2),
    _CGtpv2CreateSessReqs_Type()
)
cGtpv2CreateSessReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2CreateSessReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2CreateSessReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2CreateSessReqs.setDescription("This object represents the total number of Create-Session request messages handled by the gateway.")
_CGtpv2DeleteSessReqs_Type = Counter32
_CGtpv2DeleteSessReqs_Object = MibTableColumn
cGtpv2DeleteSessReqs = _CGtpv2DeleteSessReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 3),
    _CGtpv2DeleteSessReqs_Type()
)
cGtpv2DeleteSessReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2DeleteSessReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2DeleteSessReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2DeleteSessReqs.setDescription("This object represents the total number of Delete-Session request messages handled by the gateway.")
_CGtpv2CreateBearerReqs_Type = Counter32
_CGtpv2CreateBearerReqs_Object = MibTableColumn
cGtpv2CreateBearerReqs = _CGtpv2CreateBearerReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 4),
    _CGtpv2CreateBearerReqs_Type()
)
cGtpv2CreateBearerReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2CreateBearerReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2CreateBearerReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2CreateBearerReqs.setDescription("This object represents the total number of Create-Bearer request messages handled by the gateway.")
_CGtpv2ModifyBearerReqs_Type = Counter32
_CGtpv2ModifyBearerReqs_Object = MibTableColumn
cGtpv2ModifyBearerReqs = _CGtpv2ModifyBearerReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 5),
    _CGtpv2ModifyBearerReqs_Type()
)
cGtpv2ModifyBearerReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2ModifyBearerReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2ModifyBearerReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2ModifyBearerReqs.setDescription("This object represents the total number of Modify-Bearer request messages handled by the gateway.")
_CGtpv2UpdateBearerReqs_Type = Counter32
_CGtpv2UpdateBearerReqs_Object = MibTableColumn
cGtpv2UpdateBearerReqs = _CGtpv2UpdateBearerReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 6),
    _CGtpv2UpdateBearerReqs_Type()
)
cGtpv2UpdateBearerReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2UpdateBearerReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2UpdateBearerReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2UpdateBearerReqs.setDescription("This object represents the total number of Update-Bearer request messages handled by the gateway.")
_CGtpv2DeleteBearerReqs_Type = Counter32
_CGtpv2DeleteBearerReqs_Object = MibTableColumn
cGtpv2DeleteBearerReqs = _CGtpv2DeleteBearerReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 7),
    _CGtpv2DeleteBearerReqs_Type()
)
cGtpv2DeleteBearerReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2DeleteBearerReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2DeleteBearerReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2DeleteBearerReqs.setDescription("This object represents the total number of Delete-Bearer request messages handled by the gateway.")
_CGtpv2ChangeNotifReqs_Type = Counter32
_CGtpv2ChangeNotifReqs_Object = MibTableColumn
cGtpv2ChangeNotifReqs = _CGtpv2ChangeNotifReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 8),
    _CGtpv2ChangeNotifReqs_Type()
)
cGtpv2ChangeNotifReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2ChangeNotifReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2ChangeNotifReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2ChangeNotifReqs.setDescription("This object represents the total number of Change-Notification request messages handled by the gateway.")
_CGtpv2ModifyBearerCmds_Type = Counter32
_CGtpv2ModifyBearerCmds_Object = MibTableColumn
cGtpv2ModifyBearerCmds = _CGtpv2ModifyBearerCmds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 9),
    _CGtpv2ModifyBearerCmds_Type()
)
cGtpv2ModifyBearerCmds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2ModifyBearerCmds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2ModifyBearerCmds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2ModifyBearerCmds.setDescription("This object represents the total number of Modify-Bearer command messages handled by the gateway.")
_CGtpv2DeleteBearerCmds_Type = Counter32
_CGtpv2DeleteBearerCmds_Object = MibTableColumn
cGtpv2DeleteBearerCmds = _CGtpv2DeleteBearerCmds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 10),
    _CGtpv2DeleteBearerCmds_Type()
)
cGtpv2DeleteBearerCmds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2DeleteBearerCmds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2DeleteBearerCmds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2DeleteBearerCmds.setDescription("This object represents the total number of Delete-Bearer command messages handled by the gateway.")
_CGtpv2BearerResrcCmds_Type = Counter32
_CGtpv2BearerResrcCmds_Object = MibTableColumn
cGtpv2BearerResrcCmds = _CGtpv2BearerResrcCmds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 11),
    _CGtpv2BearerResrcCmds_Type()
)
cGtpv2BearerResrcCmds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2BearerResrcCmds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2BearerResrcCmds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2BearerResrcCmds.setDescription("This object represents the total number of Bearer-Resource command messages handled by the gateway.")
_CGtpv2DeletePdnConnSetReqs_Type = Counter32
_CGtpv2DeletePdnConnSetReqs_Object = MibTableColumn
cGtpv2DeletePdnConnSetReqs = _CGtpv2DeletePdnConnSetReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 12),
    _CGtpv2DeletePdnConnSetReqs_Type()
)
cGtpv2DeletePdnConnSetReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2DeletePdnConnSetReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2DeletePdnConnSetReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2DeletePdnConnSetReqs.setDescription("This object represents the total number of Delete-PDN-Connection-Set request messages handled by the gateway.")
_CGtpv2RelAccessBearerReqs_Type = Counter32
_CGtpv2RelAccessBearerReqs_Object = MibTableColumn
cGtpv2RelAccessBearerReqs = _CGtpv2RelAccessBearerReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 13),
    _CGtpv2RelAccessBearerReqs_Type()
)
cGtpv2RelAccessBearerReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2RelAccessBearerReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2RelAccessBearerReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2RelAccessBearerReqs.setDescription("This object represents the total number of Release-Access-Bearer request messages handled by the gateway.")
_CGtpv2DownlinkDataNotifs_Type = Counter32
_CGtpv2DownlinkDataNotifs_Object = MibTableColumn
cGtpv2DownlinkDataNotifs = _CGtpv2DownlinkDataNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 14),
    _CGtpv2DownlinkDataNotifs_Type()
)
cGtpv2DownlinkDataNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2DownlinkDataNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2DownlinkDataNotifs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2DownlinkDataNotifs.setDescription("This object represents the total number of Downlink-Data-Notification messages handled by the gateway.")
_CGtpv2CreateIndirectTunnelReqs_Type = Counter32
_CGtpv2CreateIndirectTunnelReqs_Object = MibTableColumn
cGtpv2CreateIndirectTunnelReqs = _CGtpv2CreateIndirectTunnelReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 15),
    _CGtpv2CreateIndirectTunnelReqs_Type()
)
cGtpv2CreateIndirectTunnelReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2CreateIndirectTunnelReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2CreateIndirectTunnelReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2CreateIndirectTunnelReqs.setDescription("This object represents the total number of Indirect-Tunnel-Create request messages handled by the gateway.")
_CGtpv2DeleteIndirectTunnelReqs_Type = Counter32
_CGtpv2DeleteIndirectTunnelReqs_Object = MibTableColumn
cGtpv2DeleteIndirectTunnelReqs = _CGtpv2DeleteIndirectTunnelReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 16),
    _CGtpv2DeleteIndirectTunnelReqs_Type()
)
cGtpv2DeleteIndirectTunnelReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2DeleteIndirectTunnelReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2DeleteIndirectTunnelReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2DeleteIndirectTunnelReqs.setDescription("This object represents the total number of Indirect-Tunnel-Delete request messages handled by the gateway.")
_CGtpv2SuspendNotifs_Type = Counter32
_CGtpv2SuspendNotifs_Object = MibTableColumn
cGtpv2SuspendNotifs = _CGtpv2SuspendNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 17),
    _CGtpv2SuspendNotifs_Type()
)
cGtpv2SuspendNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2SuspendNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2SuspendNotifs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2SuspendNotifs.setDescription("This object represents the total number of Suspend-Notification messages handled by the gateway.")
_CGtpv2ResumeNotifs_Type = Counter32
_CGtpv2ResumeNotifs_Object = MibTableColumn
cGtpv2ResumeNotifs = _CGtpv2ResumeNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 18),
    _CGtpv2ResumeNotifs_Type()
)
cGtpv2ResumeNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2ResumeNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2ResumeNotifs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2ResumeNotifs.setDescription("This object represents the total number of Resume-Notification messages handled by the gateway.")
_CGtpv2EchoReqs_Type = Counter32
_CGtpv2EchoReqs_Object = MibTableColumn
cGtpv2EchoReqs = _CGtpv2EchoReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 3, 1, 19),
    _CGtpv2EchoReqs_Type()
)
cGtpv2EchoReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2EchoReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2EchoReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2EchoReqs.setDescription("This object represents the total number of echo request messages handled by the gateway.")
_CGtpv2RspMsgStatsTable_Object = MibTable
cGtpv2RspMsgStatsTable = _CGtpv2RspMsgStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cGtpv2RspMsgStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2RspMsgStatsTable.setDescription("This table provides the statistics about the GTPv2 response messages handled by the gateway. A row is created when the EPC subsystem is initialized and deleted when the gateway is rebooted.")
_CGtpv2RspMsgStatsEntry_Object = MibTableRow
cGtpv2RspMsgStatsEntry = _CGtpv2RspMsgStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1)
)
cGtpv2RspMsgStatsEntry.setIndexNames(
    (0, "CISCO-GTPV2-MIB", "cGtpv2MsgRspAction"),
)
if mibBuilder.loadTexts:
    cGtpv2RspMsgStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2RspMsgStatsEntry.setDescription("Each entry represents a conceptual row in cGtpv2RspMsgStatsTable and corresponds to the statistics related to the GTPv2 response messages handled by the gateway.")
_CGtpv2MsgRspAction_Type = CGtpv2Action
_CGtpv2MsgRspAction_Object = MibTableColumn
cGtpv2MsgRspAction = _CGtpv2MsgRspAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 1),
    _CGtpv2MsgRspAction_Type()
)
cGtpv2MsgRspAction.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGtpv2MsgRspAction.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2MsgRspAction.setDescription("This object represents a particular action taken by the gateway.")
_CGtpv2CreateSessRsps_Type = Counter32
_CGtpv2CreateSessRsps_Object = MibTableColumn
cGtpv2CreateSessRsps = _CGtpv2CreateSessRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 2),
    _CGtpv2CreateSessRsps_Type()
)
cGtpv2CreateSessRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2CreateSessRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2CreateSessRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2CreateSessRsps.setDescription("This object represents the total number of Create-Session response messages handled by the gateway.")
_CGtpv2DeleteSessRsps_Type = Counter32
_CGtpv2DeleteSessRsps_Object = MibTableColumn
cGtpv2DeleteSessRsps = _CGtpv2DeleteSessRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 3),
    _CGtpv2DeleteSessRsps_Type()
)
cGtpv2DeleteSessRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2DeleteSessRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2DeleteSessRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2DeleteSessRsps.setDescription("This object represents the total number of Delete-Session response messages handled by the gateway.")
_CGtpv2CreateBearerRsps_Type = Counter32
_CGtpv2CreateBearerRsps_Object = MibTableColumn
cGtpv2CreateBearerRsps = _CGtpv2CreateBearerRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 4),
    _CGtpv2CreateBearerRsps_Type()
)
cGtpv2CreateBearerRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2CreateBearerRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2CreateBearerRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2CreateBearerRsps.setDescription("This object represents the total number of Create-Bearer response messages handled by the gateway.")
_CGtpv2ModifyBearerRsps_Type = Counter32
_CGtpv2ModifyBearerRsps_Object = MibTableColumn
cGtpv2ModifyBearerRsps = _CGtpv2ModifyBearerRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 5),
    _CGtpv2ModifyBearerRsps_Type()
)
cGtpv2ModifyBearerRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2ModifyBearerRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2ModifyBearerRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2ModifyBearerRsps.setDescription("This object represents the total number of Modify-Bearer response messages handled by the gateway.")
_CGtpv2UpdateBearerRsps_Type = Counter32
_CGtpv2UpdateBearerRsps_Object = MibTableColumn
cGtpv2UpdateBearerRsps = _CGtpv2UpdateBearerRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 6),
    _CGtpv2UpdateBearerRsps_Type()
)
cGtpv2UpdateBearerRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2UpdateBearerRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2UpdateBearerRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2UpdateBearerRsps.setDescription("This object represents the total number of Update-Bearer response messages handled by the gateway.")
_CGtpv2DeleteBearerRsps_Type = Counter32
_CGtpv2DeleteBearerRsps_Object = MibTableColumn
cGtpv2DeleteBearerRsps = _CGtpv2DeleteBearerRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 7),
    _CGtpv2DeleteBearerRsps_Type()
)
cGtpv2DeleteBearerRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2DeleteBearerRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2DeleteBearerRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2DeleteBearerRsps.setDescription("This object represents the total number of Delete-Bearer response messages handled by the gateway.")
_CGtpv2ModifyBearerFailInds_Type = Counter32
_CGtpv2ModifyBearerFailInds_Object = MibTableColumn
cGtpv2ModifyBearerFailInds = _CGtpv2ModifyBearerFailInds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 8),
    _CGtpv2ModifyBearerFailInds_Type()
)
cGtpv2ModifyBearerFailInds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2ModifyBearerFailInds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2ModifyBearerFailInds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2ModifyBearerFailInds.setDescription("This object represents the total number of Modify-Bearer failure indication message handled by the gateway.")
_CGtpv2DeleteBearerFailInds_Type = Counter32
_CGtpv2DeleteBearerFailInds_Object = MibTableColumn
cGtpv2DeleteBearerFailInds = _CGtpv2DeleteBearerFailInds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 9),
    _CGtpv2DeleteBearerFailInds_Type()
)
cGtpv2DeleteBearerFailInds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2DeleteBearerFailInds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2DeleteBearerFailInds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2DeleteBearerFailInds.setDescription("This object represents the total number of Delete-Bearer failure indication message handled by the gateway.")
_CGtpv2BearerResrcFailInds_Type = Counter32
_CGtpv2BearerResrcFailInds_Object = MibTableColumn
cGtpv2BearerResrcFailInds = _CGtpv2BearerResrcFailInds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 10),
    _CGtpv2BearerResrcFailInds_Type()
)
cGtpv2BearerResrcFailInds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2BearerResrcFailInds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2BearerResrcFailInds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2BearerResrcFailInds.setDescription("This object represents the total number of Bearer-Resource failure indication message handled by the gateway.")
_CGtpv2DeletePdnConnSetRsps_Type = Counter32
_CGtpv2DeletePdnConnSetRsps_Object = MibTableColumn
cGtpv2DeletePdnConnSetRsps = _CGtpv2DeletePdnConnSetRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 11),
    _CGtpv2DeletePdnConnSetRsps_Type()
)
cGtpv2DeletePdnConnSetRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2DeletePdnConnSetRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2DeletePdnConnSetRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2DeletePdnConnSetRsps.setDescription("This object represents the total number of Delete-PDN-Connection-Set response messages handled by the gateway.")
_CGtpv2RelAccessBearerRsps_Type = Counter32
_CGtpv2RelAccessBearerRsps_Object = MibTableColumn
cGtpv2RelAccessBearerRsps = _CGtpv2RelAccessBearerRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 12),
    _CGtpv2RelAccessBearerRsps_Type()
)
cGtpv2RelAccessBearerRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2RelAccessBearerRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2RelAccessBearerRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2RelAccessBearerRsps.setDescription("This object represents the total number of Release-Access-Bearer response messages handled by the gateway.")
_CGtpv2DownlinkDataNotifAcks_Type = Counter32
_CGtpv2DownlinkDataNotifAcks_Object = MibTableColumn
cGtpv2DownlinkDataNotifAcks = _CGtpv2DownlinkDataNotifAcks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 13),
    _CGtpv2DownlinkDataNotifAcks_Type()
)
cGtpv2DownlinkDataNotifAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2DownlinkDataNotifAcks.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2DownlinkDataNotifAcks.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2DownlinkDataNotifAcks.setDescription("This object represents the total number of Downlink-Data-Notification acknowledgement messages handled by the gateway.")
_CGtpv2DownlinkDataNotifFailInds_Type = Counter32
_CGtpv2DownlinkDataNotifFailInds_Object = MibTableColumn
cGtpv2DownlinkDataNotifFailInds = _CGtpv2DownlinkDataNotifFailInds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 14),
    _CGtpv2DownlinkDataNotifFailInds_Type()
)
cGtpv2DownlinkDataNotifFailInds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2DownlinkDataNotifFailInds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2DownlinkDataNotifFailInds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2DownlinkDataNotifFailInds.setDescription("This object represents the total number of Downlink-Data-Notification failure indication messages handled by the gateway.")
_CGtpv2CreateIndirectTunnelRsps_Type = Counter32
_CGtpv2CreateIndirectTunnelRsps_Object = MibTableColumn
cGtpv2CreateIndirectTunnelRsps = _CGtpv2CreateIndirectTunnelRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 15),
    _CGtpv2CreateIndirectTunnelRsps_Type()
)
cGtpv2CreateIndirectTunnelRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2CreateIndirectTunnelRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2CreateIndirectTunnelRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2CreateIndirectTunnelRsps.setDescription("This object represents the total number of Indirect-Tunnel-Create response messages handled by the gateway.")
_CGtpv2DeleteIndirectTunnelRsps_Type = Counter32
_CGtpv2DeleteIndirectTunnelRsps_Object = MibTableColumn
cGtpv2DeleteIndirectTunnelRsps = _CGtpv2DeleteIndirectTunnelRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 16),
    _CGtpv2DeleteIndirectTunnelRsps_Type()
)
cGtpv2DeleteIndirectTunnelRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2DeleteIndirectTunnelRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2DeleteIndirectTunnelRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2DeleteIndirectTunnelRsps.setDescription("This object represents the total number of Indirect-Tunnel-Delete response messages handled by the gateway.")
_CGtpv2SuspendNotifAcks_Type = Counter32
_CGtpv2SuspendNotifAcks_Object = MibTableColumn
cGtpv2SuspendNotifAcks = _CGtpv2SuspendNotifAcks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 17),
    _CGtpv2SuspendNotifAcks_Type()
)
cGtpv2SuspendNotifAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2SuspendNotifAcks.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2SuspendNotifAcks.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2SuspendNotifAcks.setDescription("This object represents the total number of Suspend-Notification acknowledgments handled by the gateway.")
_CGtpv2ResumeNotifAck_Type = Counter32
_CGtpv2ResumeNotifAck_Object = MibTableColumn
cGtpv2ResumeNotifAck = _CGtpv2ResumeNotifAck_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 18),
    _CGtpv2ResumeNotifAck_Type()
)
cGtpv2ResumeNotifAck.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2ResumeNotifAck.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2ResumeNotifAck.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2ResumeNotifAck.setDescription("This object represents the total number of Resume-Notification acknowledgments messages handled by the gateway.")
_CGtpv2EchoRsps_Type = Counter32
_CGtpv2EchoRsps_Object = MibTableColumn
cGtpv2EchoRsps = _CGtpv2EchoRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 4, 1, 19),
    _CGtpv2EchoRsps_Type()
)
cGtpv2EchoRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2EchoRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2EchoRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2EchoRsps.setDescription("This object represents the total number of echo response messages handled by the gateway.")
_CGtpv2SentStopPageInds_Type = Counter32
_CGtpv2SentStopPageInds_Object = MibScalar
cGtpv2SentStopPageInds = _CGtpv2SentStopPageInds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 5),
    _CGtpv2SentStopPageInds_Type()
)
cGtpv2SentStopPageInds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2SentStopPageInds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2SentStopPageInds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2SentStopPageInds.setDescription("This object represents the total number of Stop-Paging-Indication messages handled by the gateway.")
_CGtpv2Initv2tov1Handoffs_Type = Counter32
_CGtpv2Initv2tov1Handoffs_Object = MibScalar
cGtpv2Initv2tov1Handoffs = _CGtpv2Initv2tov1Handoffs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 6),
    _CGtpv2Initv2tov1Handoffs_Type()
)
cGtpv2Initv2tov1Handoffs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2Initv2tov1Handoffs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2Initv2tov1Handoffs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2Initv2tov1Handoffs.setDescription("This object represents the total number of GTPv2 to GTPv1 handoff initiated in the gateway.")
_CGtpv2Succv2tov1Handoffs_Type = Counter32
_CGtpv2Succv2tov1Handoffs_Object = MibScalar
cGtpv2Succv2tov1Handoffs = _CGtpv2Succv2tov1Handoffs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 7),
    _CGtpv2Succv2tov1Handoffs_Type()
)
cGtpv2Succv2tov1Handoffs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2Succv2tov1Handoffs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2Succv2tov1Handoffs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2Succv2tov1Handoffs.setDescription("This object represents the total number of successful GTPv2 to GTPv1 handoff that has occured in the gateway.")
_CGtpv2Initv1tov2Handoffs_Type = Counter32
_CGtpv2Initv1tov2Handoffs_Object = MibScalar
cGtpv2Initv1tov2Handoffs = _CGtpv2Initv1tov2Handoffs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 8),
    _CGtpv2Initv1tov2Handoffs_Type()
)
cGtpv2Initv1tov2Handoffs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2Initv1tov2Handoffs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2Initv1tov2Handoffs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2Initv1tov2Handoffs.setDescription("This object represents the total number of GTPv1 to GTPv2 handoff initiated in the gateway.")
_CGtpv2Succv1tov2Handoffs_Type = Counter32
_CGtpv2Succv1tov2Handoffs_Object = MibScalar
cGtpv2Succv1tov2Handoffs = _CGtpv2Succv1tov2Handoffs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 9),
    _CGtpv2Succv1tov2Handoffs_Type()
)
cGtpv2Succv1tov2Handoffs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2Succv1tov2Handoffs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2Succv1tov2Handoffs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2Succv1tov2Handoffs.setDescription("This object represents the total number of successful GTPv1 to GTPv2 handoff that has occured in the gateway.")
_CGtpv2TotalN3Retransmits_Type = Counter32
_CGtpv2TotalN3Retransmits_Object = MibScalar
cGtpv2TotalN3Retransmits = _CGtpv2TotalN3Retransmits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 1, 10),
    _CGtpv2TotalN3Retransmits_Type()
)
cGtpv2TotalN3Retransmits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpv2TotalN3Retransmits.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2TotalN3Retransmits.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpv2TotalN3Retransmits.setDescription("This object represents the total number of N3 retransmits that has occured in the gateway.")
_CGtpPathGtpv2Statistics_ObjectIdentity = ObjectIdentity
cGtpPathGtpv2Statistics = _CGtpPathGtpv2Statistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2)
)
_CGtpPathGtpv2StatisticsTable_Object = MibTable
cGtpPathGtpv2StatisticsTable = _CGtpPathGtpv2StatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cGtpPathGtpv2StatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathGtpv2StatisticsTable.setDescription("This table provides the statistics for each GTP path established. A row is created when a GTP path is established and deleted when the GTP path gets removed. This table has an one-to-one relationship with cGtpPathStatisticsTable of CISCO-GTP-MIB. There exists a row in this table for each row of cGtpPathStatisticsTable.")
_CGtpPathGtpv2StatisticsEntry_Object = MibTableRow
cGtpPathGtpv2StatisticsEntry = _CGtpPathGtpv2StatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    cGtpPathGtpv2StatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathGtpv2StatisticsEntry.setDescription("Each entry represents a conceptual row in cGtpPathGtpv2StatisticsTable and corresponds to the GTPv2 message statistics for each GTP path established.")
_CGtpPathDroppedSigMsgs_Type = Counter32
_CGtpPathDroppedSigMsgs_Object = MibTableColumn
cGtpPathDroppedSigMsgs = _CGtpPathDroppedSigMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 1, 1, 1),
    _CGtpPathDroppedSigMsgs_Type()
)
cGtpPathDroppedSigMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathDroppedSigMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathDroppedSigMsgs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathDroppedSigMsgs.setDescription("This object represents the total number of GTPv2 control plane messages dropped on a GTP path.")
_CGtpPathSentStopPageInds_Type = Counter32
_CGtpPathSentStopPageInds_Object = MibTableColumn
cGtpPathSentStopPageInds = _CGtpPathSentStopPageInds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 1, 1, 2),
    _CGtpPathSentStopPageInds_Type()
)
cGtpPathSentStopPageInds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathSentStopPageInds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathSentStopPageInds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathSentStopPageInds.setDescription("This object represents the total number of Stop-Paging-Indication messages handled on the GTP path.")
_CGtpPathGtpv2ReqMsgTable_Object = MibTable
cGtpPathGtpv2ReqMsgTable = _CGtpPathGtpv2ReqMsgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cGtpPathGtpv2ReqMsgTable.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathGtpv2ReqMsgTable.setDescription("This table provides the statistics about the GTPv2 request messages handled by the gateway on a GTP path established. This table has an expansion dependent relationship with cGtpPathTable of CISCO-GTP-MIB. For each row of cGtpPathTable, there exists one or more rows in cGtpPathGtpv2ReqMsgTable.")
_CGtpPathGtpv2ReqMsgEntry_Object = MibTableRow
cGtpPathGtpv2ReqMsgEntry = _CGtpPathGtpv2ReqMsgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1)
)
cGtpPathGtpv2ReqMsgEntry.setIndexNames(
    (0, "CISCO-GTP-MIB", "cGtpPathAddressType"),
    (0, "CISCO-GTP-MIB", "cGtpPathAddress"),
    (0, "CISCO-GTP-MIB", "cGtpPathPort"),
    (0, "CISCO-GTPV2-MIB", "cGtpPathMsgReqAction"),
)
if mibBuilder.loadTexts:
    cGtpPathGtpv2ReqMsgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathGtpv2ReqMsgEntry.setDescription("Each entry represents a conceptual row in cGtpPathGtpv2ReqMsgTable and corresponds to the statistics related to the GTPv2 request messages handled by the gateway for each GTP path.")
_CGtpPathMsgReqAction_Type = CGtpv2Action
_CGtpPathMsgReqAction_Object = MibTableColumn
cGtpPathMsgReqAction = _CGtpPathMsgReqAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1, 1),
    _CGtpPathMsgReqAction_Type()
)
cGtpPathMsgReqAction.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGtpPathMsgReqAction.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathMsgReqAction.setDescription("This object represents a particular action taken by the gateway.")
_CGtpPathCreateSessReqs_Type = Counter32
_CGtpPathCreateSessReqs_Object = MibTableColumn
cGtpPathCreateSessReqs = _CGtpPathCreateSessReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1, 2),
    _CGtpPathCreateSessReqs_Type()
)
cGtpPathCreateSessReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathCreateSessReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathCreateSessReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathCreateSessReqs.setDescription("This object represents the total number of Create-Session request messages handled on a GTP path.")
_CGtpPathDeleteSessReqs_Type = Counter32
_CGtpPathDeleteSessReqs_Object = MibTableColumn
cGtpPathDeleteSessReqs = _CGtpPathDeleteSessReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1, 3),
    _CGtpPathDeleteSessReqs_Type()
)
cGtpPathDeleteSessReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathDeleteSessReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathDeleteSessReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathDeleteSessReqs.setDescription("This object represents the total number of Delete-Session request messages handled on a GTP path.")
_CGtpPathCreateBearerReqs_Type = Counter32
_CGtpPathCreateBearerReqs_Object = MibTableColumn
cGtpPathCreateBearerReqs = _CGtpPathCreateBearerReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1, 4),
    _CGtpPathCreateBearerReqs_Type()
)
cGtpPathCreateBearerReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathCreateBearerReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathCreateBearerReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathCreateBearerReqs.setDescription("This object represents the total number of Create-Bearer request messages handled on a GTP path.")
_CGtpPathModifyBearerReqs_Type = Counter32
_CGtpPathModifyBearerReqs_Object = MibTableColumn
cGtpPathModifyBearerReqs = _CGtpPathModifyBearerReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1, 5),
    _CGtpPathModifyBearerReqs_Type()
)
cGtpPathModifyBearerReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathModifyBearerReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathModifyBearerReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathModifyBearerReqs.setDescription("This object represents the total number of Modify-Bearer request messages handled on a GTP path.")
_CGtpPathUpdateBearerReqs_Type = Counter32
_CGtpPathUpdateBearerReqs_Object = MibTableColumn
cGtpPathUpdateBearerReqs = _CGtpPathUpdateBearerReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1, 6),
    _CGtpPathUpdateBearerReqs_Type()
)
cGtpPathUpdateBearerReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathUpdateBearerReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathUpdateBearerReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathUpdateBearerReqs.setDescription("This object represents the total number of Update-Bearer request messages handled on a GTP path.")
_CGtpPathDeleteBearerReqs_Type = Counter32
_CGtpPathDeleteBearerReqs_Object = MibTableColumn
cGtpPathDeleteBearerReqs = _CGtpPathDeleteBearerReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1, 7),
    _CGtpPathDeleteBearerReqs_Type()
)
cGtpPathDeleteBearerReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathDeleteBearerReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathDeleteBearerReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathDeleteBearerReqs.setDescription("This object represents the total number of Delete-Bearer request messages handled on a GTP path.")
_CGtpPathChangeNotifReqs_Type = Counter32
_CGtpPathChangeNotifReqs_Object = MibTableColumn
cGtpPathChangeNotifReqs = _CGtpPathChangeNotifReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1, 8),
    _CGtpPathChangeNotifReqs_Type()
)
cGtpPathChangeNotifReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathChangeNotifReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathChangeNotifReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathChangeNotifReqs.setDescription("This object represents the total number of Change-Notification request messages handled on a GTP path.")
_CGtpPathModifyBearerCmds_Type = Counter32
_CGtpPathModifyBearerCmds_Object = MibTableColumn
cGtpPathModifyBearerCmds = _CGtpPathModifyBearerCmds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1, 9),
    _CGtpPathModifyBearerCmds_Type()
)
cGtpPathModifyBearerCmds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathModifyBearerCmds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathModifyBearerCmds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathModifyBearerCmds.setDescription("This object represents the total number of Modify-Bearer command messages handled on a GTP path.")
_CGtpPathDeleteBearerCmds_Type = Counter32
_CGtpPathDeleteBearerCmds_Object = MibTableColumn
cGtpPathDeleteBearerCmds = _CGtpPathDeleteBearerCmds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1, 10),
    _CGtpPathDeleteBearerCmds_Type()
)
cGtpPathDeleteBearerCmds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathDeleteBearerCmds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathDeleteBearerCmds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathDeleteBearerCmds.setDescription("This object represents the total number of Delete-Bearer command messages handled on a GTP path.")
_CGtpPathBearerResrcCmds_Type = Counter32
_CGtpPathBearerResrcCmds_Object = MibTableColumn
cGtpPathBearerResrcCmds = _CGtpPathBearerResrcCmds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1, 11),
    _CGtpPathBearerResrcCmds_Type()
)
cGtpPathBearerResrcCmds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathBearerResrcCmds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathBearerResrcCmds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathBearerResrcCmds.setDescription("This object represents the total number of Bearer-Resource command messages handled on a GTP path.")
_CGtpPathDeletePdnConnSetReqs_Type = Counter32
_CGtpPathDeletePdnConnSetReqs_Object = MibTableColumn
cGtpPathDeletePdnConnSetReqs = _CGtpPathDeletePdnConnSetReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1, 12),
    _CGtpPathDeletePdnConnSetReqs_Type()
)
cGtpPathDeletePdnConnSetReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathDeletePdnConnSetReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathDeletePdnConnSetReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathDeletePdnConnSetReqs.setDescription("This object represents the total number of Delete-PDN-Connection-Set request messages handled on the GTP path.")
_CGtpPathRelAccessBearerReqs_Type = Counter32
_CGtpPathRelAccessBearerReqs_Object = MibTableColumn
cGtpPathRelAccessBearerReqs = _CGtpPathRelAccessBearerReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1, 13),
    _CGtpPathRelAccessBearerReqs_Type()
)
cGtpPathRelAccessBearerReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathRelAccessBearerReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathRelAccessBearerReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathRelAccessBearerReqs.setDescription("This object represents the total number of Release-Access-Bearer request messages handled on the GTP path.")
_CGtpPathDownlinkDataNotifs_Type = Counter32
_CGtpPathDownlinkDataNotifs_Object = MibTableColumn
cGtpPathDownlinkDataNotifs = _CGtpPathDownlinkDataNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1, 14),
    _CGtpPathDownlinkDataNotifs_Type()
)
cGtpPathDownlinkDataNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathDownlinkDataNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathDownlinkDataNotifs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathDownlinkDataNotifs.setDescription("This object represents the total number of Downlink-Data-Notification messages handled on the GTP path.")
_CGtpPathSuspendNotifs_Type = Counter32
_CGtpPathSuspendNotifs_Object = MibTableColumn
cGtpPathSuspendNotifs = _CGtpPathSuspendNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1, 15),
    _CGtpPathSuspendNotifs_Type()
)
cGtpPathSuspendNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathSuspendNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathSuspendNotifs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathSuspendNotifs.setDescription("This object represents the total number of Suspend-Notification messages handled on the GTP path.")
_CGtpPathResumeNotifs_Type = Counter32
_CGtpPathResumeNotifs_Object = MibTableColumn
cGtpPathResumeNotifs = _CGtpPathResumeNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1, 16),
    _CGtpPathResumeNotifs_Type()
)
cGtpPathResumeNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathResumeNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathResumeNotifs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathResumeNotifs.setDescription("This object represents the total number of Resume-Notification messages handled on the GTP path.")
_CGtpPathEchoReqs_Type = Counter32
_CGtpPathEchoReqs_Object = MibTableColumn
cGtpPathEchoReqs = _CGtpPathEchoReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1, 17),
    _CGtpPathEchoReqs_Type()
)
cGtpPathEchoReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathEchoReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathEchoReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathEchoReqs.setDescription("This object represents the total number of echo request messages handled on the GTP path.")
_CGtpPathVerNotSupported_Type = Counter32
_CGtpPathVerNotSupported_Object = MibTableColumn
cGtpPathVerNotSupported = _CGtpPathVerNotSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 2, 1, 18),
    _CGtpPathVerNotSupported_Type()
)
cGtpPathVerNotSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathVerNotSupported.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathVerNotSupported.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathVerNotSupported.setDescription("This object represents the total number of version not supported messages handled on the GTP path.")
_CGtpPathGtpv2RspMsgTable_Object = MibTable
cGtpPathGtpv2RspMsgTable = _CGtpPathGtpv2RspMsgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cGtpPathGtpv2RspMsgTable.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathGtpv2RspMsgTable.setDescription("This table provides the statistics about the GTPv2 response messages handled by the gateway on a GTP path established. This table has an expansion dependent relationship with cGtpPathTable of CISCO-GTP-MIB. For each row of cGtpPathTable, there exists one or more rows in cGtpPathGtpv2RspMsgTable.")
_CGtpPathGtpv2RspMsgEntry_Object = MibTableRow
cGtpPathGtpv2RspMsgEntry = _CGtpPathGtpv2RspMsgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3, 1)
)
cGtpPathGtpv2RspMsgEntry.setIndexNames(
    (0, "CISCO-GTP-MIB", "cGtpPathAddressType"),
    (0, "CISCO-GTP-MIB", "cGtpPathAddress"),
    (0, "CISCO-GTP-MIB", "cGtpPathPort"),
    (0, "CISCO-GTPV2-MIB", "cGtpPathMsgRspAction"),
)
if mibBuilder.loadTexts:
    cGtpPathGtpv2RspMsgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathGtpv2RspMsgEntry.setDescription("Each entry represents a conceptual row in cGtpPathGtpv2RspMsgTable and corresponds to the statistics related to the GTPv2 response messages handled by the gateway for each GTP path.")
_CGtpPathMsgRspAction_Type = CGtpv2Action
_CGtpPathMsgRspAction_Object = MibTableColumn
cGtpPathMsgRspAction = _CGtpPathMsgRspAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3, 1, 1),
    _CGtpPathMsgRspAction_Type()
)
cGtpPathMsgRspAction.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGtpPathMsgRspAction.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathMsgRspAction.setDescription("This object represents a particular action taken by the gateway.")
_CGtpPathCreateSessRsps_Type = Counter32
_CGtpPathCreateSessRsps_Object = MibTableColumn
cGtpPathCreateSessRsps = _CGtpPathCreateSessRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3, 1, 2),
    _CGtpPathCreateSessRsps_Type()
)
cGtpPathCreateSessRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathCreateSessRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathCreateSessRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathCreateSessRsps.setDescription("This object represents the total number of Create-Session response messages handled on a GTP path.")
_CGtpPathDeleteSessRsps_Type = Counter32
_CGtpPathDeleteSessRsps_Object = MibTableColumn
cGtpPathDeleteSessRsps = _CGtpPathDeleteSessRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3, 1, 3),
    _CGtpPathDeleteSessRsps_Type()
)
cGtpPathDeleteSessRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathDeleteSessRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathDeleteSessRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathDeleteSessRsps.setDescription("This object represents the total number of Delete-Session response messages handled on a GTP path.")
_CGtpPathCreateBearerRsps_Type = Counter32
_CGtpPathCreateBearerRsps_Object = MibTableColumn
cGtpPathCreateBearerRsps = _CGtpPathCreateBearerRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3, 1, 4),
    _CGtpPathCreateBearerRsps_Type()
)
cGtpPathCreateBearerRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathCreateBearerRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathCreateBearerRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathCreateBearerRsps.setDescription("This object represents the total number of Create-Bearer response messages handled on a GTP path.")
_CGtpPathModifyBearerRsps_Type = Counter32
_CGtpPathModifyBearerRsps_Object = MibTableColumn
cGtpPathModifyBearerRsps = _CGtpPathModifyBearerRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3, 1, 5),
    _CGtpPathModifyBearerRsps_Type()
)
cGtpPathModifyBearerRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathModifyBearerRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathModifyBearerRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathModifyBearerRsps.setDescription("This object represents the total number of Modify-Bearer response messages handled on a GTP path.")
_CGtpPathUpdateBearerRsps_Type = Counter32
_CGtpPathUpdateBearerRsps_Object = MibTableColumn
cGtpPathUpdateBearerRsps = _CGtpPathUpdateBearerRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3, 1, 6),
    _CGtpPathUpdateBearerRsps_Type()
)
cGtpPathUpdateBearerRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathUpdateBearerRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathUpdateBearerRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathUpdateBearerRsps.setDescription("This object represents the total number of Update-Bearer response messages handled on a GTP path.")
_CGtpPathDeleteBearerRsps_Type = Counter32
_CGtpPathDeleteBearerRsps_Object = MibTableColumn
cGtpPathDeleteBearerRsps = _CGtpPathDeleteBearerRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3, 1, 7),
    _CGtpPathDeleteBearerRsps_Type()
)
cGtpPathDeleteBearerRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathDeleteBearerRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathDeleteBearerRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathDeleteBearerRsps.setDescription("This object represents the total number of Delete-Bearer response messages handled on a GTP path.")
_CGtpPathModifyBearerFailInds_Type = Counter32
_CGtpPathModifyBearerFailInds_Object = MibTableColumn
cGtpPathModifyBearerFailInds = _CGtpPathModifyBearerFailInds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3, 1, 8),
    _CGtpPathModifyBearerFailInds_Type()
)
cGtpPathModifyBearerFailInds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathModifyBearerFailInds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathModifyBearerFailInds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathModifyBearerFailInds.setDescription("This object represents the total number of Modify-Bearer failure indication message handled on a GTP path.")
_CGtpPathDeleteBearerFailInds_Type = Counter32
_CGtpPathDeleteBearerFailInds_Object = MibTableColumn
cGtpPathDeleteBearerFailInds = _CGtpPathDeleteBearerFailInds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3, 1, 9),
    _CGtpPathDeleteBearerFailInds_Type()
)
cGtpPathDeleteBearerFailInds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathDeleteBearerFailInds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathDeleteBearerFailInds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathDeleteBearerFailInds.setDescription("This object represents the total number of Delete-Bearer failure indication message handled on a GTP path.")
_CGtpPathBearerResrcFailInds_Type = Counter32
_CGtpPathBearerResrcFailInds_Object = MibTableColumn
cGtpPathBearerResrcFailInds = _CGtpPathBearerResrcFailInds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3, 1, 10),
    _CGtpPathBearerResrcFailInds_Type()
)
cGtpPathBearerResrcFailInds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathBearerResrcFailInds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathBearerResrcFailInds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathBearerResrcFailInds.setDescription("This object represents the total number of Bearer-Resource failure indication message handled on a GTP path.")
_CGtpPathDeletePdnConnSetRsps_Type = Counter32
_CGtpPathDeletePdnConnSetRsps_Object = MibTableColumn
cGtpPathDeletePdnConnSetRsps = _CGtpPathDeletePdnConnSetRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3, 1, 11),
    _CGtpPathDeletePdnConnSetRsps_Type()
)
cGtpPathDeletePdnConnSetRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathDeletePdnConnSetRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathDeletePdnConnSetRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathDeletePdnConnSetRsps.setDescription("This object represents the total number of Delete-PDN-Connection-Set response messages handled on a GTP path.")
_CGtpPathRelAccessBearerRsps_Type = Counter32
_CGtpPathRelAccessBearerRsps_Object = MibTableColumn
cGtpPathRelAccessBearerRsps = _CGtpPathRelAccessBearerRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3, 1, 12),
    _CGtpPathRelAccessBearerRsps_Type()
)
cGtpPathRelAccessBearerRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathRelAccessBearerRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathRelAccessBearerRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathRelAccessBearerRsps.setDescription("This object represents the total number of Release-Access-Bearer response messages handled on a GTP path.")
_CGtpPathDownlinkDataNotifAcks_Type = Counter32
_CGtpPathDownlinkDataNotifAcks_Object = MibTableColumn
cGtpPathDownlinkDataNotifAcks = _CGtpPathDownlinkDataNotifAcks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3, 1, 13),
    _CGtpPathDownlinkDataNotifAcks_Type()
)
cGtpPathDownlinkDataNotifAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathDownlinkDataNotifAcks.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathDownlinkDataNotifAcks.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathDownlinkDataNotifAcks.setDescription("This object represents the total number of Downlink-Data-Notification acknowledgements handled on a GTP path.")
_CGtpPathDownlinkDataNotifFailInds_Type = Counter32
_CGtpPathDownlinkDataNotifFailInds_Object = MibTableColumn
cGtpPathDownlinkDataNotifFailInds = _CGtpPathDownlinkDataNotifFailInds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3, 1, 14),
    _CGtpPathDownlinkDataNotifFailInds_Type()
)
cGtpPathDownlinkDataNotifFailInds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathDownlinkDataNotifFailInds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathDownlinkDataNotifFailInds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathDownlinkDataNotifFailInds.setDescription("This object represents the total number of Downlink-Data-Notification failed indication messages handled on a GTP path.")
_CGtpPathSuspendNotifAcks_Type = Counter32
_CGtpPathSuspendNotifAcks_Object = MibTableColumn
cGtpPathSuspendNotifAcks = _CGtpPathSuspendNotifAcks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3, 1, 15),
    _CGtpPathSuspendNotifAcks_Type()
)
cGtpPathSuspendNotifAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathSuspendNotifAcks.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathSuspendNotifAcks.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathSuspendNotifAcks.setDescription("This object represents the total number of Suspend-Notification acknowledgment messages handled in a GTP path.")
_CGtpPathResumeNotifAcks_Type = Counter32
_CGtpPathResumeNotifAcks_Object = MibTableColumn
cGtpPathResumeNotifAcks = _CGtpPathResumeNotifAcks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3, 1, 16),
    _CGtpPathResumeNotifAcks_Type()
)
cGtpPathResumeNotifAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathResumeNotifAcks.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathResumeNotifAcks.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathResumeNotifAcks.setDescription("This object represents the total number of Resume-Notification acknowledgment messages handled on a GTP path.")
_CGtpPathEchoRsps_Type = Counter32
_CGtpPathEchoRsps_Object = MibTableColumn
cGtpPathEchoRsps = _CGtpPathEchoRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 2, 3, 1, 17),
    _CGtpPathEchoRsps_Type()
)
cGtpPathEchoRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathEchoRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathEchoRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathEchoRsps.setDescription("This object represents the total number of echo response messages handled on a GTP path.")
_CGtpPathHistGtpv2Statistics_ObjectIdentity = ObjectIdentity
cGtpPathHistGtpv2Statistics = _CGtpPathHistGtpv2Statistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3)
)
_CGtpPathHistGtpv2StatisticsTable_Object = MibTable
cGtpPathHistGtpv2StatisticsTable = _CGtpPathHistGtpv2StatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cGtpPathHistGtpv2StatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistGtpv2StatisticsTable.setDescription("This table provides the GTPv2 statistics for those GTP paths that have been deleted. A row is created when a GTP path is removed and deleted when the GTP path entry limit, given by the object cGtpPathHistoryLimit, is reached. The least recent paths will be removed once the limit is reached. This table has an one-to-one relationship with cGtpPathStatisticsHistoryTable of CISCO-GTP-MIB. There exists a row in this table for each row of cGtpPathStatisticsHistoryTable.")
_CGtpPathHistGtpv2StatisticsEntry_Object = MibTableRow
cGtpPathHistGtpv2StatisticsEntry = _CGtpPathHistGtpv2StatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 1, 1)
)
if mibBuilder.loadTexts:
    cGtpPathHistGtpv2StatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistGtpv2StatisticsEntry.setDescription("Each entry represents a conceptual row in cGtpPathHistGtpv2StatisticsTable and corresponds to the GTPv2 statistics on a specific historic GTP path.")
_CGtpPathHistDroppedSigMsgs_Type = Counter32
_CGtpPathHistDroppedSigMsgs_Object = MibTableColumn
cGtpPathHistDroppedSigMsgs = _CGtpPathHistDroppedSigMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 1, 1, 1),
    _CGtpPathHistDroppedSigMsgs_Type()
)
cGtpPathHistDroppedSigMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistDroppedSigMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistDroppedSigMsgs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistDroppedSigMsgs.setDescription("This object represents the total number of GTPv2 control plane message dropped.")
_CGtpPathHistSentStopPageInds_Type = Counter32
_CGtpPathHistSentStopPageInds_Object = MibTableColumn
cGtpPathHistSentStopPageInds = _CGtpPathHistSentStopPageInds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 1, 1, 2),
    _CGtpPathHistSentStopPageInds_Type()
)
cGtpPathHistSentStopPageInds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistSentStopPageInds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistSentStopPageInds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistSentStopPageInds.setDescription("This object represents the history of the total number of Stop-Paging-Indication messages sent on a GTP path.")
_CGtpPathHistGtpv2ReqMsgTable_Object = MibTable
cGtpPathHistGtpv2ReqMsgTable = _CGtpPathHistGtpv2ReqMsgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cGtpPathHistGtpv2ReqMsgTable.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistGtpv2ReqMsgTable.setDescription("This table provides the statistics for the GTPv2 request message handled on a GTP path that has since been deleted and has an entry in cGtpPathStatisticsHistoryTable. This table has an expansion dependent relationship with cGtpPathStatisticsHistoryTable of CISCO-GTP-MIB. For each row of cGtpPathStatisticsHistoryTable, there exists one or more rows in cGtpPathHistGtpv2ReqMsgTable.")
_CGtpPathHistGtpv2ReqMsgEntry_Object = MibTableRow
cGtpPathHistGtpv2ReqMsgEntry = _CGtpPathHistGtpv2ReqMsgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1)
)
cGtpPathHistGtpv2ReqMsgEntry.setIndexNames(
    (0, "CISCO-GTP-MIB", "cGtpHistIndex"),
    (0, "CISCO-GTP-MIB", "cGtpHistRemoteAddrType"),
    (0, "CISCO-GTP-MIB", "cGtpHistRemoteAddress"),
    (0, "CISCO-GTP-MIB", "cGtpHistRemotePort"),
    (0, "CISCO-GTPV2-MIB", "cGtpPathHistMsgReqAction"),
)
if mibBuilder.loadTexts:
    cGtpPathHistGtpv2ReqMsgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistGtpv2ReqMsgEntry.setDescription("Each entry represents a conceptual row in cGtpPathHistGtpv2ReqMsgTable and corresponds to the statistics of the GTPv2 request messages handled by the gateway for each historic GTP path.")
_CGtpPathHistMsgReqAction_Type = CGtpv2Action
_CGtpPathHistMsgReqAction_Object = MibTableColumn
cGtpPathHistMsgReqAction = _CGtpPathHistMsgReqAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1, 1),
    _CGtpPathHistMsgReqAction_Type()
)
cGtpPathHistMsgReqAction.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGtpPathHistMsgReqAction.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistMsgReqAction.setDescription("This object represents a particular action taken by the gateway.")
_CGtpPathHistCreateSessReqs_Type = Counter32
_CGtpPathHistCreateSessReqs_Object = MibTableColumn
cGtpPathHistCreateSessReqs = _CGtpPathHistCreateSessReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1, 2),
    _CGtpPathHistCreateSessReqs_Type()
)
cGtpPathHistCreateSessReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistCreateSessReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistCreateSessReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistCreateSessReqs.setDescription("This object represents the total number of Create-Session request messages handled on a GTP path.")
_CGtpPathHistDeleteSessReqs_Type = Counter32
_CGtpPathHistDeleteSessReqs_Object = MibTableColumn
cGtpPathHistDeleteSessReqs = _CGtpPathHistDeleteSessReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1, 3),
    _CGtpPathHistDeleteSessReqs_Type()
)
cGtpPathHistDeleteSessReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistDeleteSessReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistDeleteSessReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistDeleteSessReqs.setDescription("This object represents the total number of Delete-Session request messages handled on a GTP path.")
_CGtpPathHistCreateBearerReqs_Type = Counter32
_CGtpPathHistCreateBearerReqs_Object = MibTableColumn
cGtpPathHistCreateBearerReqs = _CGtpPathHistCreateBearerReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1, 4),
    _CGtpPathHistCreateBearerReqs_Type()
)
cGtpPathHistCreateBearerReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistCreateBearerReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistCreateBearerReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistCreateBearerReqs.setDescription("This object represents the total number of Create-Bearer request messages handled on a GTP path.")
_CGtpPathHistModifyBearerReqs_Type = Counter32
_CGtpPathHistModifyBearerReqs_Object = MibTableColumn
cGtpPathHistModifyBearerReqs = _CGtpPathHistModifyBearerReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1, 5),
    _CGtpPathHistModifyBearerReqs_Type()
)
cGtpPathHistModifyBearerReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistModifyBearerReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistModifyBearerReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistModifyBearerReqs.setDescription("This object represents the total number of Modify-Bearer request messages handled on a GTP path.")
_CGtpPathHistUpdateBearerReqs_Type = Counter32
_CGtpPathHistUpdateBearerReqs_Object = MibTableColumn
cGtpPathHistUpdateBearerReqs = _CGtpPathHistUpdateBearerReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1, 6),
    _CGtpPathHistUpdateBearerReqs_Type()
)
cGtpPathHistUpdateBearerReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistUpdateBearerReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistUpdateBearerReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistUpdateBearerReqs.setDescription("This object represents the total number of Update-Bearer request messages handled on a GTP path.")
_CGtpPathHistDeleteBearerReqs_Type = Counter32
_CGtpPathHistDeleteBearerReqs_Object = MibTableColumn
cGtpPathHistDeleteBearerReqs = _CGtpPathHistDeleteBearerReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1, 7),
    _CGtpPathHistDeleteBearerReqs_Type()
)
cGtpPathHistDeleteBearerReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistDeleteBearerReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistDeleteBearerReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistDeleteBearerReqs.setDescription("This object represents the total number of Delete-Bearer request messages handled on a GTP path.")
_CGtpPathHistChangeNotifReqs_Type = Counter32
_CGtpPathHistChangeNotifReqs_Object = MibTableColumn
cGtpPathHistChangeNotifReqs = _CGtpPathHistChangeNotifReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1, 8),
    _CGtpPathHistChangeNotifReqs_Type()
)
cGtpPathHistChangeNotifReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistChangeNotifReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistChangeNotifReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistChangeNotifReqs.setDescription("This object represents the total number of Change-Notification request messages handled on a GTP path.")
_CGtpPathHistModifyBearerCmds_Type = Counter32
_CGtpPathHistModifyBearerCmds_Object = MibTableColumn
cGtpPathHistModifyBearerCmds = _CGtpPathHistModifyBearerCmds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1, 9),
    _CGtpPathHistModifyBearerCmds_Type()
)
cGtpPathHistModifyBearerCmds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistModifyBearerCmds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistModifyBearerCmds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistModifyBearerCmds.setDescription("This object represents the total number of Modify-Bearer command messages handled on a GTP path.")
_CGtpPathHistDeleteBearerCmds_Type = Counter32
_CGtpPathHistDeleteBearerCmds_Object = MibTableColumn
cGtpPathHistDeleteBearerCmds = _CGtpPathHistDeleteBearerCmds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1, 10),
    _CGtpPathHistDeleteBearerCmds_Type()
)
cGtpPathHistDeleteBearerCmds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistDeleteBearerCmds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistDeleteBearerCmds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistDeleteBearerCmds.setDescription("This object represents the total number of Delete-Bearer command messages handled on a GTP path.")
_CGtpPathHistBearerResrcCmds_Type = Counter32
_CGtpPathHistBearerResrcCmds_Object = MibTableColumn
cGtpPathHistBearerResrcCmds = _CGtpPathHistBearerResrcCmds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1, 11),
    _CGtpPathHistBearerResrcCmds_Type()
)
cGtpPathHistBearerResrcCmds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistBearerResrcCmds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistBearerResrcCmds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistBearerResrcCmds.setDescription("This object represents the total number of Bearer-Resource command messages handled on a GTP path.")
_CGtpPathHistDeletePdnConnSetReqs_Type = Counter32
_CGtpPathHistDeletePdnConnSetReqs_Object = MibTableColumn
cGtpPathHistDeletePdnConnSetReqs = _CGtpPathHistDeletePdnConnSetReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1, 12),
    _CGtpPathHistDeletePdnConnSetReqs_Type()
)
cGtpPathHistDeletePdnConnSetReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistDeletePdnConnSetReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistDeletePdnConnSetReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistDeletePdnConnSetReqs.setDescription("This object represents the history of the total number of Delete-PDN-Connection-Set request messages handled on a GTP path.")
_CGtpPathHistRelAccessBearerReqs_Type = Counter32
_CGtpPathHistRelAccessBearerReqs_Object = MibTableColumn
cGtpPathHistRelAccessBearerReqs = _CGtpPathHistRelAccessBearerReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1, 13),
    _CGtpPathHistRelAccessBearerReqs_Type()
)
cGtpPathHistRelAccessBearerReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistRelAccessBearerReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistRelAccessBearerReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistRelAccessBearerReqs.setDescription("This object represents the history of the total number of Release-Access-Bearer request messages handled on a GTP path.")
_CGtpPathHistDownlinkDataNotifs_Type = Counter32
_CGtpPathHistDownlinkDataNotifs_Object = MibTableColumn
cGtpPathHistDownlinkDataNotifs = _CGtpPathHistDownlinkDataNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1, 14),
    _CGtpPathHistDownlinkDataNotifs_Type()
)
cGtpPathHistDownlinkDataNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistDownlinkDataNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistDownlinkDataNotifs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistDownlinkDataNotifs.setDescription("This object represents the history of the total number of Downlink-Data-Notification messages handled on a GTP path.")
_CGtpPathHistSuspendNotifs_Type = Counter32
_CGtpPathHistSuspendNotifs_Object = MibTableColumn
cGtpPathHistSuspendNotifs = _CGtpPathHistSuspendNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1, 15),
    _CGtpPathHistSuspendNotifs_Type()
)
cGtpPathHistSuspendNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistSuspendNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistSuspendNotifs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistSuspendNotifs.setDescription("This object represents the history of the total number of Suspend-Notification messages handled on a GTP path.")
_CGtpPathHistResumeNotifs_Type = Counter32
_CGtpPathHistResumeNotifs_Object = MibTableColumn
cGtpPathHistResumeNotifs = _CGtpPathHistResumeNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1, 16),
    _CGtpPathHistResumeNotifs_Type()
)
cGtpPathHistResumeNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistResumeNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistResumeNotifs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistResumeNotifs.setDescription("This object represents the history of the total number of Resume-Notification messages handled on a GTP path.")
_CGtpPathHistEchoReqs_Type = Counter32
_CGtpPathHistEchoReqs_Object = MibTableColumn
cGtpPathHistEchoReqs = _CGtpPathHistEchoReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1, 17),
    _CGtpPathHistEchoReqs_Type()
)
cGtpPathHistEchoReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistEchoReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistEchoReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistEchoReqs.setDescription("This object represents the history of the total number of echo request messages handled on a GTP path.")
_CGtpPathHistVerNotSupported_Type = Counter32
_CGtpPathHistVerNotSupported_Object = MibTableColumn
cGtpPathHistVerNotSupported = _CGtpPathHistVerNotSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 2, 1, 18),
    _CGtpPathHistVerNotSupported_Type()
)
cGtpPathHistVerNotSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistVerNotSupported.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistVerNotSupported.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistVerNotSupported.setDescription("This object represents the history of the total number of version not supported messages handled on a GTP path.")
_CGtpPathHistGtpv2RspMsgTable_Object = MibTable
cGtpPathHistGtpv2RspMsgTable = _CGtpPathHistGtpv2RspMsgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cGtpPathHistGtpv2RspMsgTable.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistGtpv2RspMsgTable.setDescription("This table provides the statistics for the GTPv2 response message handled on a GTP path that has since been deleted and has an entry in cGtpPathStatisticsHistoryTable. This table has an expansion dependent relationship with cGtpPathStatisticsHistoryTable of CISCO-GTP-MIB. For each row of cGtpPathStatisticsHistoryTable, there exists one or more rows in cGtpPathHistGtpv2RspMsgTable.")
_CGtpPathHistGtpv2RspMsgEntry_Object = MibTableRow
cGtpPathHistGtpv2RspMsgEntry = _CGtpPathHistGtpv2RspMsgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3, 1)
)
cGtpPathHistGtpv2RspMsgEntry.setIndexNames(
    (0, "CISCO-GTP-MIB", "cGtpHistIndex"),
    (0, "CISCO-GTP-MIB", "cGtpHistRemoteAddrType"),
    (0, "CISCO-GTP-MIB", "cGtpHistRemoteAddress"),
    (0, "CISCO-GTP-MIB", "cGtpHistRemotePort"),
    (0, "CISCO-GTPV2-MIB", "cGtpPathHistMsgRspAction"),
)
if mibBuilder.loadTexts:
    cGtpPathHistGtpv2RspMsgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistGtpv2RspMsgEntry.setDescription("Each entry represents a conceptual row in cGtpPathHistGtpv2RspMsgTable and corresponds to the statistics of the GTPv2 response messages handled by the gateway for each historic GTP path.")
_CGtpPathHistMsgRspAction_Type = CGtpv2Action
_CGtpPathHistMsgRspAction_Object = MibTableColumn
cGtpPathHistMsgRspAction = _CGtpPathHistMsgRspAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3, 1, 1),
    _CGtpPathHistMsgRspAction_Type()
)
cGtpPathHistMsgRspAction.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGtpPathHistMsgRspAction.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistMsgRspAction.setDescription("This object represents a particular action taken by the gateway.")
_CGtpPathHistCreateSessRsps_Type = Counter32
_CGtpPathHistCreateSessRsps_Object = MibTableColumn
cGtpPathHistCreateSessRsps = _CGtpPathHistCreateSessRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3, 1, 2),
    _CGtpPathHistCreateSessRsps_Type()
)
cGtpPathHistCreateSessRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistCreateSessRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistCreateSessRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistCreateSessRsps.setDescription("This object represents the total number of Create-Session response messages handled on a GTP path.")
_CGtpPathHistDeleteSessRsps_Type = Counter32
_CGtpPathHistDeleteSessRsps_Object = MibTableColumn
cGtpPathHistDeleteSessRsps = _CGtpPathHistDeleteSessRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3, 1, 3),
    _CGtpPathHistDeleteSessRsps_Type()
)
cGtpPathHistDeleteSessRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistDeleteSessRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistDeleteSessRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistDeleteSessRsps.setDescription("This object represents the total number of Delete-Session response messages handled on a GTP path.")
_CGtpPathHistCreateBearerRsps_Type = Counter32
_CGtpPathHistCreateBearerRsps_Object = MibTableColumn
cGtpPathHistCreateBearerRsps = _CGtpPathHistCreateBearerRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3, 1, 4),
    _CGtpPathHistCreateBearerRsps_Type()
)
cGtpPathHistCreateBearerRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistCreateBearerRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistCreateBearerRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistCreateBearerRsps.setDescription("This object represents the total number of Create-Bearer response messages handled on a GTP path.")
_CGtpPathHistModifyBearerRsps_Type = Counter32
_CGtpPathHistModifyBearerRsps_Object = MibTableColumn
cGtpPathHistModifyBearerRsps = _CGtpPathHistModifyBearerRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3, 1, 5),
    _CGtpPathHistModifyBearerRsps_Type()
)
cGtpPathHistModifyBearerRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistModifyBearerRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistModifyBearerRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistModifyBearerRsps.setDescription("This object represents the total number of Modify-Bearer response messages handled on a GTP path.")
_CGtpPathHistUpdateBearerRsps_Type = Counter32
_CGtpPathHistUpdateBearerRsps_Object = MibTableColumn
cGtpPathHistUpdateBearerRsps = _CGtpPathHistUpdateBearerRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3, 1, 6),
    _CGtpPathHistUpdateBearerRsps_Type()
)
cGtpPathHistUpdateBearerRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistUpdateBearerRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistUpdateBearerRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistUpdateBearerRsps.setDescription("This object represents the total number of Update-Bearer response messages handled on a GTP path.")
_CGtpPathHistDeleteBearerRsps_Type = Counter32
_CGtpPathHistDeleteBearerRsps_Object = MibTableColumn
cGtpPathHistDeleteBearerRsps = _CGtpPathHistDeleteBearerRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3, 1, 7),
    _CGtpPathHistDeleteBearerRsps_Type()
)
cGtpPathHistDeleteBearerRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistDeleteBearerRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistDeleteBearerRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistDeleteBearerRsps.setDescription("This object represents the total number of Delete-Bearer response messages handled on a GTP path.")
_CGtpPathHistModifyBearerFailInds_Type = Counter32
_CGtpPathHistModifyBearerFailInds_Object = MibTableColumn
cGtpPathHistModifyBearerFailInds = _CGtpPathHistModifyBearerFailInds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3, 1, 8),
    _CGtpPathHistModifyBearerFailInds_Type()
)
cGtpPathHistModifyBearerFailInds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistModifyBearerFailInds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistModifyBearerFailInds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistModifyBearerFailInds.setDescription("This object represents the total number of Modify-Bearer failure indication message handled on a GTP path.")
_CGtpPathHistDeleteBearerFailInds_Type = Counter32
_CGtpPathHistDeleteBearerFailInds_Object = MibTableColumn
cGtpPathHistDeleteBearerFailInds = _CGtpPathHistDeleteBearerFailInds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3, 1, 9),
    _CGtpPathHistDeleteBearerFailInds_Type()
)
cGtpPathHistDeleteBearerFailInds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistDeleteBearerFailInds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistDeleteBearerFailInds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistDeleteBearerFailInds.setDescription("This object represents the total number of Delete-Bearer failure indication message handled on a GTP path.")
_CGtpPathHistBearerResrcFailInds_Type = Counter32
_CGtpPathHistBearerResrcFailInds_Object = MibTableColumn
cGtpPathHistBearerResrcFailInds = _CGtpPathHistBearerResrcFailInds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3, 1, 10),
    _CGtpPathHistBearerResrcFailInds_Type()
)
cGtpPathHistBearerResrcFailInds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistBearerResrcFailInds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistBearerResrcFailInds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistBearerResrcFailInds.setDescription("This object represents the total number of Bearer-Resource failure indication message handled on a GTP path.")
_CGtpPathHistDeletePdnConnSetRsps_Type = Counter32
_CGtpPathHistDeletePdnConnSetRsps_Object = MibTableColumn
cGtpPathHistDeletePdnConnSetRsps = _CGtpPathHistDeletePdnConnSetRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3, 1, 11),
    _CGtpPathHistDeletePdnConnSetRsps_Type()
)
cGtpPathHistDeletePdnConnSetRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistDeletePdnConnSetRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistDeletePdnConnSetRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistDeletePdnConnSetRsps.setDescription("This object represents the history of the total number of Delete-PDN-Connection-Set response messages handled on a GTP path.")
_CGtpPathHistRelAccessBearerRsps_Type = Counter32
_CGtpPathHistRelAccessBearerRsps_Object = MibTableColumn
cGtpPathHistRelAccessBearerRsps = _CGtpPathHistRelAccessBearerRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3, 1, 12),
    _CGtpPathHistRelAccessBearerRsps_Type()
)
cGtpPathHistRelAccessBearerRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistRelAccessBearerRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistRelAccessBearerRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistRelAccessBearerRsps.setDescription("This object represents the history of the total number of Release-Access-Bearer response messages handled on a GTP path.")
_CGtpPathHistDownlinkDataNotifAcks_Type = Counter32
_CGtpPathHistDownlinkDataNotifAcks_Object = MibTableColumn
cGtpPathHistDownlinkDataNotifAcks = _CGtpPathHistDownlinkDataNotifAcks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3, 1, 13),
    _CGtpPathHistDownlinkDataNotifAcks_Type()
)
cGtpPathHistDownlinkDataNotifAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistDownlinkDataNotifAcks.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistDownlinkDataNotifAcks.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistDownlinkDataNotifAcks.setDescription("This object represents the history of the total number of Downlink-Data-Notification acknowledgement messages handled on a GTP path.")
_CGtpPathHistDownlinkDataNotifFailInds_Type = Counter32
_CGtpPathHistDownlinkDataNotifFailInds_Object = MibTableColumn
cGtpPathHistDownlinkDataNotifFailInds = _CGtpPathHistDownlinkDataNotifFailInds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3, 1, 14),
    _CGtpPathHistDownlinkDataNotifFailInds_Type()
)
cGtpPathHistDownlinkDataNotifFailInds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistDownlinkDataNotifFailInds.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistDownlinkDataNotifFailInds.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistDownlinkDataNotifFailInds.setDescription("This object represents the history of the total number of Downlink-Data-Notification failed indication messages handled on a GTP path.")
_CGtpPathHistSuspendNotifAcks_Type = Counter32
_CGtpPathHistSuspendNotifAcks_Object = MibTableColumn
cGtpPathHistSuspendNotifAcks = _CGtpPathHistSuspendNotifAcks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3, 1, 15),
    _CGtpPathHistSuspendNotifAcks_Type()
)
cGtpPathHistSuspendNotifAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistSuspendNotifAcks.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistSuspendNotifAcks.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistSuspendNotifAcks.setDescription("This object represents the history of the total number of Suspend-Notification acknowledgment messages handled on a GTP path.")
_CGtpPathHistResumeNotifAcks_Type = Counter32
_CGtpPathHistResumeNotifAcks_Object = MibTableColumn
cGtpPathHistResumeNotifAcks = _CGtpPathHistResumeNotifAcks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3, 1, 16),
    _CGtpPathHistResumeNotifAcks_Type()
)
cGtpPathHistResumeNotifAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistResumeNotifAcks.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistResumeNotifAcks.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistResumeNotifAcks.setDescription("This object represents the history of the total number of Resume-Notification acknowledgment messages handled on a GTP path.")
_CGtpPathHistEchoRsps_Type = Counter32
_CGtpPathHistEchoRsps_Object = MibTableColumn
cGtpPathHistEchoRsps = _CGtpPathHistEchoRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 1, 1, 3, 3, 1, 17),
    _CGtpPathHistEchoRsps_Type()
)
cGtpPathHistEchoRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGtpPathHistEchoRsps.setStatus("current")
if mibBuilder.loadTexts:
    cGtpPathHistEchoRsps.setUnits("messages")
if mibBuilder.loadTexts:
    cGtpPathHistEchoRsps.setDescription("This object represents the history of the total number of echo response messages handled on a GTP path.")
_CGtpv2MIBConformances_ObjectIdentity = ObjectIdentity
cGtpv2MIBConformances = _CGtpv2MIBConformances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 2)
)
_CGtpv2MIBCompliances_ObjectIdentity = ObjectIdentity
cGtpv2MIBCompliances = _CGtpv2MIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 2, 1)
)
_CGtpv2MIBGroups_ObjectIdentity = ObjectIdentity
cGtpv2MIBGroups = _CGtpv2MIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 2, 2)
)
cGtpPathStatisticsEntry.registerAugmentions(
    ("CISCO-GTPV2-MIB",
     "cGtpPathGtpv2StatisticsEntry")
)
cGtpPathGtpv2StatisticsEntry.setIndexNames(*cGtpPathStatisticsEntry.getIndexNames())
cGtpPathStatisticsHistEntry.registerAugmentions(
    ("CISCO-GTPV2-MIB",
     "cGtpPathHistGtpv2StatisticsEntry")
)
cGtpPathHistGtpv2StatisticsEntry.setIndexNames(*cGtpPathStatisticsHistEntry.getIndexNames())

# Managed Objects groups

cGtpv2MIBSystemStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 2, 2, 1)
)
cGtpv2MIBSystemStatisticsGroup.setObjects(
      *(("CISCO-GTPV2-MIB", "cGtpv2DroppedSigMsgs"),
        ("CISCO-GTPV2-MIB", "cGtpv2ReservedValueIeMsgs"),
        ("CISCO-GTPV2-MIB", "cGtpv2CreateSessReqs"),
        ("CISCO-GTPV2-MIB", "cGtpv2DeleteSessReqs"),
        ("CISCO-GTPV2-MIB", "cGtpv2CreateBearerReqs"),
        ("CISCO-GTPV2-MIB", "cGtpv2ModifyBearerReqs"),
        ("CISCO-GTPV2-MIB", "cGtpv2UpdateBearerReqs"),
        ("CISCO-GTPV2-MIB", "cGtpv2DeleteBearerReqs"),
        ("CISCO-GTPV2-MIB", "cGtpv2ChangeNotifReqs"),
        ("CISCO-GTPV2-MIB", "cGtpv2ModifyBearerCmds"),
        ("CISCO-GTPV2-MIB", "cGtpv2DeleteBearerCmds"),
        ("CISCO-GTPV2-MIB", "cGtpv2BearerResrcCmds"),
        ("CISCO-GTPV2-MIB", "cGtpv2CreateSessRsps"),
        ("CISCO-GTPV2-MIB", "cGtpv2DeleteSessRsps"),
        ("CISCO-GTPV2-MIB", "cGtpv2CreateBearerRsps"),
        ("CISCO-GTPV2-MIB", "cGtpv2ModifyBearerRsps"),
        ("CISCO-GTPV2-MIB", "cGtpv2UpdateBearerRsps"),
        ("CISCO-GTPV2-MIB", "cGtpv2DeleteBearerRsps"),
        ("CISCO-GTPV2-MIB", "cGtpv2ModifyBearerFailInds"),
        ("CISCO-GTPV2-MIB", "cGtpv2DeleteBearerFailInds"),
        ("CISCO-GTPV2-MIB", "cGtpv2BearerResrcFailInds"))
)
if mibBuilder.loadTexts:
    cGtpv2MIBSystemStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2MIBSystemStatisticsGroup.setDescription("This group provides the statistics related to the GTPv2 messages handled by the gateway.")

cGtpv2MIBGtpPathStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 2, 2, 2)
)
cGtpv2MIBGtpPathStatisticsGroup.setObjects(
      *(("CISCO-GTPV2-MIB", "cGtpPathDroppedSigMsgs"),
        ("CISCO-GTPV2-MIB", "cGtpPathCreateSessReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathDeleteSessReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathCreateBearerReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathModifyBearerReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathUpdateBearerReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathDeleteBearerReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathCreateSessRsps"),
        ("CISCO-GTPV2-MIB", "cGtpPathDeleteSessRsps"),
        ("CISCO-GTPV2-MIB", "cGtpPathCreateBearerRsps"),
        ("CISCO-GTPV2-MIB", "cGtpPathModifyBearerRsps"),
        ("CISCO-GTPV2-MIB", "cGtpPathUpdateBearerRsps"),
        ("CISCO-GTPV2-MIB", "cGtpPathDeleteBearerRsps"),
        ("CISCO-GTPV2-MIB", "cGtpPathChangeNotifReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathModifyBearerCmds"),
        ("CISCO-GTPV2-MIB", "cGtpPathModifyBearerFailInds"),
        ("CISCO-GTPV2-MIB", "cGtpPathDeleteBearerCmds"),
        ("CISCO-GTPV2-MIB", "cGtpPathDeleteBearerFailInds"),
        ("CISCO-GTPV2-MIB", "cGtpPathBearerResrcCmds"),
        ("CISCO-GTPV2-MIB", "cGtpPathBearerResrcFailInds"))
)
if mibBuilder.loadTexts:
    cGtpv2MIBGtpPathStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2MIBGtpPathStatisticsGroup.setDescription("This group provides the statistics related to the GTPv2 messages handled on a GTP path in the gateway.")

cGtpv2MIBGtpPathHistStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 2, 2, 3)
)
cGtpv2MIBGtpPathHistStatsGroup.setObjects(
      *(("CISCO-GTPV2-MIB", "cGtpPathHistDroppedSigMsgs"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistCreateSessReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistDeleteSessReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistCreateBearerReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistModifyBearerReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistUpdateBearerReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistDeleteBearerReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistCreateSessRsps"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistDeleteSessRsps"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistCreateBearerRsps"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistModifyBearerRsps"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistUpdateBearerRsps"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistDeleteBearerRsps"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistChangeNotifReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistModifyBearerCmds"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistModifyBearerFailInds"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistDeleteBearerCmds"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistDeleteBearerFailInds"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistBearerResrcCmds"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistBearerResrcFailInds"))
)
if mibBuilder.loadTexts:
    cGtpv2MIBGtpPathHistStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2MIBGtpPathHistStatsGroup.setDescription("This group provides the history statistics related to the GTPv2 messages handled on an already-deleted GTP path in the gateway.")

cGtpv2MIBSystemStatisticsGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 2, 2, 4)
)
cGtpv2MIBSystemStatisticsGroupSup1.setObjects(
      *(("CISCO-GTPV2-MIB", "cGtpv2SentStopPageInds"),
        ("CISCO-GTPV2-MIB", "cGtpv2Initv2tov1Handoffs"),
        ("CISCO-GTPV2-MIB", "cGtpv2Succv2tov1Handoffs"),
        ("CISCO-GTPV2-MIB", "cGtpv2Initv1tov2Handoffs"),
        ("CISCO-GTPV2-MIB", "cGtpv2Succv1tov2Handoffs"),
        ("CISCO-GTPV2-MIB", "cGtpv2TotalN3Retransmits"),
        ("CISCO-GTPV2-MIB", "cGtpv2DeletePdnConnSetReqs"),
        ("CISCO-GTPV2-MIB", "cGtpv2RelAccessBearerReqs"),
        ("CISCO-GTPV2-MIB", "cGtpv2DownlinkDataNotifs"),
        ("CISCO-GTPV2-MIB", "cGtpv2CreateIndirectTunnelReqs"),
        ("CISCO-GTPV2-MIB", "cGtpv2DeleteIndirectTunnelReqs"),
        ("CISCO-GTPV2-MIB", "cGtpv2SuspendNotifs"),
        ("CISCO-GTPV2-MIB", "cGtpv2ResumeNotifs"),
        ("CISCO-GTPV2-MIB", "cGtpv2EchoReqs"),
        ("CISCO-GTPV2-MIB", "cGtpv2DeletePdnConnSetRsps"),
        ("CISCO-GTPV2-MIB", "cGtpv2RelAccessBearerRsps"),
        ("CISCO-GTPV2-MIB", "cGtpv2DownlinkDataNotifAcks"),
        ("CISCO-GTPV2-MIB", "cGtpv2DownlinkDataNotifFailInds"),
        ("CISCO-GTPV2-MIB", "cGtpv2CreateIndirectTunnelRsps"),
        ("CISCO-GTPV2-MIB", "cGtpv2DeleteIndirectTunnelRsps"),
        ("CISCO-GTPV2-MIB", "cGtpv2SuspendNotifAcks"),
        ("CISCO-GTPV2-MIB", "cGtpv2ResumeNotifAck"),
        ("CISCO-GTPV2-MIB", "cGtpv2EchoRsps"))
)
if mibBuilder.loadTexts:
    cGtpv2MIBSystemStatisticsGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2MIBSystemStatisticsGroupSup1.setDescription("This supplements cGtpv2MIBSystemStatisticsGroup to provides the statistics related to the GTPv2 messages handled by the gateway.")

cGtpv2MIBGtpPathStatisticsGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 2, 2, 5)
)
cGtpv2MIBGtpPathStatisticsGroupSup1.setObjects(
      *(("CISCO-GTPV2-MIB", "cGtpPathSentStopPageInds"),
        ("CISCO-GTPV2-MIB", "cGtpPathDeletePdnConnSetReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathRelAccessBearerReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathDownlinkDataNotifs"),
        ("CISCO-GTPV2-MIB", "cGtpPathSuspendNotifs"),
        ("CISCO-GTPV2-MIB", "cGtpPathResumeNotifs"),
        ("CISCO-GTPV2-MIB", "cGtpPathEchoReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathVerNotSupported"),
        ("CISCO-GTPV2-MIB", "cGtpPathDeletePdnConnSetRsps"),
        ("CISCO-GTPV2-MIB", "cGtpPathRelAccessBearerRsps"),
        ("CISCO-GTPV2-MIB", "cGtpPathDownlinkDataNotifAcks"),
        ("CISCO-GTPV2-MIB", "cGtpPathDownlinkDataNotifFailInds"),
        ("CISCO-GTPV2-MIB", "cGtpPathSuspendNotifAcks"),
        ("CISCO-GTPV2-MIB", "cGtpPathResumeNotifAcks"),
        ("CISCO-GTPV2-MIB", "cGtpPathEchoRsps"))
)
if mibBuilder.loadTexts:
    cGtpv2MIBGtpPathStatisticsGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2MIBGtpPathStatisticsGroupSup1.setDescription("This supplements cGtpv2MIBGtpPathStatisticsGroup to provides the statistics related to the GTPv2 messages handled on a GTP path in the gateway.")

cGtpv2MIBGtpPathHistStatsGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 2, 2, 6)
)
cGtpv2MIBGtpPathHistStatsGroupSup1.setObjects(
      *(("CISCO-GTPV2-MIB", "cGtpPathHistSentStopPageInds"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistDeletePdnConnSetReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistRelAccessBearerReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistDownlinkDataNotifs"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistSuspendNotifs"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistResumeNotifs"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistEchoReqs"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistVerNotSupported"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistDeletePdnConnSetRsps"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistRelAccessBearerRsps"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistDownlinkDataNotifAcks"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistDownlinkDataNotifFailInds"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistSuspendNotifAcks"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistResumeNotifAcks"),
        ("CISCO-GTPV2-MIB", "cGtpPathHistEchoRsps"))
)
if mibBuilder.loadTexts:
    cGtpv2MIBGtpPathHistStatsGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cGtpv2MIBGtpPathHistStatsGroupSup1.setDescription("This supplements cGtpv2MIBGtpPathHistStatsGroup to provides the history statistics related to the GTPv2 messages handled on an already-deleted GTP path in the gateway.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cGtpv2MIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 2, 1, 1)
)
cGtpv2MIBCompliance.setObjects(
      *(("CISCO-GTPV2-MIB", "cGtpv2MIBSystemStatisticsGroup"),
        ("CISCO-GTPV2-MIB", "cGtpv2MIBGtpPathStatisticsGroup"),
        ("CISCO-GTPV2-MIB", "cGtpv2MIBGtpPathHistStatsGroup"))
)
if mibBuilder.loadTexts:
    cGtpv2MIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGtpv2MIBCompliance.setDescription("The compliance statements for the entities that implement the ciscoGtpv2MIB module.This is deprecated by cGtpv2MIBComplianceRev1.")

cGtpv2MIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 734, 2, 1, 2)
)
cGtpv2MIBComplianceRev1.setObjects(
      *(("CISCO-GTPV2-MIB", "cGtpv2MIBSystemStatisticsGroup"),
        ("CISCO-GTPV2-MIB", "cGtpv2MIBGtpPathStatisticsGroup"),
        ("CISCO-GTPV2-MIB", "cGtpv2MIBGtpPathHistStatsGroup"),
        ("CISCO-GTPV2-MIB", "cGtpv2MIBSystemStatisticsGroupSup1"),
        ("CISCO-GTPV2-MIB", "cGtpv2MIBGtpPathStatisticsGroupSup1"),
        ("CISCO-GTPV2-MIB", "cGtpv2MIBGtpPathHistStatsGroupSup1"))
)
if mibBuilder.loadTexts:
    cGtpv2MIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGtpv2MIBComplianceRev1.setDescription("The compliance statements for the entities that implement the ciscoGtpv2MIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GTPV2-MIB",
    **{"CGtpv2Action": CGtpv2Action,
       "ciscoGtpv2MIB": ciscoGtpv2MIB,
       "cGtpv2MIBObjects": cGtpv2MIBObjects,
       "cGtpv2Statistics": cGtpv2Statistics,
       "cGtpv2SystemStatistics": cGtpv2SystemStatistics,
       "cGtpv2DroppedSigMsgs": cGtpv2DroppedSigMsgs,
       "cGtpv2ReservedValueIeMsgs": cGtpv2ReservedValueIeMsgs,
       "cGtpv2ReqMsgStatsTable": cGtpv2ReqMsgStatsTable,
       "cGtpv2ReqMsgStatsEntry": cGtpv2ReqMsgStatsEntry,
       "cGtpv2MsgReqAction": cGtpv2MsgReqAction,
       "cGtpv2CreateSessReqs": cGtpv2CreateSessReqs,
       "cGtpv2DeleteSessReqs": cGtpv2DeleteSessReqs,
       "cGtpv2CreateBearerReqs": cGtpv2CreateBearerReqs,
       "cGtpv2ModifyBearerReqs": cGtpv2ModifyBearerReqs,
       "cGtpv2UpdateBearerReqs": cGtpv2UpdateBearerReqs,
       "cGtpv2DeleteBearerReqs": cGtpv2DeleteBearerReqs,
       "cGtpv2ChangeNotifReqs": cGtpv2ChangeNotifReqs,
       "cGtpv2ModifyBearerCmds": cGtpv2ModifyBearerCmds,
       "cGtpv2DeleteBearerCmds": cGtpv2DeleteBearerCmds,
       "cGtpv2BearerResrcCmds": cGtpv2BearerResrcCmds,
       "cGtpv2DeletePdnConnSetReqs": cGtpv2DeletePdnConnSetReqs,
       "cGtpv2RelAccessBearerReqs": cGtpv2RelAccessBearerReqs,
       "cGtpv2DownlinkDataNotifs": cGtpv2DownlinkDataNotifs,
       "cGtpv2CreateIndirectTunnelReqs": cGtpv2CreateIndirectTunnelReqs,
       "cGtpv2DeleteIndirectTunnelReqs": cGtpv2DeleteIndirectTunnelReqs,
       "cGtpv2SuspendNotifs": cGtpv2SuspendNotifs,
       "cGtpv2ResumeNotifs": cGtpv2ResumeNotifs,
       "cGtpv2EchoReqs": cGtpv2EchoReqs,
       "cGtpv2RspMsgStatsTable": cGtpv2RspMsgStatsTable,
       "cGtpv2RspMsgStatsEntry": cGtpv2RspMsgStatsEntry,
       "cGtpv2MsgRspAction": cGtpv2MsgRspAction,
       "cGtpv2CreateSessRsps": cGtpv2CreateSessRsps,
       "cGtpv2DeleteSessRsps": cGtpv2DeleteSessRsps,
       "cGtpv2CreateBearerRsps": cGtpv2CreateBearerRsps,
       "cGtpv2ModifyBearerRsps": cGtpv2ModifyBearerRsps,
       "cGtpv2UpdateBearerRsps": cGtpv2UpdateBearerRsps,
       "cGtpv2DeleteBearerRsps": cGtpv2DeleteBearerRsps,
       "cGtpv2ModifyBearerFailInds": cGtpv2ModifyBearerFailInds,
       "cGtpv2DeleteBearerFailInds": cGtpv2DeleteBearerFailInds,
       "cGtpv2BearerResrcFailInds": cGtpv2BearerResrcFailInds,
       "cGtpv2DeletePdnConnSetRsps": cGtpv2DeletePdnConnSetRsps,
       "cGtpv2RelAccessBearerRsps": cGtpv2RelAccessBearerRsps,
       "cGtpv2DownlinkDataNotifAcks": cGtpv2DownlinkDataNotifAcks,
       "cGtpv2DownlinkDataNotifFailInds": cGtpv2DownlinkDataNotifFailInds,
       "cGtpv2CreateIndirectTunnelRsps": cGtpv2CreateIndirectTunnelRsps,
       "cGtpv2DeleteIndirectTunnelRsps": cGtpv2DeleteIndirectTunnelRsps,
       "cGtpv2SuspendNotifAcks": cGtpv2SuspendNotifAcks,
       "cGtpv2ResumeNotifAck": cGtpv2ResumeNotifAck,
       "cGtpv2EchoRsps": cGtpv2EchoRsps,
       "cGtpv2SentStopPageInds": cGtpv2SentStopPageInds,
       "cGtpv2Initv2tov1Handoffs": cGtpv2Initv2tov1Handoffs,
       "cGtpv2Succv2tov1Handoffs": cGtpv2Succv2tov1Handoffs,
       "cGtpv2Initv1tov2Handoffs": cGtpv2Initv1tov2Handoffs,
       "cGtpv2Succv1tov2Handoffs": cGtpv2Succv1tov2Handoffs,
       "cGtpv2TotalN3Retransmits": cGtpv2TotalN3Retransmits,
       "cGtpPathGtpv2Statistics": cGtpPathGtpv2Statistics,
       "cGtpPathGtpv2StatisticsTable": cGtpPathGtpv2StatisticsTable,
       "cGtpPathGtpv2StatisticsEntry": cGtpPathGtpv2StatisticsEntry,
       "cGtpPathDroppedSigMsgs": cGtpPathDroppedSigMsgs,
       "cGtpPathSentStopPageInds": cGtpPathSentStopPageInds,
       "cGtpPathGtpv2ReqMsgTable": cGtpPathGtpv2ReqMsgTable,
       "cGtpPathGtpv2ReqMsgEntry": cGtpPathGtpv2ReqMsgEntry,
       "cGtpPathMsgReqAction": cGtpPathMsgReqAction,
       "cGtpPathCreateSessReqs": cGtpPathCreateSessReqs,
       "cGtpPathDeleteSessReqs": cGtpPathDeleteSessReqs,
       "cGtpPathCreateBearerReqs": cGtpPathCreateBearerReqs,
       "cGtpPathModifyBearerReqs": cGtpPathModifyBearerReqs,
       "cGtpPathUpdateBearerReqs": cGtpPathUpdateBearerReqs,
       "cGtpPathDeleteBearerReqs": cGtpPathDeleteBearerReqs,
       "cGtpPathChangeNotifReqs": cGtpPathChangeNotifReqs,
       "cGtpPathModifyBearerCmds": cGtpPathModifyBearerCmds,
       "cGtpPathDeleteBearerCmds": cGtpPathDeleteBearerCmds,
       "cGtpPathBearerResrcCmds": cGtpPathBearerResrcCmds,
       "cGtpPathDeletePdnConnSetReqs": cGtpPathDeletePdnConnSetReqs,
       "cGtpPathRelAccessBearerReqs": cGtpPathRelAccessBearerReqs,
       "cGtpPathDownlinkDataNotifs": cGtpPathDownlinkDataNotifs,
       "cGtpPathSuspendNotifs": cGtpPathSuspendNotifs,
       "cGtpPathResumeNotifs": cGtpPathResumeNotifs,
       "cGtpPathEchoReqs": cGtpPathEchoReqs,
       "cGtpPathVerNotSupported": cGtpPathVerNotSupported,
       "cGtpPathGtpv2RspMsgTable": cGtpPathGtpv2RspMsgTable,
       "cGtpPathGtpv2RspMsgEntry": cGtpPathGtpv2RspMsgEntry,
       "cGtpPathMsgRspAction": cGtpPathMsgRspAction,
       "cGtpPathCreateSessRsps": cGtpPathCreateSessRsps,
       "cGtpPathDeleteSessRsps": cGtpPathDeleteSessRsps,
       "cGtpPathCreateBearerRsps": cGtpPathCreateBearerRsps,
       "cGtpPathModifyBearerRsps": cGtpPathModifyBearerRsps,
       "cGtpPathUpdateBearerRsps": cGtpPathUpdateBearerRsps,
       "cGtpPathDeleteBearerRsps": cGtpPathDeleteBearerRsps,
       "cGtpPathModifyBearerFailInds": cGtpPathModifyBearerFailInds,
       "cGtpPathDeleteBearerFailInds": cGtpPathDeleteBearerFailInds,
       "cGtpPathBearerResrcFailInds": cGtpPathBearerResrcFailInds,
       "cGtpPathDeletePdnConnSetRsps": cGtpPathDeletePdnConnSetRsps,
       "cGtpPathRelAccessBearerRsps": cGtpPathRelAccessBearerRsps,
       "cGtpPathDownlinkDataNotifAcks": cGtpPathDownlinkDataNotifAcks,
       "cGtpPathDownlinkDataNotifFailInds": cGtpPathDownlinkDataNotifFailInds,
       "cGtpPathSuspendNotifAcks": cGtpPathSuspendNotifAcks,
       "cGtpPathResumeNotifAcks": cGtpPathResumeNotifAcks,
       "cGtpPathEchoRsps": cGtpPathEchoRsps,
       "cGtpPathHistGtpv2Statistics": cGtpPathHistGtpv2Statistics,
       "cGtpPathHistGtpv2StatisticsTable": cGtpPathHistGtpv2StatisticsTable,
       "cGtpPathHistGtpv2StatisticsEntry": cGtpPathHistGtpv2StatisticsEntry,
       "cGtpPathHistDroppedSigMsgs": cGtpPathHistDroppedSigMsgs,
       "cGtpPathHistSentStopPageInds": cGtpPathHistSentStopPageInds,
       "cGtpPathHistGtpv2ReqMsgTable": cGtpPathHistGtpv2ReqMsgTable,
       "cGtpPathHistGtpv2ReqMsgEntry": cGtpPathHistGtpv2ReqMsgEntry,
       "cGtpPathHistMsgReqAction": cGtpPathHistMsgReqAction,
       "cGtpPathHistCreateSessReqs": cGtpPathHistCreateSessReqs,
       "cGtpPathHistDeleteSessReqs": cGtpPathHistDeleteSessReqs,
       "cGtpPathHistCreateBearerReqs": cGtpPathHistCreateBearerReqs,
       "cGtpPathHistModifyBearerReqs": cGtpPathHistModifyBearerReqs,
       "cGtpPathHistUpdateBearerReqs": cGtpPathHistUpdateBearerReqs,
       "cGtpPathHistDeleteBearerReqs": cGtpPathHistDeleteBearerReqs,
       "cGtpPathHistChangeNotifReqs": cGtpPathHistChangeNotifReqs,
       "cGtpPathHistModifyBearerCmds": cGtpPathHistModifyBearerCmds,
       "cGtpPathHistDeleteBearerCmds": cGtpPathHistDeleteBearerCmds,
       "cGtpPathHistBearerResrcCmds": cGtpPathHistBearerResrcCmds,
       "cGtpPathHistDeletePdnConnSetReqs": cGtpPathHistDeletePdnConnSetReqs,
       "cGtpPathHistRelAccessBearerReqs": cGtpPathHistRelAccessBearerReqs,
       "cGtpPathHistDownlinkDataNotifs": cGtpPathHistDownlinkDataNotifs,
       "cGtpPathHistSuspendNotifs": cGtpPathHistSuspendNotifs,
       "cGtpPathHistResumeNotifs": cGtpPathHistResumeNotifs,
       "cGtpPathHistEchoReqs": cGtpPathHistEchoReqs,
       "cGtpPathHistVerNotSupported": cGtpPathHistVerNotSupported,
       "cGtpPathHistGtpv2RspMsgTable": cGtpPathHistGtpv2RspMsgTable,
       "cGtpPathHistGtpv2RspMsgEntry": cGtpPathHistGtpv2RspMsgEntry,
       "cGtpPathHistMsgRspAction": cGtpPathHistMsgRspAction,
       "cGtpPathHistCreateSessRsps": cGtpPathHistCreateSessRsps,
       "cGtpPathHistDeleteSessRsps": cGtpPathHistDeleteSessRsps,
       "cGtpPathHistCreateBearerRsps": cGtpPathHistCreateBearerRsps,
       "cGtpPathHistModifyBearerRsps": cGtpPathHistModifyBearerRsps,
       "cGtpPathHistUpdateBearerRsps": cGtpPathHistUpdateBearerRsps,
       "cGtpPathHistDeleteBearerRsps": cGtpPathHistDeleteBearerRsps,
       "cGtpPathHistModifyBearerFailInds": cGtpPathHistModifyBearerFailInds,
       "cGtpPathHistDeleteBearerFailInds": cGtpPathHistDeleteBearerFailInds,
       "cGtpPathHistBearerResrcFailInds": cGtpPathHistBearerResrcFailInds,
       "cGtpPathHistDeletePdnConnSetRsps": cGtpPathHistDeletePdnConnSetRsps,
       "cGtpPathHistRelAccessBearerRsps": cGtpPathHistRelAccessBearerRsps,
       "cGtpPathHistDownlinkDataNotifAcks": cGtpPathHistDownlinkDataNotifAcks,
       "cGtpPathHistDownlinkDataNotifFailInds": cGtpPathHistDownlinkDataNotifFailInds,
       "cGtpPathHistSuspendNotifAcks": cGtpPathHistSuspendNotifAcks,
       "cGtpPathHistResumeNotifAcks": cGtpPathHistResumeNotifAcks,
       "cGtpPathHistEchoRsps": cGtpPathHistEchoRsps,
       "cGtpv2MIBConformances": cGtpv2MIBConformances,
       "cGtpv2MIBCompliances": cGtpv2MIBCompliances,
       "cGtpv2MIBCompliance": cGtpv2MIBCompliance,
       "cGtpv2MIBComplianceRev1": cGtpv2MIBComplianceRev1,
       "cGtpv2MIBGroups": cGtpv2MIBGroups,
       "cGtpv2MIBSystemStatisticsGroup": cGtpv2MIBSystemStatisticsGroup,
       "cGtpv2MIBGtpPathStatisticsGroup": cGtpv2MIBGtpPathStatisticsGroup,
       "cGtpv2MIBGtpPathHistStatsGroup": cGtpv2MIBGtpPathHistStatsGroup,
       "cGtpv2MIBSystemStatisticsGroupSup1": cGtpv2MIBSystemStatisticsGroupSup1,
       "cGtpv2MIBGtpPathStatisticsGroupSup1": cGtpv2MIBGtpPathStatisticsGroupSup1,
       "cGtpv2MIBGtpPathHistStatsGroupSup1": cGtpv2MIBGtpPathHistStatsGroupSup1}
)
