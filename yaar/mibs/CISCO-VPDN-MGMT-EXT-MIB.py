# SNMP MIB module (CISCO-VPDN-MGMT-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VPDN-MGMT-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:17:06 2026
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

(cvpdnSessionAttrEntry,
 cvpdnTunnelAttrEntry) = mibBuilder.importSymbols(
    "CISCO-VPDN-MGMT-MIB",
    "cvpdnSessionAttrEntry",
    "cvpdnTunnelAttrEntry")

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

ciscoVpdnMgmtExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 51)
)
if mibBuilder.loadTexts:
    ciscoVpdnMgmtExtMIB.setRevisions(
        ("2011-12-01 00:00",
         "2007-06-04 00:00",
         "1999-04-14 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVpdnMgmtExtMIB.setLastUpdated("201112010000Z")
if mibBuilder.loadTexts:
    ciscoVpdnMgmtExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVpdnMgmtExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-vpdn@cisco.com")
if mibBuilder.loadTexts:
    ciscoVpdnMgmtExtMIB.setDescription("Cisco VPDN management MIB extension Module. This MIB is a supplement to CISCO-VPDN-MGMT-MIB.my. The main enhancements are: 1. Added cvpdnTunnelExtTable for more tunnel information. 2. Added cvpdnSessionExtTable for more session information. Please notice that objects in CvpdnTunnelEntry and CvpdnTunnelSessionEntry are still applicable to the corresponding tunnels and sessions.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoVpdnMgmtExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoVpdnMgmtExtMIBObjects = _CiscoVpdnMgmtExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1)
)
_CvpdnTunnelExtInfo_ObjectIdentity = ObjectIdentity
cvpdnTunnelExtInfo = _CvpdnTunnelExtInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 1)
)
_CvpdnTunnelExtTable_Object = MibTable
cvpdnTunnelExtTable = _CvpdnTunnelExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cvpdnTunnelExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelExtTable.setDescription("Vpn Tunnel table includes all tunnels configured.")
_CvpdnTunnelExtEntry_Object = MibTableRow
cvpdnTunnelExtEntry = _CvpdnTunnelExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cvpdnTunnelExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelExtEntry.setDescription("Please notice that this entry is a supplement to CvpdnTunnelEntry in CISCO-VPDN-MGMT-MIB for the L2TP tunnels. Here more objects are used to reflect tunnel parameters. Included are tunnel statistics, UDP port numbers and the time of last state (cvpdnTunnelState) change.")


class _CvpdnTunnelLocalPort_Type(Integer32):
    """Custom type cvpdnTunnelLocalPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CvpdnTunnelLocalPort_Type.__name__ = "Integer32"
_CvpdnTunnelLocalPort_Object = MibTableColumn
cvpdnTunnelLocalPort = _CvpdnTunnelLocalPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 1, 1, 1, 1),
    _CvpdnTunnelLocalPort_Type()
)
cvpdnTunnelLocalPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelLocalPort.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelLocalPort.setDescription("The local port number of the tunnel. This is the UDP port of the interface at the local end of the tunnel.")


class _CvpdnTunnelRemotePort_Type(Integer32):
    """Custom type cvpdnTunnelRemotePort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CvpdnTunnelRemotePort_Type.__name__ = "Integer32"
