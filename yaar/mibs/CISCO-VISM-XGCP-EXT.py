# SNMP MIB module (CISCO-VISM-XGCP-EXT) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VISM-XGCP-EXT.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:13:42 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoVismXgcpExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 94)
)
if mibBuilder.loadTexts:
    ciscoVismXgcpExtMIB.setRevisions(
        ("2003-07-11 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoVismXgcpExtMIB.setLastUpdated("200307110000Z")
if mibBuilder.loadTexts:
    ciscoVismXgcpExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVismXgcpExtMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoVismXgcpExtMIB.setDescription("The MIB module contain the XGCP MIB feature in VISM")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_VismXgcpExtensionGrp_ObjectIdentity = ObjectIdentity
vismXgcpExtensionGrp = _VismXgcpExtensionGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5)
)
_VismXgcpCoreObjects_ObjectIdentity = ObjectIdentity
vismXgcpCoreObjects = _VismXgcpCoreObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1)
)


class _VismXgcpRequestMaxTimeout_Type(Integer32):
    """Custom type vismXgcpRequestMaxTimeout based on Integer32"""
    defaultValue = 500

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100000),
    )


_VismXgcpRequestMaxTimeout_Type.__name__ = "Integer32"
_VismXgcpRequestMaxTimeout_Object = MibScalar
vismXgcpRequestMaxTimeout = _VismXgcpRequestMaxTimeout_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 1),
    _VismXgcpRequestMaxTimeout_Type()
)
vismXgcpRequestMaxTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismXgcpRequestMaxTimeout.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpRequestMaxTimeout.setDescription(" This object specifies the maximum timeout value. This timer value is used along with xgcpRequestTimeout and xgcpRequestRetries (in xgcpGrp.my) to determine the exponential retry interval for retransmitting unacknowledged xgcp messages. The value of this timer has to be greater than or equal to xgcpRequestTimeout. The default value of this object is 500 milliseconds. When the value of this object changes vismXgcpCoreObjects changed trap will be sent. ")


class _VismXgcpPort_Type(Integer32):
    """Custom type vismXgcpPort based on Integer32"""
    defaultValue = 2427

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1025, 65535),
    )


_VismXgcpPort_Type.__name__ = "Integer32"
_VismXgcpPort_Object = MibScalar
vismXgcpPort = _VismXgcpPort_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 2),
    _VismXgcpPort_Type()
)
vismXgcpPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismXgcpPort.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpPort.setDescription("This object is used to configure the local UDP port on VISM used by the SGCP and MGCP protocols to communicate with the call agent. The UDP port is used together with vismIpAddress to identify the local end of a SGCP/MGCP connection. The default value of this object is 2427. In VISM 1.5 this object always defaults to 2427 and is read-only. ")
_VismXgcpPeerTable_Object = MibTable
vismXgcpPeerTable = _VismXgcpPeerTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 3)
)
if mibBuilder.loadTexts:
    vismXgcpPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpPeerTable.setDescription("This table is used to provision peer-specific XGCP configuration information. Each table entry corresponds to an XGCP peer name / peer XGCP variant combination. ")
_VismXgcpPeerEntry_Object = MibTableRow
vismXgcpPeerEntry = _VismXgcpPeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 3, 1)
)
vismXgcpPeerEntry.setIndexNames(
    (0, "CISCO-VISM-XGCP-EXT", "vismXgcpPeerNumber"),
    (0, "CISCO-VISM-XGCP-EXT", "vismXgcpPeerProtocolNumber"),
)
if mibBuilder.loadTexts:
    vismXgcpPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpPeerEntry.setDescription("Each row is identified by XGCP peer name and peer XGCP protocol number combination. This means, if an MGC uses more than one variant of XGCP (i.e MGCP, SGCP 1.0, SGCP 1.1 etc), an entry will be maintained for each of the protocols. mgcNumber and mgcProtocolNumber from MGMIB are used as foreign index to this table. Entries in this table are implicitly created by the agent. An entry shall be created when an entry is created in the mgcProtocolTable and when mgcProtocolNumber refers to an XGCP variant (i.e MGCP, SGCP 1.0, SGCP 1.1 etc) as supported protocol. An entry shall be deleted if the corresponding entry in the mgcProtocolTable is deleted. As both mgcProtocolTable and vismXgcpPeerTable have mgcNumber and mgcProtocolNumber as index, referential integrity between the two tables is automatically ensured. ")