_CvpdnTunnelRemotePort_Object = MibTableColumn
cvpdnTunnelRemotePort = _CvpdnTunnelRemotePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 1, 1, 1, 2),
    _CvpdnTunnelRemotePort_Type()
)
cvpdnTunnelRemotePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelRemotePort.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelRemotePort.setDescription("The remote port number of the tunnel. This is the UDP port of the interface at the remote end of the tunnel.")
_CvpdnTunnelLastChange_Type = TimeTicks
_CvpdnTunnelLastChange_Object = MibTableColumn
cvpdnTunnelLastChange = _CvpdnTunnelLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 1, 1, 1, 3),
    _CvpdnTunnelLastChange_Type()
)
cvpdnTunnelLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelLastChange.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelLastChange.setDescription("The time of last state change reflected in cvpdnTunnelState.")
_CvpdnTunnelPacketsOut_Type = Counter32
_CvpdnTunnelPacketsOut_Object = MibTableColumn
cvpdnTunnelPacketsOut = _CvpdnTunnelPacketsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 1, 1, 1, 4),
    _CvpdnTunnelPacketsOut_Type()
)
cvpdnTunnelPacketsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelPacketsOut.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelPacketsOut.setUnits("packets")
if mibBuilder.loadTexts:
    cvpdnTunnelPacketsOut.setDescription("The total number of output packets through the tunnel.")
_CvpdnTunnelBytesOut_Type = Counter32
_CvpdnTunnelBytesOut_Object = MibTableColumn
cvpdnTunnelBytesOut = _CvpdnTunnelBytesOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 1, 1, 1, 5),
    _CvpdnTunnelBytesOut_Type()
)
cvpdnTunnelBytesOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelBytesOut.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvpdnTunnelBytesOut.setUnits("bytes")
if mibBuilder.loadTexts:
    cvpdnTunnelBytesOut.setDescription("The total number of output bytes through the tunnel. cvpdnTunnelBytesOut object is superseded by cvpdnTunnelBytesOut64.")
_CvpdnTunnelPacketsIn_Type = Counter32
_CvpdnTunnelPacketsIn_Object = MibTableColumn
cvpdnTunnelPacketsIn = _CvpdnTunnelPacketsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 1, 1, 1, 6),
    _CvpdnTunnelPacketsIn_Type()
)
cvpdnTunnelPacketsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelPacketsIn.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelPacketsIn.setUnits("packets")
if mibBuilder.loadTexts:
    cvpdnTunnelPacketsIn.setDescription("The total number of input packets through the tunnel.")
_CvpdnTunnelBytesIn_Type = Counter32
_CvpdnTunnelBytesIn_Object = MibTableColumn
cvpdnTunnelBytesIn = _CvpdnTunnelBytesIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 1, 1, 1, 7),
    _CvpdnTunnelBytesIn_Type()
)
cvpdnTunnelBytesIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelBytesIn.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvpdnTunnelBytesIn.setUnits("bytes")
if mibBuilder.loadTexts:
    cvpdnTunnelBytesIn.setDescription("The total number of input bytes through the tunnel. cvpdnTunnelBytesIn object is superseded by cvpdnTunnelBytesIn64.")
_CvpdnTunnelBytesIn64_Type = Counter64
_CvpdnTunnelBytesIn64_Object = MibTableColumn
cvpdnTunnelBytesIn64 = _CvpdnTunnelBytesIn64_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 1, 1, 1, 8),
    _CvpdnTunnelBytesIn64_Type()
)
cvpdnTunnelBytesIn64.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelBytesIn64.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelBytesIn64.setDescription("The total number of input bytes through the tunnel.")
_CvpdnTunnelBytesOut64_Type = Counter64
_CvpdnTunnelBytesOut64_Object = MibTableColumn
cvpdnTunnelBytesOut64 = _CvpdnTunnelBytesOut64_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 1, 1, 1, 9),
    _CvpdnTunnelBytesOut64_Type()
)
cvpdnTunnelBytesOut64.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelBytesOut64.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelBytesOut64.setDescription("The total number of output bytes through the tunnel.")
_CvpdnSessionExtInfo_ObjectIdentity = ObjectIdentity
cvpdnSessionExtInfo = _CvpdnSessionExtInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2)
)
_CvpdnSessionExtTable_Object = MibTable
cvpdnSessionExtTable = _CvpdnSessionExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cvpdnSessionExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionExtTable.setDescription("Session table includes all Sessions currently active.")
_CvpdnSessionExtEntry_Object = MibTableRow
cvpdnSessionExtEntry = _CvpdnSessionExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    cvpdnSessionExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionExtEntry.setDescription("Please notice that this entry is a supplement to CvpdnTunnelSessionEntry in CISCO-VPDN-MGMT-MIB for the L2TP sessions. Here more objects are used to reflect session parameters.")


class _CvpdnSessionRemoteId_Type(Integer32):
    """Custom type cvpdnSessionRemoteId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CvpdnSessionRemoteId_Type.__name__ = "Integer32"
_CvpdnSessionRemoteId_Object = MibTableColumn
cvpdnSessionRemoteId = _CvpdnSessionRemoteId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 1),
    _CvpdnSessionRemoteId_Type()
)
cvpdnSessionRemoteId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionRemoteId.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionRemoteId.setDescription("The remote end ID of an active VPN tunnel user session.")


class _CvpdnSessionInterfaceName_Type(DisplayString):
    """Custom type cvpdnSessionInterfaceName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CvpdnSessionInterfaceName_Type.__name__ = "DisplayString"
_CvpdnSessionInterfaceName_Object = MibTableColumn
cvpdnSessionInterfaceName = _CvpdnSessionInterfaceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 2),
    _CvpdnSessionInterfaceName_Type()
)
cvpdnSessionInterfaceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionInterfaceName.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionInterfaceName.setDescription("The interface name (description) of the user session.")
_CvpdnSessionLastChange_Type = TimeTicks
_CvpdnSessionLastChange_Object = MibTableColumn
cvpdnSessionLastChange = _CvpdnSessionLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 3),
    _CvpdnSessionLastChange_Type()
)
cvpdnSessionLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionLastChange.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionLastChange.setDescription("The time stamp of last change in cvpdnTunnelSessionState.")
_CvpdnSessionOutOfOrderPackets_Type = Counter32
_CvpdnSessionOutOfOrderPackets_Object = MibTableColumn
cvpdnSessionOutOfOrderPackets = _CvpdnSessionOutOfOrderPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 4),
    _CvpdnSessionOutOfOrderPackets_Type()
)
cvpdnSessionOutOfOrderPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionOutOfOrderPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionOutOfOrderPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cvpdnSessionOutOfOrderPackets.setDescription("The total number of out of order packets through this active user session.")
_CvpdnSessionSequencing_Type = TruthValue
_CvpdnSessionSequencing_Object = MibTableColumn
cvpdnSessionSequencing = _CvpdnSessionSequencing_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 5),
    _CvpdnSessionSequencing_Type()
)
cvpdnSessionSequencing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionSequencing.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionSequencing.setDescription("The object indicates whether sequencing is on or not.")


class _CvpdnSessionSendSequence_Type(Integer32):
    """Custom type cvpdnSessionSendSequence based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CvpdnSessionSendSequence_Type.__name__ = "Integer32"
_CvpdnSessionSendSequence_Object = MibTableColumn
cvpdnSessionSendSequence = _CvpdnSessionSendSequence_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 6),
    _CvpdnSessionSendSequence_Type()
)
cvpdnSessionSendSequence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionSendSequence.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionSendSequence.setDescription("This object contains the next send sequence number for for this session.")


class _CvpdnSessionRecvSequence_Type(Integer32):
    """Custom type cvpdnSessionRecvSequence based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CvpdnSessionRecvSequence_Type.__name__ = "Integer32"
_CvpdnSessionRecvSequence_Object = MibTableColumn
cvpdnSessionRecvSequence = _CvpdnSessionRecvSequence_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 7),
    _CvpdnSessionRecvSequence_Type()
)
cvpdnSessionRecvSequence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionRecvSequence.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionRecvSequence.setDescription("This object contains the next receive sequence number expected to be received on this session.")