class _VismXgcpPeerNumber_Type(Integer32):
    """Custom type vismXgcpPeerNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_VismXgcpPeerNumber_Type.__name__ = "Integer32"
_VismXgcpPeerNumber_Object = MibTableColumn
vismXgcpPeerNumber = _VismXgcpPeerNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 3, 1, 1),
    _VismXgcpPeerNumber_Type()
)
vismXgcpPeerNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpPeerNumber.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpPeerNumber.setDescription("The value of this object is the same as mgcNumber from MGMIB. ")


class _VismXgcpPeerProtocolNumber_Type(Integer32):
    """Custom type vismXgcpPeerProtocolNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_VismXgcpPeerProtocolNumber_Type.__name__ = "Integer32"
_VismXgcpPeerProtocolNumber_Object = MibTableColumn
vismXgcpPeerProtocolNumber = _VismXgcpPeerProtocolNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 3, 1, 2),
    _VismXgcpPeerProtocolNumber_Type()
)
vismXgcpPeerProtocolNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpPeerProtocolNumber.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpPeerProtocolNumber.setDescription("The value of this object is the same as mgcProtocolNumber from MGMIB. ")


class _VismXgcpPeerPort_Type(Integer32):
    """Custom type vismXgcpPeerPort based on Integer32"""
    defaultValue = 2427

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1025, 65535),
    )


_VismXgcpPeerPort_Type.__name__ = "Integer32"
_VismXgcpPeerPort_Object = MibTableColumn
vismXgcpPeerPort = _VismXgcpPeerPort_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 3, 1, 3),
    _VismXgcpPeerPort_Type()
)
vismXgcpPeerPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismXgcpPeerPort.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpPeerPort.setDescription("This object is used to configure the local UDP port on VISM used by the SGCP and MGCP protocols to communicate with the call agent. The UDP port is used together with vismIpAddress to identify the local end of a SGCP/MGCP connection. If the protocol configured for the call agent is MGCP 1.0, the default port is 2727. In all other cases, the default value of this object is 2427. In VISM 1.5 this object always defaults to 2427 and is read-only. ")
_VismXgcpMsgStatTable_Object = MibTable
vismXgcpMsgStatTable = _VismXgcpMsgStatTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4)
)
if mibBuilder.loadTexts:
    vismXgcpMsgStatTable.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpMsgStatTable.setDescription("This table is an extension to the xgcpMsgStatTable contained in the XGCP MIB. This table provides per-message type based detailed statistics information. ")
_VismXgcpMsgStatEntry_Object = MibTableRow
vismXgcpMsgStatEntry = _VismXgcpMsgStatEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1)
)
vismXgcpMsgStatEntry.setIndexNames(
    (0, "CISCO-VISM-XGCP-EXT", "vismXgcpIpAddress"),
)
if mibBuilder.loadTexts:
    vismXgcpMsgStatEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpMsgStatEntry.setDescription("The row of the vismXgcpMsgStatTable contains additional information about XGCP message statistics beyond that provided by the XGCP MIB. ")
_VismXgcpIpAddress_Type = IpAddress
_VismXgcpIpAddress_Object = MibTableColumn
vismXgcpIpAddress = _VismXgcpIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 1),
    _VismXgcpIpAddress_Type()
)
vismXgcpIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpIpAddress.setDescription(" This object specifies the IP address of the Media Gateway Controller. The value of this object is the same as xgcpIpAddress of XGCP-MIB. ")
_VismXgcpCrcxCnts_Type = Counter32
_VismXgcpCrcxCnts_Object = MibTableColumn
vismXgcpCrcxCnts = _VismXgcpCrcxCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 2),
    _VismXgcpCrcxCnts_Type()
)
vismXgcpCrcxCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpCrcxCnts.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpCrcxCnts.setDescription(" This refers to the count of CRCX (Create Connection) messages received from the call agent since reset. ")
_VismXgcpCrcxFailCnts_Type = Counter32
_VismXgcpCrcxFailCnts_Object = MibTableColumn
vismXgcpCrcxFailCnts = _VismXgcpCrcxFailCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 3),
    _VismXgcpCrcxFailCnts_Type()
)
vismXgcpCrcxFailCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpCrcxFailCnts.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpCrcxFailCnts.setDescription(" This refers to the count of CRCX (Create Connection) messages received from the call agent that were responded to with a failure return code. ")
_VismXgcpMdcxCnts_Type = Counter32
_VismXgcpMdcxCnts_Object = MibTableColumn
vismXgcpMdcxCnts = _VismXgcpMdcxCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 4),
    _VismXgcpMdcxCnts_Type()
)
vismXgcpMdcxCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpMdcxCnts.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpMdcxCnts.setDescription(" This refers to the count of MDCX (Modify Connection) messages received from the call agent since reset. ")
_VismXgcpMdcxFailCnts_Type = Counter32
_VismXgcpMdcxFailCnts_Object = MibTableColumn
vismXgcpMdcxFailCnts = _VismXgcpMdcxFailCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 5),
    _VismXgcpMdcxFailCnts_Type()
)
vismXgcpMdcxFailCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpMdcxFailCnts.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpMdcxFailCnts.setDescription(" This refers to the count of MDCX (Modify Connection) messages received from the call agent that were responded to with a failure return code. ")
_VismXgcpDlcxRcvCnts_Type = Counter32
_VismXgcpDlcxRcvCnts_Object = MibTableColumn
vismXgcpDlcxRcvCnts = _VismXgcpDlcxRcvCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 6),
    _VismXgcpDlcxRcvCnts_Type()
)
vismXgcpDlcxRcvCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpDlcxRcvCnts.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpDlcxRcvCnts.setDescription(" This refers to the count of DLCX (Delete Connection) messages received from the call agent since reset. ")
_VismXgcpDlcxRcvFailCnts_Type = Counter32
_VismXgcpDlcxRcvFailCnts_Object = MibTableColumn
vismXgcpDlcxRcvFailCnts = _VismXgcpDlcxRcvFailCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 7),
    _VismXgcpDlcxRcvFailCnts_Type()
)
vismXgcpDlcxRcvFailCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpDlcxRcvFailCnts.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpDlcxRcvFailCnts.setDescription(" This refers to the count of DLCX (Delete Connection) messages received from the call agent that were responded to with a failure return code. ")
_VismXgcpDlcxSentCnts_Type = Counter32
_VismXgcpDlcxSentCnts_Object = MibTableColumn
vismXgcpDlcxSentCnts = _VismXgcpDlcxSentCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 8),
    _VismXgcpDlcxSentCnts_Type()
)
vismXgcpDlcxSentCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpDlcxSentCnts.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpDlcxSentCnts.setDescription(" This refers to the count of DLCX (Delete Connection) messages sent to the call agent since reset. ")
_VismXgcpDlcxSentFailCnts_Type = Counter32
_VismXgcpDlcxSentFailCnts_Object = MibTableColumn
vismXgcpDlcxSentFailCnts = _VismXgcpDlcxSentFailCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 9),
    _VismXgcpDlcxSentFailCnts_Type()
)
vismXgcpDlcxSentFailCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpDlcxSentFailCnts.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpDlcxSentFailCnts.setDescription(" This refers to the count of DLCX (Delete Connection) messages sent to the call agent for which a response with failure return code was received or which timed out waiting for an acknowledgement. ")
_VismXgcpRqntCnts_Type = Counter32
_VismXgcpRqntCnts_Object = MibTableColumn
vismXgcpRqntCnts = _VismXgcpRqntCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 10),
    _VismXgcpRqntCnts_Type()
)
vismXgcpRqntCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpRqntCnts.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpRqntCnts.setDescription(" This refers to the count of RQNT (Request Notify) messages received from the call agent since reset. ")
_VismXgcpRqntFailCnts_Type = Counter32
_VismXgcpRqntFailCnts_Object = MibTableColumn
vismXgcpRqntFailCnts = _VismXgcpRqntFailCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 11),
    _VismXgcpRqntFailCnts_Type()
)
vismXgcpRqntFailCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpRqntFailCnts.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpRqntFailCnts.setDescription(" This refers to the count of RQNT (Request Notify) messages received from the call agent that were responded to with a failure return code. ")
_VismXgcpNtfyCnts_Type = Counter32
_VismXgcpNtfyCnts_Object = MibTableColumn
vismXgcpNtfyCnts = _VismXgcpNtfyCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 12),
    _VismXgcpNtfyCnts_Type()
)
vismXgcpNtfyCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpNtfyCnts.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpNtfyCnts.setDescription(" This refers to the count of NTFY (Notify) messages sent to the call agent since reset. ")
_VismXgcpNtfyFailCnts_Type = Counter32
_VismXgcpNtfyFailCnts_Object = MibTableColumn
vismXgcpNtfyFailCnts = _VismXgcpNtfyFailCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 13),
    _VismXgcpNtfyFailCnts_Type()
)
vismXgcpNtfyFailCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpNtfyFailCnts.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpNtfyFailCnts.setDescription(" This refers to the count of NTFY (Notify) messages sent to the call agent for which a response with failure return code was received or which timed out waiting for a response. ")
_VismXgcpAuepCnts_Type = Counter32
_VismXgcpAuepCnts_Object = MibTableColumn
vismXgcpAuepCnts = _VismXgcpAuepCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 14),
    _VismXgcpAuepCnts_Type()
)
vismXgcpAuepCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpAuepCnts.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpAuepCnts.setDescription(" This refers to the count of AUEP (Audit Endpoint) messages received from the call agent since reset. ")
_VismXgcpAuepFailCnts_Type = Counter32
_VismXgcpAuepFailCnts_Object = MibTableColumn
vismXgcpAuepFailCnts = _VismXgcpAuepFailCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 15),
    _VismXgcpAuepFailCnts_Type()
)
vismXgcpAuepFailCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpAuepFailCnts.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpAuepFailCnts.setDescription(" This refers to the count of AUEP (Audit Endpoint) messages received from the call agent that were responded to with a failure return code. ")
_VismXgcpAucxCnts_Type = Counter32
_VismXgcpAucxCnts_Object = MibTableColumn
vismXgcpAucxCnts = _VismXgcpAucxCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 16),
    _VismXgcpAucxCnts_Type()
)
vismXgcpAucxCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpAucxCnts.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpAucxCnts.setDescription(" This refers to the count of AUCX (Audit Connection) messages received from the call agent since reset. ")
_VismXgcpAucxFailCnts_Type = Counter32
_VismXgcpAucxFailCnts_Object = MibTableColumn
vismXgcpAucxFailCnts = _VismXgcpAucxFailCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 17),
    _VismXgcpAucxFailCnts_Type()
)
vismXgcpAucxFailCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpAucxFailCnts.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpAucxFailCnts.setDescription(" This refers to the count of AUCX (Audit Connection) messages received from the call agent that were responded to with a failure return code. ")
_VismXgcpRsipCnts_Type = Counter32
_VismXgcpRsipCnts_Object = MibTableColumn
vismXgcpRsipCnts = _VismXgcpRsipCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 18),
    _VismXgcpRsipCnts_Type()
)
vismXgcpRsipCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpRsipCnts.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpRsipCnts.setDescription(" This refers to the count of RSIP (Restart In Progress) messages sent to the call agent since reset. ")
_VismXgcpRsipFailCnts_Type = Counter32
_VismXgcpRsipFailCnts_Object = MibTableColumn
vismXgcpRsipFailCnts = _VismXgcpRsipFailCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 1, 4, 1, 19),
    _VismXgcpRsipFailCnts_Type()
)
vismXgcpRsipFailCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismXgcpRsipFailCnts.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpRsipFailCnts.setDescription(" This refers to the count of RSIP (Restart In Progress) messages sent to the call agent for which a response with failure return code was received or which timed out waiting for a response. ")
_VismXgcpEnhancementsObjects_ObjectIdentity = ObjectIdentity
vismXgcpEnhancementsObjects = _VismXgcpEnhancementsObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 2)
)