class _CvpdnSessionRemoteSendSequence_Type(Integer32):
    """Custom type cvpdnSessionRemoteSendSequence based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CvpdnSessionRemoteSendSequence_Type.__name__ = "Integer32"
_CvpdnSessionRemoteSendSequence_Object = MibTableColumn
cvpdnSessionRemoteSendSequence = _CvpdnSessionRemoteSendSequence_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 8),
    _CvpdnSessionRemoteSendSequence_Type()
)
cvpdnSessionRemoteSendSequence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionRemoteSendSequence.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionRemoteSendSequence.setDescription("This object contains the next send sequence number for for this session.")


class _CvpdnSessionRemoteRecvSequence_Type(Integer32):
    """Custom type cvpdnSessionRemoteRecvSequence based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CvpdnSessionRemoteRecvSequence_Type.__name__ = "Integer32"
_CvpdnSessionRemoteRecvSequence_Object = MibTableColumn
cvpdnSessionRemoteRecvSequence = _CvpdnSessionRemoteRecvSequence_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 9),
    _CvpdnSessionRemoteRecvSequence_Type()
)
cvpdnSessionRemoteRecvSequence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionRemoteRecvSequence.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionRemoteRecvSequence.setDescription("This object contains the next receive sequence number expected to be received on this session.")
_CvpdnSessionSentZLB_Type = Counter32
_CvpdnSessionSentZLB_Object = MibTableColumn
cvpdnSessionSentZLB = _CvpdnSessionSentZLB_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 10),
    _CvpdnSessionSentZLB_Type()
)
cvpdnSessionSentZLB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionSentZLB.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionSentZLB.setDescription("This object returns the total number of Zero Length Body acknowledgement packets transmitted on this session.")
_CvpdnSessionRecvZLB_Type = Counter32
_CvpdnSessionRecvZLB_Object = MibTableColumn
cvpdnSessionRecvZLB = _CvpdnSessionRecvZLB_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 11),
    _CvpdnSessionRecvZLB_Type()
)
cvpdnSessionRecvZLB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionRecvZLB.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionRecvZLB.setDescription("This object returns the total number of Zero Length Body acknowlegement payload packets received for this session.")
_CvpdnSessionSentRBits_Type = Counter32
_CvpdnSessionSentRBits_Object = MibTableColumn
cvpdnSessionSentRBits = _CvpdnSessionSentRBits_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 12),
    _CvpdnSessionSentRBits_Type()
)
cvpdnSessionSentRBits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionSentRBits.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionSentRBits.setDescription("This object contains the total number of sequence number resets (payload packets with the R-bit set) received on this session.")
_CvpdnSessionRecvRBits_Type = Counter32
_CvpdnSessionRecvRBits_Object = MibTableColumn
cvpdnSessionRecvRBits = _CvpdnSessionRecvRBits_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 13),
    _CvpdnSessionRecvRBits_Type()
)
cvpdnSessionRecvRBits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionRecvRBits.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionRecvRBits.setDescription("This object contains the total number of sequence number resets (payload packets with the R-bit set) received on this session.")


class _CvpdnSessionLocalWindowSize_Type(Integer32):
    """Custom type cvpdnSessionLocalWindowSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CvpdnSessionLocalWindowSize_Type.__name__ = "Integer32"
_CvpdnSessionLocalWindowSize_Object = MibTableColumn
cvpdnSessionLocalWindowSize = _CvpdnSessionLocalWindowSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 14),
    _CvpdnSessionLocalWindowSize_Type()
)
cvpdnSessionLocalWindowSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionLocalWindowSize.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionLocalWindowSize.setDescription("This object returns the local send window size for this session. If the value of the object cvpdnSessionSequencing is false, then this object should return value zero.")


class _CvpdnSessionRemoteWindowSize_Type(Integer32):
    """Custom type cvpdnSessionRemoteWindowSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CvpdnSessionRemoteWindowSize_Type.__name__ = "Integer32"