class _VismXgcpRestartInProgressTdinit_Type(Integer32):
    """Custom type vismXgcpRestartInProgressTdinit based on Integer32"""
    defaultValue = 15

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_VismXgcpRestartInProgressTdinit_Type.__name__ = "Integer32"
_VismXgcpRestartInProgressTdinit_Object = MibScalar
vismXgcpRestartInProgressTdinit = _VismXgcpRestartInProgressTdinit_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 2, 1),
    _VismXgcpRestartInProgressTdinit_Type()
)
vismXgcpRestartInProgressTdinit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismXgcpRestartInProgressTdinit.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpRestartInProgressTdinit.setReference(" Media Gateway Control Protocol (MGCP), version 1.0 bis, May 10, 2001 : Section 4.4.7 ")
if mibBuilder.loadTexts:
    vismXgcpRestartInProgressTdinit.setDescription("The endpoint becomes disconnected when it tries to communicate with the call agent and the retransmission procedure times out after retrying. The endpoint in disconnected state starts the disconnected timer initialised to the random value and uniformly distributed between 1 and initial waiting delay (Tdinit) in seconds. The gateway waits for either the end of this timer, or the reception of call agent command or the detection of local user activity for the endpoint. When the disconnected timer elapses, or when a command is received from the call agent or when there is a local user activity, the Media Gateway sends the Restart In Progress command with the restart method as RM:disconnected to the Media Gateway Controller. The initial waiting delay (Tdinit) timeout value is defined by this MIB object. The recommended value of this object is 15 seconds. ")