_CvpdnSessionRemoteWindowSize_Object = MibTableColumn
cvpdnSessionRemoteWindowSize = _CvpdnSessionRemoteWindowSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 15),
    _CvpdnSessionRemoteWindowSize_Type()
)
cvpdnSessionRemoteWindowSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionRemoteWindowSize.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionRemoteWindowSize.setDescription("This object returns the initial remote send window size for this session. If the value of the object cvpdnSessionSequencingState is none(1) then this object should not be interpreted.")


class _CvpdnSessionCurrentWindowSize_Type(Integer32):
    """Custom type cvpdnSessionCurrentWindowSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CvpdnSessionCurrentWindowSize_Type.__name__ = "Integer32"
_CvpdnSessionCurrentWindowSize_Object = MibTableColumn
cvpdnSessionCurrentWindowSize = _CvpdnSessionCurrentWindowSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 16),
    _CvpdnSessionCurrentWindowSize_Type()
)
cvpdnSessionCurrentWindowSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionCurrentWindowSize.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionCurrentWindowSize.setDescription("This object returns the local send window size for this session. If the value of the object cvpdnSessionSequencingState is none(1) then this object should not be interpreted.")


class _CvpdnSessionMinimumWindowSize_Type(Integer32):
    """Custom type cvpdnSessionMinimumWindowSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CvpdnSessionMinimumWindowSize_Type.__name__ = "Integer32"
_CvpdnSessionMinimumWindowSize_Object = MibTableColumn
cvpdnSessionMinimumWindowSize = _CvpdnSessionMinimumWindowSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 17),
    _CvpdnSessionMinimumWindowSize_Type()
)
cvpdnSessionMinimumWindowSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionMinimumWindowSize.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionMinimumWindowSize.setDescription("This object returns the initial remote send window size for this session. If the value of the object cvpdnSessionSequencingState is none(1) then this object should not be interpreted.")


class _CvpdnSessionATOTimeouts_Type(Integer32):
    """Custom type cvpdnSessionATOTimeouts based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CvpdnSessionATOTimeouts_Type.__name__ = "Integer32"
_CvpdnSessionATOTimeouts_Object = MibTableColumn
cvpdnSessionATOTimeouts = _CvpdnSessionATOTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 18),
    _CvpdnSessionATOTimeouts_Type()
)
cvpdnSessionATOTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionATOTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionATOTimeouts.setUnits("msecs")
if mibBuilder.loadTexts:
    cvpdnSessionATOTimeouts.setDescription("The object reflects the current adaptive timeout the system is using.")


class _CvpdnSessionOutGoingQueueSize_Type(Integer32):
    """Custom type cvpdnSessionOutGoingQueueSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CvpdnSessionOutGoingQueueSize_Type.__name__ = "Integer32"
_CvpdnSessionOutGoingQueueSize_Object = MibTableColumn
cvpdnSessionOutGoingQueueSize = _CvpdnSessionOutGoingQueueSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 19),
    _CvpdnSessionOutGoingQueueSize_Type()
)
cvpdnSessionOutGoingQueueSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionOutGoingQueueSize.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionOutGoingQueueSize.setDescription("The object reflects the queue size of out going queue.")


class _CvpdnSessionCalculationType_Type(Integer32):
    """Custom type cvpdnSessionCalculationType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("manual", 1),
          ("adaptive", 2))
    )


_CvpdnSessionCalculationType_Type.__name__ = "Integer32"
_CvpdnSessionCalculationType_Object = MibTableColumn
cvpdnSessionCalculationType = _CvpdnSessionCalculationType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 20),
    _CvpdnSessionCalculationType_Type()
)
cvpdnSessionCalculationType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionCalculationType.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionCalculationType.setDescription("The object reflects the round trip time calculation type.")


class _CvpdnSessionAdaptiveTimeOut_Type(Integer32):
    """Custom type cvpdnSessionAdaptiveTimeOut based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CvpdnSessionAdaptiveTimeOut_Type.__name__ = "Integer32"
_CvpdnSessionAdaptiveTimeOut_Object = MibTableColumn
cvpdnSessionAdaptiveTimeOut = _CvpdnSessionAdaptiveTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 21),
    _CvpdnSessionAdaptiveTimeOut_Type()
)
cvpdnSessionAdaptiveTimeOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAdaptiveTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAdaptiveTimeOut.setUnits("msecs")
if mibBuilder.loadTexts:
    cvpdnSessionAdaptiveTimeOut.setDescription("The object reflects the configured session adaptive timeout.")


class _CvpdnSessionRoundTripTime_Type(Integer32):
    """Custom type cvpdnSessionRoundTripTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CvpdnSessionRoundTripTime_Type.__name__ = "Integer32"
_CvpdnSessionRoundTripTime_Object = MibTableColumn
cvpdnSessionRoundTripTime = _CvpdnSessionRoundTripTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 22),
    _CvpdnSessionRoundTripTime_Type()
)
cvpdnSessionRoundTripTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionRoundTripTime.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionRoundTripTime.setUnits("msecs")
if mibBuilder.loadTexts:
    cvpdnSessionRoundTripTime.setDescription("The object reflects the round trip time.")


class _CvpdnSessionPktProcessingDelay_Type(Integer32):
    """Custom type cvpdnSessionPktProcessingDelay based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CvpdnSessionPktProcessingDelay_Type.__name__ = "Integer32"
_CvpdnSessionPktProcessingDelay_Object = MibTableColumn
cvpdnSessionPktProcessingDelay = _CvpdnSessionPktProcessingDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 23),
    _CvpdnSessionPktProcessingDelay_Type()
)
cvpdnSessionPktProcessingDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionPktProcessingDelay.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionPktProcessingDelay.setUnits("packets")
if mibBuilder.loadTexts:
    cvpdnSessionPktProcessingDelay.setDescription("The object reflects the number of packets in processing delay for this session.")