class _VismXgcpRestartInProgressTdmin_Type(Integer32):
    """Custom type vismXgcpRestartInProgressTdmin based on Integer32"""
    defaultValue = 15

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_VismXgcpRestartInProgressTdmin_Type.__name__ = "Integer32"
_VismXgcpRestartInProgressTdmin_Object = MibScalar
vismXgcpRestartInProgressTdmin = _VismXgcpRestartInProgressTdmin_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 2, 2),
    _VismXgcpRestartInProgressTdmin_Type()
)
vismXgcpRestartInProgressTdmin.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismXgcpRestartInProgressTdmin.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpRestartInProgressTdmin.setReference(" Media Gateway Control Protocol (MGCP), version 1.0 bis, May 10, 2001 : Section 4.4.7 ")
if mibBuilder.loadTexts:
    vismXgcpRestartInProgressTdmin.setDescription("The endpoint becomes disconnected when it tries to communicate with the call agent and the retransmission procedure times out after retrying. The endpoint in disconnected state starts the disconnected timer initialised to the random value and uniformly distributed between 1 and initial waiting delay (Tdinit) in seconds. The gateway waits for either the end of this timer, or the reception of call agent command or the detection of local user activity for the endpoint. When the disconnected timer elapses, or when a command is received from the call agent or when there is a local user activity, the Media Gateway sends the Restart In Progress command with the restart method as RM:disconnected to the Media Gateway Controller. In case of local user activity, a provisionable disconnected minimum waiting delay (Tdmin) must have been elapsed since the gateway became disconnected. The minimum waiting delay (Tdmin) timeout value used by the Media Gateway to send the Restart In Progress with the restart method as RM:disconnected to the Media Gateway Controller if there is any local user activity is defined by this object. Media Gateway initiated delete connection (DLCX) or restart in progress (RSIP) commands are not considered as local user activity. The events observed on the TDM interface or on the network constitute the local user activity. The recommended value of this object is 15 seconds. ")


class _VismXgcpRestartInProgressTdmax_Type(Integer32):
    """Custom type vismXgcpRestartInProgressTdmax based on Integer32"""
    defaultValue = 600

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 5000),
    )


_VismXgcpRestartInProgressTdmax_Type.__name__ = "Integer32"
_VismXgcpRestartInProgressTdmax_Object = MibScalar
vismXgcpRestartInProgressTdmax = _VismXgcpRestartInProgressTdmax_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 5, 2, 3),
    _VismXgcpRestartInProgressTdmax_Type()
)
vismXgcpRestartInProgressTdmax.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismXgcpRestartInProgressTdmax.setStatus("current")
if mibBuilder.loadTexts:
    vismXgcpRestartInProgressTdmax.setReference(" Media Gateway Control Protocol (MGCP), version 1.0 bis, May 10, 2001 : Section 4.4.7 ")