class _CvpdnSessionZLBTime_Type(Integer32):
    """Custom type cvpdnSessionZLBTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CvpdnSessionZLBTime_Type.__name__ = "Integer32"
_CvpdnSessionZLBTime_Object = MibTableColumn
cvpdnSessionZLBTime = _CvpdnSessionZLBTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 1, 2, 1, 1, 24),
    _CvpdnSessionZLBTime_Type()
)
cvpdnSessionZLBTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionZLBTime.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionZLBTime.setUnits("msecs")
if mibBuilder.loadTexts:
    cvpdnSessionZLBTime.setDescription("The object reflects the zero length body time interval.")
_CiscoVpdnMgtExtMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoVpdnMgtExtMIBNotificationPrefix = _CiscoVpdnMgtExtMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 2)
)
_CiscoVpdnMgmtExtMIBConformance_ObjectIdentity = ObjectIdentity
ciscoVpdnMgmtExtMIBConformance = _CiscoVpdnMgmtExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 3)
)
_CiscoVpdnMgmtExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVpdnMgmtExtMIBCompliances = _CiscoVpdnMgmtExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 3, 1)
)
_CiscoVpdnMgmtExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVpdnMgmtExtMIBGroups = _CiscoVpdnMgmtExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 3, 2)
)
cvpdnTunnelAttrEntry.registerAugmentions(
    ("CISCO-VPDN-MGMT-EXT-MIB",
     "cvpdnTunnelExtEntry")
)
cvpdnTunnelExtEntry.setIndexNames(*cvpdnTunnelAttrEntry.getIndexNames())
cvpdnSessionAttrEntry.registerAugmentions(
    ("CISCO-VPDN-MGMT-EXT-MIB",
     "cvpdnSessionExtEntry")
)
cvpdnSessionExtEntry.setIndexNames(*cvpdnSessionAttrEntry.getIndexNames())

# Managed Objects groups

cvpdnTunnelExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 3, 2, 1)
)
cvpdnTunnelExtGroup.setObjects(
      *(("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnTunnelLocalPort"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnTunnelRemotePort"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnTunnelLastChange"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnTunnelPacketsIn"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnTunnelPacketsOut"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnTunnelBytesIn"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnTunnelBytesOut"))
)
if mibBuilder.loadTexts:
    cvpdnTunnelExtGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvpdnTunnelExtGroup.setDescription("VPN Tunnel Group. cvpdnTunnelExtGroup is superseded by cvpdnTunnelExtGroupV2")

cvpdnSessionExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 3, 2, 2)
)
cvpdnSessionExtGroup.setObjects(
      *(("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionRemoteId"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionInterfaceName"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionLastChange"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionSequencing"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionSendSequence"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionRecvSequence"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionRemoteSendSequence"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionRemoteRecvSequence"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionOutOfOrderPackets"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionSentZLB"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionRecvZLB"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionSentRBits"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionRecvRBits"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionLocalWindowSize"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionRemoteWindowSize"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionCurrentWindowSize"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionMinimumWindowSize"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionATOTimeouts"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionOutGoingQueueSize"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionCalculationType"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionAdaptiveTimeOut"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionRoundTripTime"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionPktProcessingDelay"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionZLBTime"))
)
if mibBuilder.loadTexts:
    cvpdnSessionExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionExtGroup.setDescription("VPDP Session Group.")

cvpdnTunnelExtGroupV2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 3, 2, 3)
)
cvpdnTunnelExtGroupV2.setObjects(
      *(("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnTunnelLocalPort"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnTunnelRemotePort"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnTunnelLastChange"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnTunnelPacketsOut"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnTunnelPacketsIn"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnTunnelBytesIn64"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnTunnelBytesOut64"))
)
if mibBuilder.loadTexts:
    cvpdnTunnelExtGroupV2.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelExtGroupV2.setDescription("VPN Tunnel Group Version 2.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVpdnMgmtExtMIBBasicCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 3, 1, 1)
)
ciscoVpdnMgmtExtMIBBasicCompliance.setObjects(
      *(("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnTunnelExtGroup"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionExtGroup"))
)
if mibBuilder.loadTexts:
    ciscoVpdnMgmtExtMIBBasicCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoVpdnMgmtExtMIBBasicCompliance.setDescription("The compliance statement for entities which implement the Cisco VPN Management MIB. ciscoVpdnMgmtExtMIBBasicCompliance is superseded by ciscoVpdnMgmtExtMIBBasicComplianceV2.")

ciscoVpdnMgmtExtMIBBasicComplianceV2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 51, 3, 1, 2)
)
ciscoVpdnMgmtExtMIBBasicComplianceV2.setObjects(
      *(("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnSessionExtGroup"),
        ("CISCO-VPDN-MGMT-EXT-MIB", "cvpdnTunnelExtGroupV2"))
)
if mibBuilder.loadTexts:
    ciscoVpdnMgmtExtMIBBasicComplianceV2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVpdnMgmtExtMIBBasicComplianceV2.setDescription("The compliance statement for entities which implement the Cisco VPN Management MIB Version 2.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VPDN-MGMT-EXT-MIB",
    **{"ciscoVpdnMgmtExtMIB": ciscoVpdnMgmtExtMIB,
       "ciscoVpdnMgmtExtMIBObjects": ciscoVpdnMgmtExtMIBObjects,
       "cvpdnTunnelExtInfo": cvpdnTunnelExtInfo,
       "cvpdnTunnelExtTable": cvpdnTunnelExtTable,
       "cvpdnTunnelExtEntry": cvpdnTunnelExtEntry,
       "cvpdnTunnelLocalPort": cvpdnTunnelLocalPort,
       "cvpdnTunnelRemotePort": cvpdnTunnelRemotePort,
       "cvpdnTunnelLastChange": cvpdnTunnelLastChange,
       "cvpdnTunnelPacketsOut": cvpdnTunnelPacketsOut,
       "cvpdnTunnelBytesOut": cvpdnTunnelBytesOut,
       "cvpdnTunnelPacketsIn": cvpdnTunnelPacketsIn,
       "cvpdnTunnelBytesIn": cvpdnTunnelBytesIn,
       "cvpdnTunnelBytesIn64": cvpdnTunnelBytesIn64,
       "cvpdnTunnelBytesOut64": cvpdnTunnelBytesOut64,
       "cvpdnSessionExtInfo": cvpdnSessionExtInfo,
       "cvpdnSessionExtTable": cvpdnSessionExtTable,
       "cvpdnSessionExtEntry": cvpdnSessionExtEntry,
       "cvpdnSessionRemoteId": cvpdnSessionRemoteId,
       "cvpdnSessionInterfaceName": cvpdnSessionInterfaceName,
       "cvpdnSessionLastChange": cvpdnSessionLastChange,
       "cvpdnSessionOutOfOrderPackets": cvpdnSessionOutOfOrderPackets,
       "cvpdnSessionSequencing": cvpdnSessionSequencing,
       "cvpdnSessionSendSequence": cvpdnSessionSendSequence,
       "cvpdnSessionRecvSequence": cvpdnSessionRecvSequence,
       "cvpdnSessionRemoteSendSequence": cvpdnSessionRemoteSendSequence,
       "cvpdnSessionRemoteRecvSequence": cvpdnSessionRemoteRecvSequence,
       "cvpdnSessionSentZLB": cvpdnSessionSentZLB,
       "cvpdnSessionRecvZLB": cvpdnSessionRecvZLB,
       "cvpdnSessionSentRBits": cvpdnSessionSentRBits,
       "cvpdnSessionRecvRBits": cvpdnSessionRecvRBits,
       "cvpdnSessionLocalWindowSize": cvpdnSessionLocalWindowSize,
       "cvpdnSessionRemoteWindowSize": cvpdnSessionRemoteWindowSize,
       "cvpdnSessionCurrentWindowSize": cvpdnSessionCurrentWindowSize,
       "cvpdnSessionMinimumWindowSize": cvpdnSessionMinimumWindowSize,
       "cvpdnSessionATOTimeouts": cvpdnSessionATOTimeouts,
       "cvpdnSessionOutGoingQueueSize": cvpdnSessionOutGoingQueueSize,
       "cvpdnSessionCalculationType": cvpdnSessionCalculationType,
       "cvpdnSessionAdaptiveTimeOut": cvpdnSessionAdaptiveTimeOut,
       "cvpdnSessionRoundTripTime": cvpdnSessionRoundTripTime,
       "cvpdnSessionPktProcessingDelay": cvpdnSessionPktProcessingDelay,
       "cvpdnSessionZLBTime": cvpdnSessionZLBTime,
       "ciscoVpdnMgtExtMIBNotificationPrefix": ciscoVpdnMgtExtMIBNotificationPrefix,
       "ciscoVpdnMgmtExtMIBConformance": ciscoVpdnMgmtExtMIBConformance,
       "ciscoVpdnMgmtExtMIBCompliances": ciscoVpdnMgmtExtMIBCompliances,
       "ciscoVpdnMgmtExtMIBBasicCompliance": ciscoVpdnMgmtExtMIBBasicCompliance,
       "ciscoVpdnMgmtExtMIBBasicComplianceV2": ciscoVpdnMgmtExtMIBBasicComplianceV2,
       "ciscoVpdnMgmtExtMIBGroups": ciscoVpdnMgmtExtMIBGroups,
       "cvpdnTunnelExtGroup": cvpdnTunnelExtGroup,
       "cvpdnSessionExtGroup": cvpdnSessionExtGroup,
       "cvpdnTunnelExtGroupV2": cvpdnTunnelExtGroupV2}
)