if mibBuilder.loadTexts:
    vismXgcpRestartInProgressTdmax.setDescription("The maximum waiting delay (Tdmax) timeout value used by the Media Gateway to send the Restart In Progress with the restart method as RM:disconnected to the Media Gateway Controller when the endpoint has become disconnected is defined by this object. The endpoint becomes disconnected when it tries to communicate with the call agent and the retransmission procedure times out after retrying. The endpoint in disconnected state starts the disconnected timer initialised to the random value and uniformly distributed between 1 and initial waiting delay (Tdinit) in seconds. The gateway waits for either the end of this timer, or the reception of call agent command or the detection of local user activity for the endpoint. When the disconnected timer elapses, or when a command is received from the call agent or when there is a local user activity, the Media Gateway sends the Restart In Progress command with the restart method as RM:disconnected to the Media Gateway Controller. If the disconnected procedure still left the endpoint disconnected, the disconnected timer is doubled subject to a provisionable disconnected maximum waiting delay (Tdmax) in seconds and the gateway starts the new disconnected procedure again. Once the maximum value is reached, the subsequent disconnected Restart In Progress commands use the maximum waiting delay (Tdmax). The recommended value of this object is 600 seconds. ")
_CiscoVismXgcpExtMIBConformance_ObjectIdentity = ObjectIdentity
ciscoVismXgcpExtMIBConformance = _CiscoVismXgcpExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 94, 2)
)
_CiscoVismXgcpExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVismXgcpExtMIBGroups = _CiscoVismXgcpExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 94, 2, 1)
)
_CiscoVismXgcpExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVismXgcpExtMIBCompliances = _CiscoVismXgcpExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 94, 2, 2)
)

# Managed Objects groups

ciscoVismXgcpExtensionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 94, 2, 1, 1)
)
ciscoVismXgcpExtensionGroup.setObjects(
      *(("CISCO-VISM-XGCP-EXT", "vismXgcpRequestMaxTimeout"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpPort"))
)
if mibBuilder.loadTexts:
    ciscoVismXgcpExtensionGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismXgcpExtensionGroup.setDescription("The collection of objects which are used to represent VISM XGCP MIB.")

ciscoVismXgcpCoreGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 94, 2, 1, 2)
)
ciscoVismXgcpCoreGroup.setObjects(
      *(("CISCO-VISM-XGCP-EXT", "vismXgcpPeerNumber"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpPeerProtocolNumber"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpPeerPort"))
)
if mibBuilder.loadTexts:
    ciscoVismXgcpCoreGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismXgcpCoreGroup.setDescription("The collection of objects which are used to represent VISM peer XGCP MIB configuration.")

ciscoVismXgcpStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 94, 2, 1, 3)
)
ciscoVismXgcpStatsGroup.setObjects(
      *(("CISCO-VISM-XGCP-EXT", "vismXgcpIpAddress"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpCrcxCnts"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpCrcxFailCnts"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpMdcxCnts"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpMdcxFailCnts"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpDlcxRcvCnts"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpDlcxRcvFailCnts"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpDlcxSentCnts"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpDlcxSentFailCnts"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpRqntCnts"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpRqntFailCnts"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpNtfyCnts"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpNtfyFailCnts"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpAuepCnts"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpAuepFailCnts"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpAucxCnts"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpAucxFailCnts"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpRsipCnts"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpRsipFailCnts"))
)
if mibBuilder.loadTexts:
    ciscoVismXgcpStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismXgcpStatsGroup.setDescription("The collection of objects which are used to represent VISM peer XGCP MIB Statistics information.")

ciscoVismXgcpEnhancementGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 94, 2, 1, 4)
)
ciscoVismXgcpEnhancementGroup.setObjects(
      *(("CISCO-VISM-XGCP-EXT", "vismXgcpRestartInProgressTdinit"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpRestartInProgressTdmin"),
        ("CISCO-VISM-XGCP-EXT", "vismXgcpRestartInProgressTdmax"))
)
if mibBuilder.loadTexts:
    ciscoVismXgcpEnhancementGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismXgcpEnhancementGroup.setDescription("The collection of objects which are used to represent VISM XGCP Enhancement.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVismXgcpExtCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 94, 2, 2, 1)
)
ciscoVismXgcpExtCompliance.setObjects(
      *(("CISCO-VISM-XGCP-EXT", "ciscoVismXgcpExtensionGroup"),
        ("CISCO-VISM-XGCP-EXT", "ciscoVismXgcpCoreGroup"),
        ("CISCO-VISM-XGCP-EXT", "ciscoVismXgcpStatsGroup"),
        ("CISCO-VISM-XGCP-EXT", "ciscoVismXgcpEnhancementGroup"))
)
if mibBuilder.loadTexts:
    ciscoVismXgcpExtCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVismXgcpExtCompliance.setDescription("The compliance statement for objects related to VISM-XGCP-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VISM-XGCP-EXT",
    **{"vismXgcpExtensionGrp": vismXgcpExtensionGrp,
       "vismXgcpCoreObjects": vismXgcpCoreObjects,
       "vismXgcpRequestMaxTimeout": vismXgcpRequestMaxTimeout,
       "vismXgcpPort": vismXgcpPort,
       "vismXgcpPeerTable": vismXgcpPeerTable,
       "vismXgcpPeerEntry": vismXgcpPeerEntry,
       "vismXgcpPeerNumber": vismXgcpPeerNumber,
       "vismXgcpPeerProtocolNumber": vismXgcpPeerProtocolNumber,
       "vismXgcpPeerPort": vismXgcpPeerPort,
       "vismXgcpMsgStatTable": vismXgcpMsgStatTable,
       "vismXgcpMsgStatEntry": vismXgcpMsgStatEntry,
       "vismXgcpIpAddress": vismXgcpIpAddress,
       "vismXgcpCrcxCnts": vismXgcpCrcxCnts,
       "vismXgcpCrcxFailCnts": vismXgcpCrcxFailCnts,
       "vismXgcpMdcxCnts": vismXgcpMdcxCnts,
       "vismXgcpMdcxFailCnts": vismXgcpMdcxFailCnts,
       "vismXgcpDlcxRcvCnts": vismXgcpDlcxRcvCnts,
       "vismXgcpDlcxRcvFailCnts": vismXgcpDlcxRcvFailCnts,
       "vismXgcpDlcxSentCnts": vismXgcpDlcxSentCnts,
       "vismXgcpDlcxSentFailCnts": vismXgcpDlcxSentFailCnts,
       "vismXgcpRqntCnts": vismXgcpRqntCnts,
       "vismXgcpRqntFailCnts": vismXgcpRqntFailCnts,
       "vismXgcpNtfyCnts": vismXgcpNtfyCnts,
       "vismXgcpNtfyFailCnts": vismXgcpNtfyFailCnts,
       "vismXgcpAuepCnts": vismXgcpAuepCnts,
       "vismXgcpAuepFailCnts": vismXgcpAuepFailCnts,
       "vismXgcpAucxCnts": vismXgcpAucxCnts,
       "vismXgcpAucxFailCnts": vismXgcpAucxFailCnts,
       "vismXgcpRsipCnts": vismXgcpRsipCnts,
       "vismXgcpRsipFailCnts": vismXgcpRsipFailCnts,
       "vismXgcpEnhancementsObjects": vismXgcpEnhancementsObjects,
       "vismXgcpRestartInProgressTdinit": vismXgcpRestartInProgressTdinit,
       "vismXgcpRestartInProgressTdmin": vismXgcpRestartInProgressTdmin,
       "vismXgcpRestartInProgressTdmax": vismXgcpRestartInProgressTdmax,
       "ciscoVismXgcpExtMIB": ciscoVismXgcpExtMIB,
       "ciscoVismXgcpExtMIBConformance": ciscoVismXgcpExtMIBConformance,
       "ciscoVismXgcpExtMIBGroups": ciscoVismXgcpExtMIBGroups,
       "ciscoVismXgcpExtensionGroup": ciscoVismXgcpExtensionGroup,
       "ciscoVismXgcpCoreGroup": ciscoVismXgcpCoreGroup,
       "ciscoVismXgcpStatsGroup": ciscoVismXgcpStatsGroup,
       "ciscoVismXgcpEnhancementGroup": ciscoVismXgcpEnhancementGroup,
       "ciscoVismXgcpExtMIBCompliances": ciscoVismXgcpExtMIBCompliances,
       "ciscoVismXgcpExtCompliance": ciscoVismXgcpExtCompliance}
)
