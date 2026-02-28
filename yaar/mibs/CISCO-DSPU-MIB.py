# SNMP MIB module (CISCO-DSPU-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DSPU-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:52 2026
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
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoDspuMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 24)
)
if mibBuilder.loadTexts:
    ciscoDspuMIB.setRevisions(
        ("1995-12-18 00:00",
         "1995-08-15 00:00",
         "1995-01-25 00:00")
    )
if mibBuilder.loadTexts:
    ciscoDspuMIB.setLastUpdated("9508150000Z")
if mibBuilder.loadTexts:
    ciscoDspuMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDspuMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoDspuMIB.setDescription("Used to define and manage DSPU objects.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_DspuObjects_ObjectIdentity = ObjectIdentity
dspuObjects = _DspuObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1)
)
_DspuNode_ObjectIdentity = ObjectIdentity
dspuNode = _DspuNode_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 1)
)


class _DspuNodeRsrb_Type(TruthValue):
    """Custom type dspuNodeRsrb based on TruthValue"""
    defaultValue = 2


_DspuNodeRsrb_Type.__name__ = "TruthValue"
_DspuNodeRsrb_Object = MibScalar
dspuNodeRsrb = _DspuNodeRsrb_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 1, 1),
    _DspuNodeRsrb_Type()
)
dspuNodeRsrb.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dspuNodeRsrb.setStatus("current")
if mibBuilder.loadTexts:
    dspuNodeRsrb.setDescription("RSRB feature enabled/disabled for the DSPU node. TRUE -> RSRB feature enabled FALSE -> RSRB feature disabled If the RSRB feature is enabled, the following object values must be valid (i.e. non-zero): - dspuNodeRsrbLocalVirtualRing - dspuNodeRsrbBridgeNumber - dspuNodeRsrbTargetVirtualRing - dspuNodeRsrbVirtualMacAddress")


class _DspuNodeRsrbLocalVirtualRing_Type(Integer32):
    """Custom type dspuNodeRsrbLocalVirtualRing based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4096),
    )


_DspuNodeRsrbLocalVirtualRing_Type.__name__ = "Integer32"
_DspuNodeRsrbLocalVirtualRing_Object = MibScalar
dspuNodeRsrbLocalVirtualRing = _DspuNodeRsrbLocalVirtualRing_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 1, 2),
    _DspuNodeRsrbLocalVirtualRing_Type()
)
dspuNodeRsrbLocalVirtualRing.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dspuNodeRsrbLocalVirtualRing.setStatus("current")
if mibBuilder.loadTexts:
    dspuNodeRsrbLocalVirtualRing.setDescription("Local virtual ring number used by the DSPU node. LocalVirtualRing is zero if RSRB is not enabled.")


class _DspuNodeRsrbBridgeNumber_Type(Integer32):
    """Custom type dspuNodeRsrbBridgeNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_DspuNodeRsrbBridgeNumber_Type.__name__ = "Integer32"
_DspuNodeRsrbBridgeNumber_Object = MibScalar
dspuNodeRsrbBridgeNumber = _DspuNodeRsrbBridgeNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 1, 3),
    _DspuNodeRsrbBridgeNumber_Type()
)
dspuNodeRsrbBridgeNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dspuNodeRsrbBridgeNumber.setStatus("current")
if mibBuilder.loadTexts:
    dspuNodeRsrbBridgeNumber.setDescription("Bridge number connecting the DSPU LocalVirtualRing with the RSRB TargetVirtualRing. Currently, the only valid BridgeNumber supported is 1. BridgeNumber must be one if RSRB is enabled. BridgeNumber is zero if RSRB is not enabled.")


class _DspuNodeRsrbTargetVirtualRing_Type(Integer32):
    """Custom type dspuNodeRsrbTargetVirtualRing based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4096),
    )


_DspuNodeRsrbTargetVirtualRing_Type.__name__ = "Integer32"
_DspuNodeRsrbTargetVirtualRing_Object = MibScalar
dspuNodeRsrbTargetVirtualRing = _DspuNodeRsrbTargetVirtualRing_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 1, 4),
    _DspuNodeRsrbTargetVirtualRing_Type()
)
dspuNodeRsrbTargetVirtualRing.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dspuNodeRsrbTargetVirtualRing.setStatus("current")
if mibBuilder.loadTexts:
    dspuNodeRsrbTargetVirtualRing.setDescription("Target virtual ring number used for RSRB. TargetVirtualRing is zero if RSRB is not enabled.")
_DspuNodeRsrbVirtualMacAddress_Type = MacAddress
_DspuNodeRsrbVirtualMacAddress_Object = MibScalar
dspuNodeRsrbVirtualMacAddress = _DspuNodeRsrbVirtualMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 1, 5),
    _DspuNodeRsrbVirtualMacAddress_Type()
)
dspuNodeRsrbVirtualMacAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dspuNodeRsrbVirtualMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    dspuNodeRsrbVirtualMacAddress.setDescription("Virtual MAC address of the the DSPU node. VirtualMacAddress is zero if RSRB is not enabled.")


class _DspuNodeDefaultPu_Type(TruthValue):
    """Custom type dspuNodeDefaultPu based on TruthValue"""
    defaultValue = 2


_DspuNodeDefaultPu_Type.__name__ = "TruthValue"
_DspuNodeDefaultPu_Object = MibScalar
dspuNodeDefaultPu = _DspuNodeDefaultPu_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 1, 6),
    _DspuNodeDefaultPu_Type()
)
dspuNodeDefaultPu.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dspuNodeDefaultPu.setStatus("current")
if mibBuilder.loadTexts:
    dspuNodeDefaultPu.setDescription("Default-PU feature enabled/disabled for the DSPU node. TRUE -> Default-PU feature enabled FALSE -> Default-PU feature disabled")


class _DspuNodeDefaultPuWindowSize_Type(Integer32):
    """Custom type dspuNodeDefaultPuWindowSize based on Integer32"""
    defaultValue = 7

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 127),
    )


_DspuNodeDefaultPuWindowSize_Type.__name__ = "Integer32"
_DspuNodeDefaultPuWindowSize_Object = MibScalar
dspuNodeDefaultPuWindowSize = _DspuNodeDefaultPuWindowSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 1, 7),
    _DspuNodeDefaultPuWindowSize_Type()
)
dspuNodeDefaultPuWindowSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dspuNodeDefaultPuWindowSize.setStatus("current")
if mibBuilder.loadTexts:
    dspuNodeDefaultPuWindowSize.setDescription("Send/receive window size to be used across the link between the default-PU and a remote PU.")


class _DspuNodeDefaultPuMaxIframe_Type(Integer32):
    """Custom type dspuNodeDefaultPuMaxIframe based on Integer32"""
    defaultValue = 1472

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(64, 18432),
    )


_DspuNodeDefaultPuMaxIframe_Type.__name__ = "Integer32"
_DspuNodeDefaultPuMaxIframe_Object = MibScalar
dspuNodeDefaultPuMaxIframe = _DspuNodeDefaultPuMaxIframe_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 1, 8),
    _DspuNodeDefaultPuMaxIframe_Type()
)
dspuNodeDefaultPuMaxIframe.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dspuNodeDefaultPuMaxIframe.setStatus("current")
if mibBuilder.loadTexts:
    dspuNodeDefaultPuMaxIframe.setDescription("Maximum size of an I-frame that can be transmitted/received across the link between the default-PU and a remote PU.")


class _DspuNodeActivationWindow_Type(Integer32):
    """Custom type dspuNodeActivationWindow based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_DspuNodeActivationWindow_Type.__name__ = "Integer32"
_DspuNodeActivationWindow_Object = MibScalar
dspuNodeActivationWindow = _DspuNodeActivationWindow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 1, 9),
    _DspuNodeActivationWindow_Type()
)
dspuNodeActivationWindow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dspuNodeActivationWindow.setStatus("current")
if mibBuilder.loadTexts:
    dspuNodeActivationWindow.setDescription("Activation pacing window used by the DSPU node to limit the number of activation RUs sent for a given SAP before waiting for responses from the remote.")
_DspuNodeLastConfigChgTime_Type = TimeStamp
_DspuNodeLastConfigChgTime_Object = MibScalar
dspuNodeLastConfigChgTime = _DspuNodeLastConfigChgTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 1, 10),
    _DspuNodeLastConfigChgTime_Type()
)
dspuNodeLastConfigChgTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuNodeLastConfigChgTime.setStatus("current")
if mibBuilder.loadTexts:
    dspuNodeLastConfigChgTime.setDescription("Timestamp of last change to DSPU configuration parameters. LastConfigChgTime reflects any change in DSPU configuration.")
_DspuPoolClass_ObjectIdentity = ObjectIdentity
dspuPoolClass = _DspuPoolClass_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 2)
)
_DspuPoolClassTable_Object = MibTable
dspuPoolClassTable = _DspuPoolClassTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 2, 1)
)
if mibBuilder.loadTexts:
    dspuPoolClassTable.setStatus("current")
if mibBuilder.loadTexts:
    dspuPoolClassTable.setDescription("Table listing defined pool classes for the DSPU node. A pool class is defined at the DSPU node as a pool of upstream LUs that may be shared among downstream PUs. Each entry in the table represents a separate pool class definition. Entries in the table may not be created/deleted; however, values in existing entries may be modified. Pool classes are created when an existing LU is defined as a member of the pool class.")
_DspuPoolClassEntry_Object = MibTableRow
dspuPoolClassEntry = _DspuPoolClassEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 2, 1, 1)
)
dspuPoolClassEntry.setIndexNames(
    (0, "CISCO-DSPU-MIB", "dspuPoolClassIndex"),
)
if mibBuilder.loadTexts:
    dspuPoolClassEntry.setStatus("current")
if mibBuilder.loadTexts:
    dspuPoolClassEntry.setDescription("Each entry represents a defined pool class.")


class _DspuPoolClassIndex_Type(Integer32):
    """Custom type dspuPoolClassIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_DspuPoolClassIndex_Type.__name__ = "Integer32"
_DspuPoolClassIndex_Object = MibTableColumn
dspuPoolClassIndex = _DspuPoolClassIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 2, 1, 1, 1),
    _DspuPoolClassIndex_Type()
)
dspuPoolClassIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dspuPoolClassIndex.setStatus("current")
if mibBuilder.loadTexts:
    dspuPoolClassIndex.setDescription("Index of a pool class entry in the dspuPoolClassTable.")


class _DspuPoolClassName_Type(DisplayString):
    """Custom type dspuPoolClassName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 10),
    )


_DspuPoolClassName_Type.__name__ = "DisplayString"
_DspuPoolClassName_Object = MibTableColumn
dspuPoolClassName = _DspuPoolClassName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 2, 1, 1, 2),
    _DspuPoolClassName_Type()
)
dspuPoolClassName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dspuPoolClassName.setStatus("current")
if mibBuilder.loadTexts:
    dspuPoolClassName.setDescription("Name identifier of the pool class.")


class _DspuPoolClassInactivityTimeout_Type(Integer32):
    """Custom type dspuPoolClassInactivityTimeout based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DspuPoolClassInactivityTimeout_Type.__name__ = "Integer32"
_DspuPoolClassInactivityTimeout_Object = MibTableColumn
dspuPoolClassInactivityTimeout = _DspuPoolClassInactivityTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 2, 1, 1, 3),
    _DspuPoolClassInactivityTimeout_Type()
)
dspuPoolClassInactivityTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dspuPoolClassInactivityTimeout.setStatus("current")
if mibBuilder.loadTexts:
    dspuPoolClassInactivityTimeout.setDescription("Value (in minutes) of the inactivity timeout that will be applied to active LU sessions assigned from the pool class. The inactivity timeout feature for pooled LUs is disabled if the InactivityTimeout value is zero.")
_DspuPoolClassOperUpStreamLuDefs_Type = Integer32
_DspuPoolClassOperUpStreamLuDefs_Object = MibTableColumn
dspuPoolClassOperUpStreamLuDefs = _DspuPoolClassOperUpStreamLuDefs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 2, 1, 1, 4),
    _DspuPoolClassOperUpStreamLuDefs_Type()
)
dspuPoolClassOperUpStreamLuDefs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPoolClassOperUpStreamLuDefs.setStatus("current")
if mibBuilder.loadTexts:
    dspuPoolClassOperUpStreamLuDefs.setDescription("Number of upstream LUs defined in the pool class.")
_DspuPoolClassOperDnStreamLuDefs_Type = Integer32
_DspuPoolClassOperDnStreamLuDefs_Object = MibTableColumn
dspuPoolClassOperDnStreamLuDefs = _DspuPoolClassOperDnStreamLuDefs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 2, 1, 1, 5),
    _DspuPoolClassOperDnStreamLuDefs_Type()
)
dspuPoolClassOperDnStreamLuDefs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPoolClassOperDnStreamLuDefs.setStatus("current")
if mibBuilder.loadTexts:
    dspuPoolClassOperDnStreamLuDefs.setDescription("Number of downstream LUs defined in the pool class.")
_DspuPooledLu_ObjectIdentity = ObjectIdentity
dspuPooledLu = _DspuPooledLu_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 3)
)
_DspuPooledLuTable_Object = MibTable
dspuPooledLuTable = _DspuPooledLuTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 3, 1)
)
if mibBuilder.loadTexts:
    dspuPooledLuTable.setStatus("current")
if mibBuilder.loadTexts:
    dspuPooledLuTable.setDescription("Table listing all LUs defined in a specified pool class. The entries in the table provide information such that the downstream LUs in the pool can be correlated with the upstream LUs to which they may be assigned and vice versa. If all upstream LUs have been assigned, downstream LUs may be waiting for assignment. If there are no downstream LUs waiting for assignment, upstream LUs may be unassigned.")
_DspuPooledLuEntry_Object = MibTableRow
dspuPooledLuEntry = _DspuPooledLuEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 3, 1, 1)
)
dspuPooledLuEntry.setIndexNames(
    (0, "CISCO-DSPU-MIB", "dspuPoolClassIndex"),
    (0, "CISCO-DSPU-MIB", "dspuPuOperIndex"),
    (0, "CISCO-DSPU-MIB", "dspuLuOperLuLocalAddress"),
)
if mibBuilder.loadTexts:
    dspuPooledLuEntry.setStatus("current")
if mibBuilder.loadTexts:
    dspuPooledLuEntry.setDescription("Each entry represents an LU that is defined as a member of the specified pool class.")
_DspuPooledLuPeerPuIndex_Type = Integer32
_DspuPooledLuPeerPuIndex_Object = MibTableColumn
dspuPooledLuPeerPuIndex = _DspuPooledLuPeerPuIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 3, 1, 1, 1),
    _DspuPooledLuPeerPuIndex_Type()
)
dspuPooledLuPeerPuIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPooledLuPeerPuIndex.setStatus("current")
if mibBuilder.loadTexts:
    dspuPooledLuPeerPuIndex.setDescription("Index (dspuPuOperIndex) of the peer PU that owns the peer LU. PeerPuIndex is zero if peer LU has not been assigned.")


class _DspuPooledLuPeerLuLocalAddress_Type(Integer32):
    """Custom type dspuPooledLuPeerLuLocalAddress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 254),
    )


_DspuPooledLuPeerLuLocalAddress_Type.__name__ = "Integer32"
_DspuPooledLuPeerLuLocalAddress_Object = MibTableColumn
dspuPooledLuPeerLuLocalAddress = _DspuPooledLuPeerLuLocalAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 3, 1, 1, 2),
    _DspuPooledLuPeerLuLocalAddress_Type()
)
dspuPooledLuPeerLuLocalAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPooledLuPeerLuLocalAddress.setStatus("current")
if mibBuilder.loadTexts:
    dspuPooledLuPeerLuLocalAddress.setDescription("NAU address (dspuLuOperLuLocalAddress) of the peer LU. PeerLuLocalAddress is zero if peer LU has not been assigned.")
_DspuPu_ObjectIdentity = ObjectIdentity
dspuPu = _DspuPu_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4)
)
_DspuPuAdminTable_Object = MibTable
dspuPuAdminTable = _DspuPuAdminTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1)
)
if mibBuilder.loadTexts:
    dspuPuAdminTable.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminTable.setDescription("Table listing all defined upstream/downstream PUs that are owned by the DSPU node. NOTE: The dspuPuAdminTable does not include default downstream PUs that may be dynamically created.")
_DspuPuAdminEntry_Object = MibTableRow
dspuPuAdminEntry = _DspuPuAdminEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1)
)
dspuPuAdminEntry.setIndexNames(
    (0, "CISCO-DSPU-MIB", "dspuPuAdminIndex"),
)
if mibBuilder.loadTexts:
    dspuPuAdminEntry.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminEntry.setDescription("Each entry represents a defined upstream/downstream PU.")


class _DspuPuAdminIndex_Type(Integer32):
    """Custom type dspuPuAdminIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_DspuPuAdminIndex_Type.__name__ = "Integer32"
_DspuPuAdminIndex_Object = MibTableColumn
dspuPuAdminIndex = _DspuPuAdminIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 1),
    _DspuPuAdminIndex_Type()
)
dspuPuAdminIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dspuPuAdminIndex.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminIndex.setDescription("Index of the PU entry in the dspuPuAdminTable.")


class _DspuPuAdminName_Type(DisplayString):
    """Custom type dspuPuAdminName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 8),
    )


_DspuPuAdminName_Type.__name__ = "DisplayString"
_DspuPuAdminName_Object = MibTableColumn
dspuPuAdminName = _DspuPuAdminName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 2),
    _DspuPuAdminName_Type()
)
dspuPuAdminName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuPuAdminName.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminName.setDescription("Name of the PU.")


class _DspuPuAdminType_Type(Integer32):
    """Custom type dspuPuAdminType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("upstreamPu", 1),
          ("dnstreamPu", 2))
    )


_DspuPuAdminType_Type.__name__ = "Integer32"
_DspuPuAdminType_Object = MibTableColumn
dspuPuAdminType = _DspuPuAdminType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 3),
    _DspuPuAdminType_Type()
)
dspuPuAdminType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuPuAdminType.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminType.setDescription("PU Type is either upstream or downstream.")
_DspuPuAdminRemoteMacAddress_Type = MacAddress
_DspuPuAdminRemoteMacAddress_Object = MibTableColumn
dspuPuAdminRemoteMacAddress = _DspuPuAdminRemoteMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 4),
    _DspuPuAdminRemoteMacAddress_Type()
)
dspuPuAdminRemoteMacAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuPuAdminRemoteMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminRemoteMacAddress.setDescription("MAC address of the remote PU.")


class _DspuPuAdminRemoteSapAddress_Type(Integer32):
    """Custom type dspuPuAdminRemoteSapAddress based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 254),
    )


_DspuPuAdminRemoteSapAddress_Type.__name__ = "Integer32"
_DspuPuAdminRemoteSapAddress_Object = MibTableColumn
dspuPuAdminRemoteSapAddress = _DspuPuAdminRemoteSapAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 5),
    _DspuPuAdminRemoteSapAddress_Type()
)
dspuPuAdminRemoteSapAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuPuAdminRemoteSapAddress.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminRemoteSapAddress.setDescription("SAP address of the remote PU.")


class _DspuPuAdminLocalSapAddress_Type(Integer32):
    """Custom type dspuPuAdminLocalSapAddress based on Integer32"""
    defaultValue = 8

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 254),
    )


_DspuPuAdminLocalSapAddress_Type.__name__ = "Integer32"
_DspuPuAdminLocalSapAddress_Object = MibTableColumn
dspuPuAdminLocalSapAddress = _DspuPuAdminLocalSapAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 6),
    _DspuPuAdminLocalSapAddress_Type()
)
dspuPuAdminLocalSapAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuPuAdminLocalSapAddress.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminLocalSapAddress.setDescription("SAP address of the local PU.")
_DspuPuAdminXid_Type = Integer32
_DspuPuAdminXid_Object = MibTableColumn
dspuPuAdminXid = _DspuPuAdminXid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 7),
    _DspuPuAdminXid_Type()
)
dspuPuAdminXid.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuPuAdminXid.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminXid.setDescription("Upstream PU : XID that will be sent to the remote PU. Dnstream PU : XID that must be received from the remote PU.")


class _DspuPuAdminXidFmt_Type(Integer32):
    """Custom type dspuPuAdminXidFmt based on Integer32"""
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
        *(("formatUnknown", 1),
          ("format0", 2),
          ("format3", 3))
    )


_DspuPuAdminXidFmt_Type.__name__ = "Integer32"
_DspuPuAdminXidFmt_Object = MibTableColumn
dspuPuAdminXidFmt = _DspuPuAdminXidFmt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 8),
    _DspuPuAdminXidFmt_Type()
)
dspuPuAdminXidFmt.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuPuAdminXidFmt.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminXidFmt.setDescription("Type of XID format used during activation of the link between this dspuNode and the remote PU.")


class _DspuPuAdminWindowSize_Type(Integer32):
    """Custom type dspuPuAdminWindowSize based on Integer32"""
    defaultValue = 7

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 127),
    )


_DspuPuAdminWindowSize_Type.__name__ = "Integer32"
_DspuPuAdminWindowSize_Object = MibTableColumn
dspuPuAdminWindowSize = _DspuPuAdminWindowSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 9),
    _DspuPuAdminWindowSize_Type()
)
dspuPuAdminWindowSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuPuAdminWindowSize.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminWindowSize.setDescription("Send/Receive window size to be used across the link between this dspuNode and the remote PU.")


class _DspuPuAdminMaxIframe_Type(Integer32):
    """Custom type dspuPuAdminMaxIframe based on Integer32"""
    defaultValue = 1472

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(64, 18432),
    )


_DspuPuAdminMaxIframe_Type.__name__ = "Integer32"
_DspuPuAdminMaxIframe_Object = MibTableColumn
dspuPuAdminMaxIframe = _DspuPuAdminMaxIframe_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 10),
    _DspuPuAdminMaxIframe_Type()
)
dspuPuAdminMaxIframe.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuPuAdminMaxIframe.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminMaxIframe.setDescription("Maximum size of an I-frame that can be transmitted/received across the link between this dspuNode and the remote PU.")


class _DspuPuAdminLinkRetryCount_Type(Integer32):
    """Custom type dspuPuAdminLinkRetryCount based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DspuPuAdminLinkRetryCount_Type.__name__ = "Integer32"
_DspuPuAdminLinkRetryCount_Object = MibTableColumn
dspuPuAdminLinkRetryCount = _DspuPuAdminLinkRetryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 11),
    _DspuPuAdminLinkRetryCount_Type()
)
dspuPuAdminLinkRetryCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuPuAdminLinkRetryCount.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminLinkRetryCount.setDescription("Number of times that the DSPU node will attempt to activate the link between the dspuNode and the remote PU.")


class _DspuPuAdminLinkRetryTimeout_Type(Integer32):
    """Custom type dspuPuAdminLinkRetryTimeout based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 600),
    )


_DspuPuAdminLinkRetryTimeout_Type.__name__ = "Integer32"
_DspuPuAdminLinkRetryTimeout_Object = MibTableColumn
dspuPuAdminLinkRetryTimeout = _DspuPuAdminLinkRetryTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 12),
    _DspuPuAdminLinkRetryTimeout_Type()
)
dspuPuAdminLinkRetryTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuPuAdminLinkRetryTimeout.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminLinkRetryTimeout.setDescription("Value (in seconds) for the delay between link activation attempts between the dspuNode and the remote PU.")


class _DspuPuAdminStartPu_Type(TruthValue):
    """Custom type dspuPuAdminStartPu based on TruthValue"""
    defaultValue = 2


_DspuPuAdminStartPu_Type.__name__ = "TruthValue"
_DspuPuAdminStartPu_Object = MibTableColumn
dspuPuAdminStartPu = _DspuPuAdminStartPu_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 13),
    _DspuPuAdminStartPu_Type()
)
dspuPuAdminStartPu.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuPuAdminStartPu.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminStartPu.setDescription("Attempt link activation with the remote PU. TRUE -> Attempt link activation with remote PU. FALSE -> Do not attempt link activation with remote PU.")


class _DspuPuAdminDlcType_Type(Integer32):
    """Custom type dspuPuAdminDlcType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              5,
              6,
              8,
              9,
              10,
              11)
        )
    )
    namedValues = NamedValues(
        *(("undefined", 1),
          ("sdlc", 2),
          ("ethernet", 5),
          ("tokenRing", 6),
          ("rsrb", 8),
          ("framerelay", 9),
          ("fddi", 10),
          ("qllc", 11))
    )


_DspuPuAdminDlcType_Type.__name__ = "Integer32"
_DspuPuAdminDlcType_Object = MibTableColumn
dspuPuAdminDlcType = _DspuPuAdminDlcType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 14),
    _DspuPuAdminDlcType_Type()
)
dspuPuAdminDlcType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuPuAdminDlcType.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminDlcType.setDescription("DLC type used by the dspuNode for link activation with the remote PU.")


class _DspuPuAdminDlcUnit_Type(Integer32):
    """Custom type dspuPuAdminDlcUnit based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DspuPuAdminDlcUnit_Type.__name__ = "Integer32"
_DspuPuAdminDlcUnit_Object = MibTableColumn
dspuPuAdminDlcUnit = _DspuPuAdminDlcUnit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 15),
    _DspuPuAdminDlcUnit_Type()
)
dspuPuAdminDlcUnit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuPuAdminDlcUnit.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminDlcUnit.setDescription("DLC unit used by the dspuNode for link activation with the remote PU.")


class _DspuPuAdminDlcPort_Type(Integer32):
    """Custom type dspuPuAdminDlcPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DspuPuAdminDlcPort_Type.__name__ = "Integer32"
_DspuPuAdminDlcPort_Object = MibTableColumn
dspuPuAdminDlcPort = _DspuPuAdminDlcPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 16),
    _DspuPuAdminDlcPort_Type()
)
dspuPuAdminDlcPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuPuAdminDlcPort.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminDlcPort.setDescription("DLC port used by the dspuNode for link activation with the remote PU.")


class _DspuPuAdminFocalPoint_Type(TruthValue):
    """Custom type dspuPuAdminFocalPoint based on TruthValue"""
    defaultValue = 2


_DspuPuAdminFocalPoint_Type.__name__ = "TruthValue"
_DspuPuAdminFocalPoint_Object = MibTableColumn
dspuPuAdminFocalPoint = _DspuPuAdminFocalPoint_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 17),
    _DspuPuAdminFocalPoint_Type()
)
dspuPuAdminFocalPoint.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuPuAdminFocalPoint.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminFocalPoint.setDescription("PU serves as a focal point for alert forwarding. TRUE -> PU serves as focal point FALSE -> PU does not serve as focal point Only an upstream PU may be defined as a focal point. Downstream PUs can never be defined as a focal point; FocalPoint is always FALSE for downstream PUs. The DSPU node may define only one upstream PU as a focal point PU.")
_DspuPuAdminRowStatus_Type = RowStatus
_DspuPuAdminRowStatus_Object = MibTableColumn
dspuPuAdminRowStatus = _DspuPuAdminRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 18),
    _DspuPuAdminRowStatus_Type()
)
dspuPuAdminRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuPuAdminRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminRowStatus.setDescription("Used by a Management Station to create or delete the row entry in the dspuPuAdminTable following the RowStatus textual convention. Upon successful creation of the row, an Agent automatically creates a corresponding entry in the dspuPuOperTable. The Management Station can set the value to 'destroy (6)' and the Agent will then delete the rows corresponding to this PU from the dspuPuAdminTable and dspuPuOperTable.")


class _DspuPuAdminRemoteAddress_Type(DisplayString):
    """Custom type dspuPuAdminRemoteAddress based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_DspuPuAdminRemoteAddress_Type.__name__ = "DisplayString"
_DspuPuAdminRemoteAddress_Object = MibTableColumn
dspuPuAdminRemoteAddress = _DspuPuAdminRemoteAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 1, 1, 19),
    _DspuPuAdminRemoteAddress_Type()
)
dspuPuAdminRemoteAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuPuAdminRemoteAddress.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuAdminRemoteAddress.setDescription("Poll address, DLCI, or subscriber address associated with the remote PU.")
_DspuPuOperTable_Object = MibTable
dspuPuOperTable = _DspuPuOperTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2)
)
if mibBuilder.loadTexts:
    dspuPuOperTable.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperTable.setDescription("Table listing all active upstream/downstream PUs that are owned by the DSPU node (including default PUs). NOTE: In addition to the explicitly defined PUs from the dspuPuAdminTable, the dspuPuOperTable also includes default downstream PUs that may be dynamically created.")
_DspuPuOperEntry_Object = MibTableRow
dspuPuOperEntry = _DspuPuOperEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1)
)
dspuPuOperEntry.setIndexNames(
    (0, "CISCO-DSPU-MIB", "dspuPuOperIndex"),
)
if mibBuilder.loadTexts:
    dspuPuOperEntry.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperEntry.setDescription("Each entry represents an active upstream/downstream PU.")


class _DspuPuOperIndex_Type(Integer32):
    """Custom type dspuPuOperIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_DspuPuOperIndex_Type.__name__ = "Integer32"
_DspuPuOperIndex_Object = MibTableColumn
dspuPuOperIndex = _DspuPuOperIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 1),
    _DspuPuOperIndex_Type()
)
dspuPuOperIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dspuPuOperIndex.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperIndex.setDescription("Index of the PU entry in dspuPuOperTable.")


class _DspuPuOperName_Type(DisplayString):
    """Custom type dspuPuOperName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 8),
    )


_DspuPuOperName_Type.__name__ = "DisplayString"
_DspuPuOperName_Object = MibTableColumn
dspuPuOperName = _DspuPuOperName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 2),
    _DspuPuOperName_Type()
)
dspuPuOperName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperName.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperName.setDescription("Name of the PU.")


class _DspuPuOperType_Type(Integer32):
    """Custom type dspuPuOperType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("upstreamPu", 1),
          ("dnstreamPu", 2))
    )


_DspuPuOperType_Type.__name__ = "Integer32"
_DspuPuOperType_Object = MibTableColumn
dspuPuOperType = _DspuPuOperType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 3),
    _DspuPuOperType_Type()
)
dspuPuOperType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperType.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperType.setDescription("PU type is either upstream or downstream.")
_DspuPuOperRemoteMacAddress_Type = MacAddress
_DspuPuOperRemoteMacAddress_Object = MibTableColumn
dspuPuOperRemoteMacAddress = _DspuPuOperRemoteMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 4),
    _DspuPuOperRemoteMacAddress_Type()
)
dspuPuOperRemoteMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperRemoteMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperRemoteMacAddress.setDescription("MAC address of the remote PU.")


class _DspuPuOperRemoteSapAddress_Type(Integer32):
    """Custom type dspuPuOperRemoteSapAddress based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 254),
    )


_DspuPuOperRemoteSapAddress_Type.__name__ = "Integer32"
_DspuPuOperRemoteSapAddress_Object = MibTableColumn
dspuPuOperRemoteSapAddress = _DspuPuOperRemoteSapAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 5),
    _DspuPuOperRemoteSapAddress_Type()
)
dspuPuOperRemoteSapAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperRemoteSapAddress.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperRemoteSapAddress.setDescription("SAP address of the remote PU.")


class _DspuPuOperLocalSapAddress_Type(Integer32):
    """Custom type dspuPuOperLocalSapAddress based on Integer32"""
    defaultValue = 8

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 254),
    )


_DspuPuOperLocalSapAddress_Type.__name__ = "Integer32"
_DspuPuOperLocalSapAddress_Object = MibTableColumn
dspuPuOperLocalSapAddress = _DspuPuOperLocalSapAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 6),
    _DspuPuOperLocalSapAddress_Type()
)
dspuPuOperLocalSapAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperLocalSapAddress.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperLocalSapAddress.setDescription("SAP address of the local PU.")
_DspuPuOperXid_Type = Integer32
_DspuPuOperXid_Object = MibTableColumn
dspuPuOperXid = _DspuPuOperXid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 7),
    _DspuPuOperXid_Type()
)
dspuPuOperXid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperXid.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperXid.setDescription("Upstream PU : XID that was sent to the remote PU. Dnstream PU : XID that was received from the remote PU.")


class _DspuPuOperXidFmt_Type(Integer32):
    """Custom type dspuPuOperXidFmt based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("formatUnknown", 1),
          ("format0", 2),
          ("format3", 3))
    )


_DspuPuOperXidFmt_Type.__name__ = "Integer32"
_DspuPuOperXidFmt_Object = MibTableColumn
dspuPuOperXidFmt = _DspuPuOperXidFmt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 8),
    _DspuPuOperXidFmt_Type()
)
dspuPuOperXidFmt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperXidFmt.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperXidFmt.setDescription("Type of XID format used during activation of the link between this dspuNode and the remote PU.")


class _DspuPuOperWindowSize_Type(Integer32):
    """Custom type dspuPuOperWindowSize based on Integer32"""
    defaultValue = 7

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 127),
    )


_DspuPuOperWindowSize_Type.__name__ = "Integer32"
_DspuPuOperWindowSize_Object = MibTableColumn
dspuPuOperWindowSize = _DspuPuOperWindowSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 9),
    _DspuPuOperWindowSize_Type()
)
dspuPuOperWindowSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperWindowSize.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperWindowSize.setDescription("Send/Receive window size to be used across the link between this dspuNode and the remote PU.")


class _DspuPuOperMaxIframe_Type(Integer32):
    """Custom type dspuPuOperMaxIframe based on Integer32"""
    defaultValue = 1472

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(64, 18432),
    )


_DspuPuOperMaxIframe_Type.__name__ = "Integer32"
_DspuPuOperMaxIframe_Object = MibTableColumn
dspuPuOperMaxIframe = _DspuPuOperMaxIframe_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 10),
    _DspuPuOperMaxIframe_Type()
)
dspuPuOperMaxIframe.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperMaxIframe.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperMaxIframe.setDescription("Maximum size of an I-frame that can be transmitted/received across the link between this dspuNode and the remote PU.")


class _DspuPuOperLinkRetryCount_Type(Integer32):
    """Custom type dspuPuOperLinkRetryCount based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DspuPuOperLinkRetryCount_Type.__name__ = "Integer32"
_DspuPuOperLinkRetryCount_Object = MibTableColumn
dspuPuOperLinkRetryCount = _DspuPuOperLinkRetryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 11),
    _DspuPuOperLinkRetryCount_Type()
)
dspuPuOperLinkRetryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperLinkRetryCount.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperLinkRetryCount.setDescription("Number of times that the DSPU node will attempt to activate the link between the dspuNode and the remote PU.")


class _DspuPuOperLinkRetryTimeout_Type(Integer32):
    """Custom type dspuPuOperLinkRetryTimeout based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 600),
    )


_DspuPuOperLinkRetryTimeout_Type.__name__ = "Integer32"
_DspuPuOperLinkRetryTimeout_Object = MibTableColumn
dspuPuOperLinkRetryTimeout = _DspuPuOperLinkRetryTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 12),
    _DspuPuOperLinkRetryTimeout_Type()
)
dspuPuOperLinkRetryTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperLinkRetryTimeout.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperLinkRetryTimeout.setDescription("Value (in seconds) for the delay between link activation attempts between the dspuNode and the remote PU.")


class _DspuPuOperStartPu_Type(TruthValue):
    """Custom type dspuPuOperStartPu based on TruthValue"""
    defaultValue = 2


_DspuPuOperStartPu_Type.__name__ = "TruthValue"
_DspuPuOperStartPu_Object = MibTableColumn
dspuPuOperStartPu = _DspuPuOperStartPu_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 13),
    _DspuPuOperStartPu_Type()
)
dspuPuOperStartPu.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperStartPu.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperStartPu.setDescription("Attempt link activation with the remote PU. TRUE -> Attempt link activation with remote PU. FALSE -> Do not attempt link activation with remote PU.")


class _DspuPuOperDlcType_Type(Integer32):
    """Custom type dspuPuOperDlcType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              5,
              6,
              8,
              9,
              10,
              11)
        )
    )
    namedValues = NamedValues(
        *(("undefined", 1),
          ("sdlc", 2),
          ("ethernet", 5),
          ("tokenRing", 6),
          ("rsrb", 8),
          ("framerelay", 9),
          ("fddi", 10),
          ("qllc", 11))
    )


_DspuPuOperDlcType_Type.__name__ = "Integer32"
_DspuPuOperDlcType_Object = MibTableColumn
dspuPuOperDlcType = _DspuPuOperDlcType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 14),
    _DspuPuOperDlcType_Type()
)
dspuPuOperDlcType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperDlcType.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperDlcType.setDescription("DLC type used by the dspuNode for link activation with the remote PU.")


class _DspuPuOperDlcUnit_Type(Integer32):
    """Custom type dspuPuOperDlcUnit based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DspuPuOperDlcUnit_Type.__name__ = "Integer32"
_DspuPuOperDlcUnit_Object = MibTableColumn
dspuPuOperDlcUnit = _DspuPuOperDlcUnit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 15),
    _DspuPuOperDlcUnit_Type()
)
dspuPuOperDlcUnit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperDlcUnit.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperDlcUnit.setDescription("DLC unit used by the dspuNode for link activation with the remote PU.")


class _DspuPuOperDlcPort_Type(Integer32):
    """Custom type dspuPuOperDlcPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DspuPuOperDlcPort_Type.__name__ = "Integer32"
_DspuPuOperDlcPort_Object = MibTableColumn
dspuPuOperDlcPort = _DspuPuOperDlcPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 16),
    _DspuPuOperDlcPort_Type()
)
dspuPuOperDlcPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperDlcPort.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperDlcPort.setDescription("DLC port used by the dspuNode for link activation with the remote PU.")


class _DspuPuOperFocalPoint_Type(TruthValue):
    """Custom type dspuPuOperFocalPoint based on TruthValue"""
    defaultValue = 2


_DspuPuOperFocalPoint_Type.__name__ = "TruthValue"
_DspuPuOperFocalPoint_Object = MibTableColumn
dspuPuOperFocalPoint = _DspuPuOperFocalPoint_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 17),
    _DspuPuOperFocalPoint_Type()
)
dspuPuOperFocalPoint.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperFocalPoint.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperFocalPoint.setDescription("PU serves as a focal point for alert forwarding. TRUE -> PU serves as focal point FALSE -> PU does not serve as focal point Only an upstream PU may be defined as a focal point. Downstream PUs can never be defined as a focal point; FocalPoint is always FALSE for downstream PUs. The DSPU node may define only one upstream PU as a focal point PU.")


class _DspuPuOperState_Type(Integer32):
    """Custom type dspuPuOperState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("inactive", 2))
    )


_DspuPuOperState_Type.__name__ = "Integer32"
_DspuPuOperState_Object = MibTableColumn
dspuPuOperState = _DspuPuOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 18),
    _DspuPuOperState_Type()
)
dspuPuOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperState.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperState.setDescription("Operational state of PU is either active or inactive.")


class _DspuPuOperFsmState_Type(Integer32):
    """Custom type dspuPuOperFsmState based on Integer32"""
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
              14)
        )
    )
    namedValues = NamedValues(
        *(("linkReset", 1),
          ("linkPendConnOut", 2),
          ("linkPendConnIn", 3),
          ("linkPendXid", 4),
          ("linkXidNeg", 5),
          ("linkConnOut", 6),
          ("linkConnIn", 7),
          ("linkConnected", 8),
          ("puPendAct", 9),
          ("puActive", 10),
          ("puBusy", 11),
          ("puPendInact", 12),
          ("linkPendDisc", 13),
          ("linkPendClose", 14))
    )


_DspuPuOperFsmState_Type.__name__ = "Integer32"
_DspuPuOperFsmState_Object = MibTableColumn
dspuPuOperFsmState = _DspuPuOperFsmState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 19),
    _DspuPuOperFsmState_Type()
)
dspuPuOperFsmState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperFsmState.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperFsmState.setDescription("Current FSM state of the PU as follows: linkReset - Link is in reset state - not connected linkPendConnOut - Pending ConnectOut to establish link linkPendConnIn - Pending ConnectIn to establish link linkPendXid - Pending XID negotiation on the link linkXidNeg - XID negotiation proceeding on link linkConnOut - ConnectOut link activation linkConnIn - ConnectIn link activation linkConnected - Link connected, PU inactive puPendAct - Link connected, PU pending activation puActive - Link connected, PU active puBusy - Link connected, PU busy puPendInact - Link connected, PU pending deactivation linkPendDisc - Pending disconnect of link linkPendClose - Pending close of link station")
_DspuPuOperStartTime_Type = TimeStamp
_DspuPuOperStartTime_Object = MibTableColumn
dspuPuOperStartTime = _DspuPuOperStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 20),
    _DspuPuOperStartTime_Type()
)
dspuPuOperStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperStartTime.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperStartTime.setDescription("Timestamp of PU activation (when ACTPU +rsp received).")
_DspuPuOperLastStateChgTime_Type = TimeStamp
_DspuPuOperLastStateChgTime_Object = MibTableColumn
dspuPuOperLastStateChgTime = _DspuPuOperLastStateChgTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 21),
    _DspuPuOperLastStateChgTime_Type()
)
dspuPuOperLastStateChgTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperLastStateChgTime.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperLastStateChgTime.setDescription("TimeStamp of last PU state change between active<->inactive.")


class _DspuPuOperRemoteAddress_Type(DisplayString):
    """Custom type dspuPuOperRemoteAddress based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_DspuPuOperRemoteAddress_Type.__name__ = "DisplayString"
_DspuPuOperRemoteAddress_Object = MibTableColumn
dspuPuOperRemoteAddress = _DspuPuOperRemoteAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 2, 1, 22),
    _DspuPuOperRemoteAddress_Type()
)
dspuPuOperRemoteAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuOperRemoteAddress.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuOperRemoteAddress.setDescription("Poll address, DLCI, or subscriber address associated with the remote PU.")
_DspuPuStatsTable_Object = MibTable
dspuPuStatsTable = _DspuPuStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 3)
)
if mibBuilder.loadTexts:
    dspuPuStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuStatsTable.setDescription("Table listing the statistics recorded for each PU.")
_DspuPuStatsEntry_Object = MibTableRow
dspuPuStatsEntry = _DspuPuStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 3, 1)
)
dspuPuStatsEntry.setIndexNames(
    (0, "CISCO-DSPU-MIB", "dspuPuOperIndex"),
)
if mibBuilder.loadTexts:
    dspuPuStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuStatsEntry.setDescription("Each entry represents an active upstream/downstream PU and has a corresponding entry in the dspuPuOperTable.")
_DspuPuStatsSentBytes_Type = Counter32
_DspuPuStatsSentBytes_Object = MibTableColumn
dspuPuStatsSentBytes = _DspuPuStatsSentBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 3, 1, 1),
    _DspuPuStatsSentBytes_Type()
)
dspuPuStatsSentBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuStatsSentBytes.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuStatsSentBytes.setDescription("Number of bytes sent by this PU.")
_DspuPuStatsRcvdBytes_Type = Counter32
_DspuPuStatsRcvdBytes_Object = MibTableColumn
dspuPuStatsRcvdBytes = _DspuPuStatsRcvdBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 3, 1, 2),
    _DspuPuStatsRcvdBytes_Type()
)
dspuPuStatsRcvdBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuStatsRcvdBytes.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuStatsRcvdBytes.setDescription("Number of bytes received by this PU.")
_DspuPuStatsSentFrames_Type = Counter32
_DspuPuStatsSentFrames_Object = MibTableColumn
dspuPuStatsSentFrames = _DspuPuStatsSentFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 3, 1, 3),
    _DspuPuStatsSentFrames_Type()
)
dspuPuStatsSentFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuStatsSentFrames.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuStatsSentFrames.setDescription("Number of frames sent by this PU.")
_DspuPuStatsRcvdFrames_Type = Counter32
_DspuPuStatsRcvdFrames_Object = MibTableColumn
dspuPuStatsRcvdFrames = _DspuPuStatsRcvdFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 3, 1, 4),
    _DspuPuStatsRcvdFrames_Type()
)
dspuPuStatsRcvdFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuStatsRcvdFrames.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuStatsRcvdFrames.setDescription("Number of frames received by this PU.")
_DspuPuStatsSentNegativeRsps_Type = Counter32
_DspuPuStatsSentNegativeRsps_Object = MibTableColumn
dspuPuStatsSentNegativeRsps = _DspuPuStatsSentNegativeRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 3, 1, 5),
    _DspuPuStatsSentNegativeRsps_Type()
)
dspuPuStatsSentNegativeRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuStatsSentNegativeRsps.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuStatsSentNegativeRsps.setDescription("Number of negative responses sent by this PU.")
_DspuPuStatsRcvdNegativeRsps_Type = Counter32
_DspuPuStatsRcvdNegativeRsps_Object = MibTableColumn
dspuPuStatsRcvdNegativeRsps = _DspuPuStatsRcvdNegativeRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 3, 1, 6),
    _DspuPuStatsRcvdNegativeRsps_Type()
)
dspuPuStatsRcvdNegativeRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuStatsRcvdNegativeRsps.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuStatsRcvdNegativeRsps.setDescription("Number of negative responses received by this PU.")
_DspuPuStatsActiveLus_Type = Counter32
_DspuPuStatsActiveLus_Object = MibTableColumn
dspuPuStatsActiveLus = _DspuPuStatsActiveLus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 3, 1, 7),
    _DspuPuStatsActiveLus_Type()
)
dspuPuStatsActiveLus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuStatsActiveLus.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuStatsActiveLus.setDescription("Number of active LUs on this PU (LU becomes active when ACTLU +rsp received).")
_DspuPuStatsInactiveLus_Type = Counter32
_DspuPuStatsInactiveLus_Object = MibTableColumn
dspuPuStatsInactiveLus = _DspuPuStatsInactiveLus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 3, 1, 8),
    _DspuPuStatsInactiveLus_Type()
)
dspuPuStatsInactiveLus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuStatsInactiveLus.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuStatsInactiveLus.setDescription("Number of inactive LUs on this PU (LU is inactive until ACTLU rq or ACTLU +rsp received).")
_DspuPuStatsBindLus_Type = Counter32
_DspuPuStatsBindLus_Object = MibTableColumn
dspuPuStatsBindLus = _DspuPuStatsBindLus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 3, 1, 9),
    _DspuPuStatsBindLus_Type()
)
dspuPuStatsBindLus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuStatsBindLus.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuStatsBindLus.setDescription("Number of LUs on this PU which are active-in-session. (LU is active-in-session when BIND rq received)")
_DspuPuStatsActivationFailures_Type = Counter32
_DspuPuStatsActivationFailures_Object = MibTableColumn
dspuPuStatsActivationFailures = _DspuPuStatsActivationFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 3, 1, 10),
    _DspuPuStatsActivationFailures_Type()
)
dspuPuStatsActivationFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuStatsActivationFailures.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuStatsActivationFailures.setDescription("Number of activation failures for this PU.")


class _DspuPuStatsLastActivationFailureReason_Type(Integer32):
    """Custom type dspuPuStatsLastActivationFailureReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("noError", 1),
          ("otherError", 2),
          ("internalError", 3),
          ("configurationError", 4),
          ("puNegativeResponse", 5),
          ("puAlreadyActive", 6))
    )


_DspuPuStatsLastActivationFailureReason_Type.__name__ = "Integer32"
_DspuPuStatsLastActivationFailureReason_Object = MibTableColumn
dspuPuStatsLastActivationFailureReason = _DspuPuStatsLastActivationFailureReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 3, 1, 11),
    _DspuPuStatsLastActivationFailureReason_Type()
)
dspuPuStatsLastActivationFailureReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuPuStatsLastActivationFailureReason.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuStatsLastActivationFailureReason.setDescription("Reason for last activation failure of this PU as follows: noError - No PU activation failure has been detected otherError - Undefined error detected during PU activation internalError - Internal resources error detected during PU activation configurationError - PU configuration error - PU could not be activated puNegativeResponse - Negative ACTPU response received from remote PU puAlreadyActive - PU is already active")
_DspuPuTraps_ObjectIdentity = ObjectIdentity
dspuPuTraps = _DspuPuTraps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 4)
)
_DspuPuTrapsPrefix_ObjectIdentity = ObjectIdentity
dspuPuTrapsPrefix = _DspuPuTrapsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 4, 0)
)
_DspuLu_ObjectIdentity = ObjectIdentity
dspuLu = _DspuLu_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5)
)
_DspuLuAdminTable_Object = MibTable
dspuLuAdminTable = _DspuLuAdminTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 1)
)
if mibBuilder.loadTexts:
    dspuLuAdminTable.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuAdminTable.setDescription("Table listing all LUs owned by the PU. NOTE: The dspuLuAdminTable does not include LUs owned by default downstream PUs that may be dynamically created.")
_DspuLuAdminEntry_Object = MibTableRow
dspuLuAdminEntry = _DspuLuAdminEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 1, 1)
)
dspuLuAdminEntry.setIndexNames(
    (0, "CISCO-DSPU-MIB", "dspuPuAdminIndex"),
    (0, "CISCO-DSPU-MIB", "dspuLuAdminLuLocalAddress"),
)
if mibBuilder.loadTexts:
    dspuLuAdminEntry.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuAdminEntry.setDescription("Each entry represents a defined LU owned by the PU.")


class _DspuLuAdminLuLocalAddress_Type(Integer32):
    """Custom type dspuLuAdminLuLocalAddress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 254),
    )


_DspuLuAdminLuLocalAddress_Type.__name__ = "Integer32"
_DspuLuAdminLuLocalAddress_Object = MibTableColumn
dspuLuAdminLuLocalAddress = _DspuLuAdminLuLocalAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 1, 1, 1),
    _DspuLuAdminLuLocalAddress_Type()
)
dspuLuAdminLuLocalAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dspuLuAdminLuLocalAddress.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuAdminLuLocalAddress.setDescription("NAU address of the local LU.")


class _DspuLuAdminType_Type(Integer32):
    """Custom type dspuLuAdminType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("pooled", 1),
          ("dedicated", 2))
    )


_DspuLuAdminType_Type.__name__ = "Integer32"
_DspuLuAdminType_Object = MibTableColumn
dspuLuAdminType = _DspuLuAdminType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 1, 1, 2),
    _DspuLuAdminType_Type()
)
dspuLuAdminType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuLuAdminType.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuAdminType.setDescription("LU type is either pooled or dedicated.")


class _DspuLuAdminPoolClassName_Type(DisplayString):
    """Custom type dspuLuAdminPoolClassName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 10),
    )


_DspuLuAdminPoolClassName_Type.__name__ = "DisplayString"
_DspuLuAdminPoolClassName_Object = MibTableColumn
dspuLuAdminPoolClassName = _DspuLuAdminPoolClassName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 1, 1, 3),
    _DspuLuAdminPoolClassName_Type()
)
dspuLuAdminPoolClassName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuLuAdminPoolClassName.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuAdminPoolClassName.setDescription("Pool class to which the LU is defined as a member. The dspuLuAdminPoolClassName is valid for pooled LUs only.")
_DspuLuAdminPeerPuIndex_Type = Integer32
_DspuLuAdminPeerPuIndex_Object = MibTableColumn
dspuLuAdminPeerPuIndex = _DspuLuAdminPeerPuIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 1, 1, 4),
    _DspuLuAdminPeerPuIndex_Type()
)
dspuLuAdminPeerPuIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuLuAdminPeerPuIndex.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuAdminPeerPuIndex.setDescription("For downstream LUs, the PeerPuIndex identifies the upstream PU that owns the upstream LU to which this downstream LU is assigned. For upstream LUs, the PeerPuIndex identifies the downstream PU that owns the downstream LU to which this upstream LU is assigned. The PeerPuIndex is valid for dedicated LUs only; otherwise, the PeerPuIndex is zero.")


class _DspuLuAdminPeerLuLocalAddress_Type(Integer32):
    """Custom type dspuLuAdminPeerLuLocalAddress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 254),
    )


_DspuLuAdminPeerLuLocalAddress_Type.__name__ = "Integer32"
_DspuLuAdminPeerLuLocalAddress_Object = MibTableColumn
dspuLuAdminPeerLuLocalAddress = _DspuLuAdminPeerLuLocalAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 1, 1, 5),
    _DspuLuAdminPeerLuLocalAddress_Type()
)
dspuLuAdminPeerLuLocalAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuLuAdminPeerLuLocalAddress.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuAdminPeerLuLocalAddress.setDescription("For downstream LUs, the PeerLuLocalAddress identifies the NAU address of the upstream LU to which this downstream LU is assigned. For upstream LUs, the PeerLuLocalAddress identifies the NAU address of the downstream LU to which this upstream LU is assigned. The PeerLuLocalAddress is valid for dedicated LUs only; otherwise, the PeerLuLocalAddress is zero.")
_DspuLuAdminRowStatus_Type = RowStatus
_DspuLuAdminRowStatus_Object = MibTableColumn
dspuLuAdminRowStatus = _DspuLuAdminRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 1, 1, 6),
    _DspuLuAdminRowStatus_Type()
)
dspuLuAdminRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuLuAdminRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuAdminRowStatus.setDescription("Used by a Management Station to create or delete the row entry in the dspuLuAdminTable following the RowStatus textual convention. Upon successful creation of the row, an Agent automatically creates a corresponding entry in the dspuLuOperTable. The Management Station can set the value to 'destroy (6)' and the Agent will then delete the rows corresponding to this LU from the dspuLuAdminTable and the dspuLuOperTable.")
_DspuLuOperTable_Object = MibTable
dspuLuOperTable = _DspuLuOperTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 2)
)
if mibBuilder.loadTexts:
    dspuLuOperTable.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuOperTable.setDescription("Table listing all LUs owned by the PU. NOTE: In addition to the LUs owned by explicitly defined PUs from the dspuLuAdminTable, the dspuLuOperTable also includes the LUs owned by default downstream PUs that may be dynamically created.")
_DspuLuOperEntry_Object = MibTableRow
dspuLuOperEntry = _DspuLuOperEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 2, 1)
)
dspuLuOperEntry.setIndexNames(
    (0, "CISCO-DSPU-MIB", "dspuPuOperIndex"),
    (0, "CISCO-DSPU-MIB", "dspuLuOperLuLocalAddress"),
)
if mibBuilder.loadTexts:
    dspuLuOperEntry.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuOperEntry.setDescription("Each entry represents a defined LU owned by the PU.")


class _DspuLuOperLuLocalAddress_Type(Integer32):
    """Custom type dspuLuOperLuLocalAddress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 254),
    )


_DspuLuOperLuLocalAddress_Type.__name__ = "Integer32"
_DspuLuOperLuLocalAddress_Object = MibTableColumn
dspuLuOperLuLocalAddress = _DspuLuOperLuLocalAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 2, 1, 1),
    _DspuLuOperLuLocalAddress_Type()
)
dspuLuOperLuLocalAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dspuLuOperLuLocalAddress.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuOperLuLocalAddress.setDescription("NAU address of the local LU.")


class _DspuLuOperType_Type(Integer32):
    """Custom type dspuLuOperType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("pooled", 1),
          ("dedicated", 2))
    )


_DspuLuOperType_Type.__name__ = "Integer32"
_DspuLuOperType_Object = MibTableColumn
dspuLuOperType = _DspuLuOperType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 2, 1, 2),
    _DspuLuOperType_Type()
)
dspuLuOperType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuLuOperType.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuOperType.setDescription("LU type is either pooled or dedicated.")


class _DspuLuOperPoolClassName_Type(DisplayString):
    """Custom type dspuLuOperPoolClassName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 10),
    )


_DspuLuOperPoolClassName_Type.__name__ = "DisplayString"
_DspuLuOperPoolClassName_Object = MibTableColumn
dspuLuOperPoolClassName = _DspuLuOperPoolClassName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 2, 1, 3),
    _DspuLuOperPoolClassName_Type()
)
dspuLuOperPoolClassName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuLuOperPoolClassName.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuOperPoolClassName.setDescription("Pool class to which the LU is defined as a member. The dspuLuOperPoolClassName is valid for pooled LUs only.")
_DspuLuOperPeerPuIndex_Type = Integer32
_DspuLuOperPeerPuIndex_Object = MibTableColumn
dspuLuOperPeerPuIndex = _DspuLuOperPeerPuIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 2, 1, 4),
    _DspuLuOperPeerPuIndex_Type()
)
dspuLuOperPeerPuIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuLuOperPeerPuIndex.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuOperPeerPuIndex.setDescription("For downstream LUs, the PeerPuIndex identifies the upstream PU that owns the upstream LU to which this downstream LU is assigned. For upstream LUs, the PeerPuIndex identifies the downstream PU that owns the downstream LU to which this upstream LU is assigned. If PeerPuIndex is zero, the LU is a pooled LU and has not been assigned a peer LU from the pool.")


class _DspuLuOperPeerLuLocalAddress_Type(Integer32):
    """Custom type dspuLuOperPeerLuLocalAddress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 254),
    )


_DspuLuOperPeerLuLocalAddress_Type.__name__ = "Integer32"
_DspuLuOperPeerLuLocalAddress_Object = MibTableColumn
dspuLuOperPeerLuLocalAddress = _DspuLuOperPeerLuLocalAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 2, 1, 5),
    _DspuLuOperPeerLuLocalAddress_Type()
)
dspuLuOperPeerLuLocalAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuLuOperPeerLuLocalAddress.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuOperPeerLuLocalAddress.setDescription("For downstream LUs, the PeerLuLocalAddress identifies the NAU address of the upstream LU to which this downstream LU is assigned. For upstream LUs, the PeerLuLocalAddress identifies the NAU address of the downstream LU to which this upstream LU is assigned. If the PeerLuLocalAddress is zero, the LU is a pooled LU and has not been assigned a peer LU from the pool.")


class _DspuLuOperState_Type(Integer32):
    """Custom type dspuLuOperState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("inactive", 2))
    )


_DspuLuOperState_Type.__name__ = "Integer32"
_DspuLuOperState_Object = MibTableColumn
dspuLuOperState = _DspuLuOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 2, 1, 6),
    _DspuLuOperState_Type()
)
dspuLuOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuLuOperState.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuOperState.setDescription("Operational state of LU is either active or inactive.")


class _DspuLuOperFsmState_Type(Integer32):
    """Custom type dspuLuOperFsmState based on Integer32"""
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
              11)
        )
    )
    namedValues = NamedValues(
        *(("reset", 1),
          ("dnLuStarted", 2),
          ("upLuActive", 3),
          ("dnLuPendAct", 4),
          ("dnLuActUnav", 5),
          ("upLuPendAvail", 6),
          ("bothAvail", 7),
          ("dnLuPendInact", 8),
          ("upLuPendInact", 9),
          ("luInactivityTimeout", 10),
          ("dnInactivityPendInact", 11))
    )


_DspuLuOperFsmState_Type.__name__ = "Integer32"
_DspuLuOperFsmState_Object = MibTableColumn
dspuLuOperFsmState = _DspuLuOperFsmState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 2, 1, 7),
    _DspuLuOperFsmState_Type()
)
dspuLuOperFsmState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuLuOperFsmState.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuOperFsmState.setDescription("Current FSM state of the LU as follows: reset - neither dnLu or upLu active dnLuStarted - dnLu active, upLu inactive upLuActive - upLu active, dnLu inactive dnLuPendAct - dnLu pending activation, upLu active-unavailable dnLuActUnav - dnLu active-unavailable, upLu active-available upLuPendAvail - upLu pending-available bothAvail - both upLu and dnLu active-available dnLuPendInact - dnLu pending inactive upLuPendInact - upLu pending inactive luInactivityTimeout - inactivity Timeout on LU-to-LU session dnInactivityPendInact - dnLu pending inactive from inactivity timeout")


class _DspuLuOperSessionState_Type(Integer32):
    """Custom type dspuLuOperSessionState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("bound", 1),
          ("unbound", 2))
    )


_DspuLuOperSessionState_Type.__name__ = "Integer32"
_DspuLuOperSessionState_Object = MibTableColumn
dspuLuOperSessionState = _DspuLuOperSessionState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 2, 1, 8),
    _DspuLuOperSessionState_Type()
)
dspuLuOperSessionState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuLuOperSessionState.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuOperSessionState.setDescription("Operational state of LU session is either bound or unbound.")


class _DspuLuOperLastActivationFailureReason_Type(Integer32):
    """Custom type dspuLuOperLastActivationFailureReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noError", 1),
          ("otherError", 2),
          ("luNegativeResponse", 3))
    )


_DspuLuOperLastActivationFailureReason_Type.__name__ = "Integer32"
_DspuLuOperLastActivationFailureReason_Object = MibTableColumn
dspuLuOperLastActivationFailureReason = _DspuLuOperLastActivationFailureReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 2, 1, 9),
    _DspuLuOperLastActivationFailureReason_Type()
)
dspuLuOperLastActivationFailureReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuLuOperLastActivationFailureReason.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuOperLastActivationFailureReason.setDescription("Reason for last activation failure of this PU as follows: noError - No LU activation failure has been detected otherError - Undefined error detected during LU activation luNegativeResponse - Negative ACTLU response received from remote LU")
_DspuLuTraps_ObjectIdentity = ObjectIdentity
dspuLuTraps = _DspuLuTraps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 3)
)
_DspuLuTrapsPrefix_ObjectIdentity = ObjectIdentity
dspuLuTrapsPrefix = _DspuLuTrapsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 3, 0)
)
_DspuSap_ObjectIdentity = ObjectIdentity
dspuSap = _DspuSap_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 6)
)
_DspuSapTable_Object = MibTable
dspuSapTable = _DspuSapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 6, 1)
)
if mibBuilder.loadTexts:
    dspuSapTable.setStatus("current")
if mibBuilder.loadTexts:
    dspuSapTable.setDescription("Table listing the SAPs that are enabled for the DSPU node.")
_DspuSapEntry_Object = MibTableRow
dspuSapEntry = _DspuSapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 6, 1, 1)
)
dspuSapEntry.setIndexNames(
    (0, "CISCO-DSPU-MIB", "dspuSapDlcType"),
    (0, "CISCO-DSPU-MIB", "dspuSapDlcUnit"),
    (0, "CISCO-DSPU-MIB", "dspuSapDlcPort"),
    (0, "CISCO-DSPU-MIB", "dspuSapAddress"),
)
if mibBuilder.loadTexts:
    dspuSapEntry.setStatus("current")
if mibBuilder.loadTexts:
    dspuSapEntry.setDescription("Each entry represents an enabled SAP for the DSPU node.")


class _DspuSapAddress_Type(Integer32):
    """Custom type dspuSapAddress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 254),
    )


_DspuSapAddress_Type.__name__ = "Integer32"
_DspuSapAddress_Object = MibTableColumn
dspuSapAddress = _DspuSapAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 6, 1, 1, 1),
    _DspuSapAddress_Type()
)
dspuSapAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dspuSapAddress.setStatus("current")
if mibBuilder.loadTexts:
    dspuSapAddress.setDescription("SAP address of the local SAP.")


class _DspuSapType_Type(Integer32):
    """Custom type dspuSapType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("upstreamSap", 1),
          ("dnstreamSap", 2))
    )


_DspuSapType_Type.__name__ = "Integer32"
_DspuSapType_Object = MibTableColumn
dspuSapType = _DspuSapType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 6, 1, 1, 2),
    _DspuSapType_Type()
)
dspuSapType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuSapType.setStatus("current")
if mibBuilder.loadTexts:
    dspuSapType.setDescription("Local SAP type is either upstreamSap or downstreamSap.")


class _DspuSapDlcType_Type(Integer32):
    """Custom type dspuSapDlcType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              5,
              6,
              8,
              9,
              10,
              11)
        )
    )
    namedValues = NamedValues(
        *(("undefined", 1),
          ("sdlc", 2),
          ("ethernet", 5),
          ("tokenRing", 6),
          ("rsrb", 8),
          ("framerelay", 9),
          ("fddi", 10),
          ("qllc", 11))
    )


_DspuSapDlcType_Type.__name__ = "Integer32"
_DspuSapDlcType_Object = MibTableColumn
dspuSapDlcType = _DspuSapDlcType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 6, 1, 1, 3),
    _DspuSapDlcType_Type()
)
dspuSapDlcType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dspuSapDlcType.setStatus("current")
if mibBuilder.loadTexts:
    dspuSapDlcType.setDescription("DLC type of the adapter that owns the local SAP.")


class _DspuSapDlcUnit_Type(Integer32):
    """Custom type dspuSapDlcUnit based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DspuSapDlcUnit_Type.__name__ = "Integer32"
_DspuSapDlcUnit_Object = MibTableColumn
dspuSapDlcUnit = _DspuSapDlcUnit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 6, 1, 1, 4),
    _DspuSapDlcUnit_Type()
)
dspuSapDlcUnit.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dspuSapDlcUnit.setStatus("current")
if mibBuilder.loadTexts:
    dspuSapDlcUnit.setDescription("DLC unit of the adapter that owns the local SAP.")


class _DspuSapDlcPort_Type(Integer32):
    """Custom type dspuSapDlcPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DspuSapDlcPort_Type.__name__ = "Integer32"
_DspuSapDlcPort_Object = MibTableColumn
dspuSapDlcPort = _DspuSapDlcPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 6, 1, 1, 5),
    _DspuSapDlcPort_Type()
)
dspuSapDlcPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dspuSapDlcPort.setStatus("current")
if mibBuilder.loadTexts:
    dspuSapDlcPort.setDescription("DLC port of the adapter that owns the local SAP.")


class _DspuSapOperState_Type(Integer32):
    """Custom type dspuSapOperState based on Integer32"""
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
        *(("sapClosed", 1),
          ("sapOpening", 2),
          ("sapOpened", 3),
          ("sapClosing", 4))
    )


_DspuSapOperState_Type.__name__ = "Integer32"
_DspuSapOperState_Object = MibTableColumn
dspuSapOperState = _DspuSapOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 6, 1, 1, 6),
    _DspuSapOperState_Type()
)
dspuSapOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dspuSapOperState.setStatus("current")
if mibBuilder.loadTexts:
    dspuSapOperState.setDescription("Operational state of the local SAP as follows: - sapClosed - sapOpening - sapOpened - sapClosing")
_DspuSapRowStatus_Type = RowStatus
_DspuSapRowStatus_Object = MibTableColumn
dspuSapRowStatus = _DspuSapRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 6, 1, 1, 7),
    _DspuSapRowStatus_Type()
)
dspuSapRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dspuSapRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    dspuSapRowStatus.setDescription("This object is used by a Management Station to create or delete the row entry in the dspuSapTable following the RowStatus textual convention. The Management Station can set the value to 'destroy (6)' and the Agent will then delete the rows corresponding to this SAP from the dspuSapTable. The local SAP address is enabled on the specified adapter when a row entry in the dspuSapTable is created.")
_DspuSapTraps_ObjectIdentity = ObjectIdentity
dspuSapTraps = _DspuSapTraps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 6, 2)
)
_CiscoDspuMIBConformance_ObjectIdentity = ObjectIdentity
ciscoDspuMIBConformance = _CiscoDspuMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 2)
)
_CiscoDspuMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDspuMIBCompliances = _CiscoDspuMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 2, 1)
)
_CiscoDspuMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDspuMIBGroups = _CiscoDspuMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 2, 2)
)

# Managed Objects groups

dspuNodeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 2, 2, 1)
)
dspuNodeGroup.setObjects(
      *(("CISCO-DSPU-MIB", "dspuNodeRsrb"),
        ("CISCO-DSPU-MIB", "dspuNodeRsrbLocalVirtualRing"),
        ("CISCO-DSPU-MIB", "dspuNodeRsrbBridgeNumber"),
        ("CISCO-DSPU-MIB", "dspuNodeRsrbTargetVirtualRing"),
        ("CISCO-DSPU-MIB", "dspuNodeRsrbVirtualMacAddress"),
        ("CISCO-DSPU-MIB", "dspuNodeDefaultPu"),
        ("CISCO-DSPU-MIB", "dspuNodeDefaultPuWindowSize"),
        ("CISCO-DSPU-MIB", "dspuNodeDefaultPuMaxIframe"),
        ("CISCO-DSPU-MIB", "dspuNodeActivationWindow"),
        ("CISCO-DSPU-MIB", "dspuNodeLastConfigChgTime"))
)
if mibBuilder.loadTexts:
    dspuNodeGroup.setStatus("current")
if mibBuilder.loadTexts:
    dspuNodeGroup.setDescription("Global DSPU node information")

dspuPoolClassGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 2, 2, 2)
)
dspuPoolClassGroup.setObjects(
      *(("CISCO-DSPU-MIB", "dspuPoolClassName"),
        ("CISCO-DSPU-MIB", "dspuPoolClassInactivityTimeout"),
        ("CISCO-DSPU-MIB", "dspuPoolClassOperUpStreamLuDefs"),
        ("CISCO-DSPU-MIB", "dspuPoolClassOperDnStreamLuDefs"))
)
if mibBuilder.loadTexts:
    dspuPoolClassGroup.setStatus("current")
if mibBuilder.loadTexts:
    dspuPoolClassGroup.setDescription("LU pool class information")

dspuPooledLuGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 2, 2, 3)
)
dspuPooledLuGroup.setObjects(
      *(("CISCO-DSPU-MIB", "dspuPooledLuPeerPuIndex"),
        ("CISCO-DSPU-MIB", "dspuPooledLuPeerLuLocalAddress"))
)
if mibBuilder.loadTexts:
    dspuPooledLuGroup.setStatus("current")
if mibBuilder.loadTexts:
    dspuPooledLuGroup.setDescription("Pooled LU information")

dspuPuGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 2, 2, 4)
)
dspuPuGroup.setObjects(
      *(("CISCO-DSPU-MIB", "dspuPuAdminName"),
        ("CISCO-DSPU-MIB", "dspuPuAdminType"),
        ("CISCO-DSPU-MIB", "dspuPuAdminRemoteMacAddress"),
        ("CISCO-DSPU-MIB", "dspuPuAdminRemoteSapAddress"),
        ("CISCO-DSPU-MIB", "dspuPuAdminLocalSapAddress"),
        ("CISCO-DSPU-MIB", "dspuPuAdminXid"),
        ("CISCO-DSPU-MIB", "dspuPuAdminXidFmt"),
        ("CISCO-DSPU-MIB", "dspuPuAdminWindowSize"),
        ("CISCO-DSPU-MIB", "dspuPuAdminMaxIframe"),
        ("CISCO-DSPU-MIB", "dspuPuAdminLinkRetryCount"),
        ("CISCO-DSPU-MIB", "dspuPuAdminLinkRetryTimeout"),
        ("CISCO-DSPU-MIB", "dspuPuAdminStartPu"),
        ("CISCO-DSPU-MIB", "dspuPuAdminDlcType"),
        ("CISCO-DSPU-MIB", "dspuPuAdminDlcUnit"),
        ("CISCO-DSPU-MIB", "dspuPuAdminDlcPort"),
        ("CISCO-DSPU-MIB", "dspuPuAdminFocalPoint"),
        ("CISCO-DSPU-MIB", "dspuPuAdminRowStatus"),
        ("CISCO-DSPU-MIB", "dspuPuOperName"),
        ("CISCO-DSPU-MIB", "dspuPuOperType"),
        ("CISCO-DSPU-MIB", "dspuPuOperRemoteMacAddress"),
        ("CISCO-DSPU-MIB", "dspuPuOperRemoteSapAddress"),
        ("CISCO-DSPU-MIB", "dspuPuOperLocalSapAddress"),
        ("CISCO-DSPU-MIB", "dspuPuOperXid"),
        ("CISCO-DSPU-MIB", "dspuPuOperXidFmt"),
        ("CISCO-DSPU-MIB", "dspuPuOperWindowSize"),
        ("CISCO-DSPU-MIB", "dspuPuOperMaxIframe"),
        ("CISCO-DSPU-MIB", "dspuPuOperLinkRetryCount"),
        ("CISCO-DSPU-MIB", "dspuPuOperLinkRetryTimeout"),
        ("CISCO-DSPU-MIB", "dspuPuOperStartPu"),
        ("CISCO-DSPU-MIB", "dspuPuOperDlcType"),
        ("CISCO-DSPU-MIB", "dspuPuOperDlcUnit"),
        ("CISCO-DSPU-MIB", "dspuPuOperDlcPort"),
        ("CISCO-DSPU-MIB", "dspuPuOperFocalPoint"),
        ("CISCO-DSPU-MIB", "dspuPuOperState"),
        ("CISCO-DSPU-MIB", "dspuPuOperFsmState"),
        ("CISCO-DSPU-MIB", "dspuPuOperStartTime"),
        ("CISCO-DSPU-MIB", "dspuPuOperLastStateChgTime"),
        ("CISCO-DSPU-MIB", "dspuPuStatsSentBytes"),
        ("CISCO-DSPU-MIB", "dspuPuStatsRcvdBytes"),
        ("CISCO-DSPU-MIB", "dspuPuStatsSentFrames"),
        ("CISCO-DSPU-MIB", "dspuPuStatsRcvdFrames"),
        ("CISCO-DSPU-MIB", "dspuPuStatsSentNegativeRsps"),
        ("CISCO-DSPU-MIB", "dspuPuStatsRcvdNegativeRsps"),
        ("CISCO-DSPU-MIB", "dspuPuStatsActiveLus"),
        ("CISCO-DSPU-MIB", "dspuPuStatsInactiveLus"),
        ("CISCO-DSPU-MIB", "dspuPuStatsBindLus"),
        ("CISCO-DSPU-MIB", "dspuPuStatsActivationFailures"),
        ("CISCO-DSPU-MIB", "dspuPuStatsLastActivationFailureReason"))
)
if mibBuilder.loadTexts:
    dspuPuGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    dspuPuGroup.setDescription("Upstream/Downstream PU node information")

dspuLuGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 2, 2, 5)
)
dspuLuGroup.setObjects(
      *(("CISCO-DSPU-MIB", "dspuLuAdminType"),
        ("CISCO-DSPU-MIB", "dspuLuAdminPoolClassName"),
        ("CISCO-DSPU-MIB", "dspuLuAdminPeerPuIndex"),
        ("CISCO-DSPU-MIB", "dspuLuAdminPeerLuLocalAddress"),
        ("CISCO-DSPU-MIB", "dspuLuAdminRowStatus"),
        ("CISCO-DSPU-MIB", "dspuLuOperType"),
        ("CISCO-DSPU-MIB", "dspuLuOperPoolClassName"),
        ("CISCO-DSPU-MIB", "dspuLuOperPeerPuIndex"),
        ("CISCO-DSPU-MIB", "dspuLuOperPeerLuLocalAddress"),
        ("CISCO-DSPU-MIB", "dspuLuOperState"),
        ("CISCO-DSPU-MIB", "dspuLuOperFsmState"),
        ("CISCO-DSPU-MIB", "dspuLuOperSessionState"))
)
if mibBuilder.loadTexts:
    dspuLuGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    dspuLuGroup.setDescription("Upstream/Downstream LU information")

dspuSapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 2, 2, 6)
)
dspuSapGroup.setObjects(
      *(("CISCO-DSPU-MIB", "dspuSapType"),
        ("CISCO-DSPU-MIB", "dspuSapOperState"),
        ("CISCO-DSPU-MIB", "dspuSapRowStatus"))
)
if mibBuilder.loadTexts:
    dspuSapGroup.setStatus("current")
if mibBuilder.loadTexts:
    dspuSapGroup.setDescription("Local SAP information")

dspuPuGroupV11R01 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 2, 2, 7)
)
dspuPuGroupV11R01.setObjects(
      *(("CISCO-DSPU-MIB", "dspuPuAdminName"),
        ("CISCO-DSPU-MIB", "dspuPuAdminType"),
        ("CISCO-DSPU-MIB", "dspuPuAdminRemoteMacAddress"),
        ("CISCO-DSPU-MIB", "dspuPuAdminRemoteSapAddress"),
        ("CISCO-DSPU-MIB", "dspuPuAdminLocalSapAddress"),
        ("CISCO-DSPU-MIB", "dspuPuAdminXid"),
        ("CISCO-DSPU-MIB", "dspuPuAdminXidFmt"),
        ("CISCO-DSPU-MIB", "dspuPuAdminWindowSize"),
        ("CISCO-DSPU-MIB", "dspuPuAdminMaxIframe"),
        ("CISCO-DSPU-MIB", "dspuPuAdminLinkRetryCount"),
        ("CISCO-DSPU-MIB", "dspuPuAdminLinkRetryTimeout"),
        ("CISCO-DSPU-MIB", "dspuPuAdminStartPu"),
        ("CISCO-DSPU-MIB", "dspuPuAdminDlcType"),
        ("CISCO-DSPU-MIB", "dspuPuAdminDlcUnit"),
        ("CISCO-DSPU-MIB", "dspuPuAdminDlcPort"),
        ("CISCO-DSPU-MIB", "dspuPuAdminFocalPoint"),
        ("CISCO-DSPU-MIB", "dspuPuAdminRowStatus"),
        ("CISCO-DSPU-MIB", "dspuPuAdminRemoteAddress"),
        ("CISCO-DSPU-MIB", "dspuPuOperName"),
        ("CISCO-DSPU-MIB", "dspuPuOperType"),
        ("CISCO-DSPU-MIB", "dspuPuOperRemoteMacAddress"),
        ("CISCO-DSPU-MIB", "dspuPuOperRemoteSapAddress"),
        ("CISCO-DSPU-MIB", "dspuPuOperLocalSapAddress"),
        ("CISCO-DSPU-MIB", "dspuPuOperXid"),
        ("CISCO-DSPU-MIB", "dspuPuOperXidFmt"),
        ("CISCO-DSPU-MIB", "dspuPuOperWindowSize"),
        ("CISCO-DSPU-MIB", "dspuPuOperMaxIframe"),
        ("CISCO-DSPU-MIB", "dspuPuOperLinkRetryCount"),
        ("CISCO-DSPU-MIB", "dspuPuOperLinkRetryTimeout"),
        ("CISCO-DSPU-MIB", "dspuPuOperStartPu"),
        ("CISCO-DSPU-MIB", "dspuPuOperDlcType"),
        ("CISCO-DSPU-MIB", "dspuPuOperDlcUnit"),
        ("CISCO-DSPU-MIB", "dspuPuOperDlcPort"),
        ("CISCO-DSPU-MIB", "dspuPuOperFocalPoint"),
        ("CISCO-DSPU-MIB", "dspuPuOperState"),
        ("CISCO-DSPU-MIB", "dspuPuOperFsmState"),
        ("CISCO-DSPU-MIB", "dspuPuOperStartTime"),
        ("CISCO-DSPU-MIB", "dspuPuOperLastStateChgTime"),
        ("CISCO-DSPU-MIB", "dspuPuOperRemoteAddress"),
        ("CISCO-DSPU-MIB", "dspuPuStatsSentBytes"),
        ("CISCO-DSPU-MIB", "dspuPuStatsRcvdBytes"),
        ("CISCO-DSPU-MIB", "dspuPuStatsSentFrames"),
        ("CISCO-DSPU-MIB", "dspuPuStatsRcvdFrames"),
        ("CISCO-DSPU-MIB", "dspuPuStatsSentNegativeRsps"),
        ("CISCO-DSPU-MIB", "dspuPuStatsRcvdNegativeRsps"),
        ("CISCO-DSPU-MIB", "dspuPuStatsActiveLus"),
        ("CISCO-DSPU-MIB", "dspuPuStatsInactiveLus"),
        ("CISCO-DSPU-MIB", "dspuPuStatsBindLus"),
        ("CISCO-DSPU-MIB", "dspuPuStatsActivationFailures"),
        ("CISCO-DSPU-MIB", "dspuPuStatsLastActivationFailureReason"))
)
if mibBuilder.loadTexts:
    dspuPuGroupV11R01.setStatus("current")
if mibBuilder.loadTexts:
    dspuPuGroupV11R01.setDescription("Upstream/Downstream PU node information")

dspuLuGroupV11R01 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 2, 2, 8)
)
dspuLuGroupV11R01.setObjects(
      *(("CISCO-DSPU-MIB", "dspuLuAdminType"),
        ("CISCO-DSPU-MIB", "dspuLuAdminPoolClassName"),
        ("CISCO-DSPU-MIB", "dspuLuAdminPeerPuIndex"),
        ("CISCO-DSPU-MIB", "dspuLuAdminPeerLuLocalAddress"),
        ("CISCO-DSPU-MIB", "dspuLuAdminRowStatus"),
        ("CISCO-DSPU-MIB", "dspuLuOperType"),
        ("CISCO-DSPU-MIB", "dspuLuOperPoolClassName"),
        ("CISCO-DSPU-MIB", "dspuLuOperPeerPuIndex"),
        ("CISCO-DSPU-MIB", "dspuLuOperPeerLuLocalAddress"),
        ("CISCO-DSPU-MIB", "dspuLuOperState"),
        ("CISCO-DSPU-MIB", "dspuLuOperFsmState"),
        ("CISCO-DSPU-MIB", "dspuLuOperSessionState"),
        ("CISCO-DSPU-MIB", "dspuLuOperLastActivationFailureReason"))
)
if mibBuilder.loadTexts:
    dspuLuGroupV11R01.setStatus("current")
if mibBuilder.loadTexts:
    dspuLuGroupV11R01.setDescription("Upstream/Downstream LU information")


# Notification objects

newdspuPuStateChangeTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 4, 0, 1)
)
newdspuPuStateChangeTrap.setObjects(
      *(("CISCO-DSPU-MIB", "dspuPuOperName"),
        ("CISCO-DSPU-MIB", "dspuPuOperState"))
)
if mibBuilder.loadTexts:
    newdspuPuStateChangeTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    newdspuPuStateChangeTrap.setDescription("Generated when the operational state of the PU changes between active<-->inactive. The following information is returned: dspuPuOperName -> PU name dspuPuOperState -> Current operational state of the PU")

newdspuPuActivationFailureTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 4, 0, 2)
)
newdspuPuActivationFailureTrap.setObjects(
      *(("CISCO-DSPU-MIB", "dspuPuOperName"),
        ("CISCO-DSPU-MIB", "dspuPuOperState"),
        ("CISCO-DSPU-MIB", "dspuPuStatsLastActivationFailureReason"))
)
if mibBuilder.loadTexts:
    newdspuPuActivationFailureTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    newdspuPuActivationFailureTrap.setDescription("Generated whenever a PU activation failure is detected. The following information is returned: dspuPuOperName -> PU name dspuPuOperState -> Current operational state of the PU dspuPuStatsLastActivationFailureReason -> Reason for PU activation failure")

dspuPuStateChangeTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 4, 1)
)
dspuPuStateChangeTrap.setObjects(
      *(("CISCO-DSPU-MIB", "dspuPuOperName"),
        ("CISCO-DSPU-MIB", "dspuPuOperState"))
)
if mibBuilder.loadTexts:
    dspuPuStateChangeTrap.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    dspuPuStateChangeTrap.setDescription("Generated when the operational state of the PU changes between active<-->inactive. The following information is returned: dspuPuOperName -> PU name dspuPuOperState -> Current operational state of the PU")

dspuPuActivationFailureTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 4, 4, 2)
)
dspuPuActivationFailureTrap.setObjects(
      *(("CISCO-DSPU-MIB", "dspuPuOperName"),
        ("CISCO-DSPU-MIB", "dspuPuOperState"),
        ("CISCO-DSPU-MIB", "dspuPuStatsLastActivationFailureReason"))
)
if mibBuilder.loadTexts:
    dspuPuActivationFailureTrap.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    dspuPuActivationFailureTrap.setDescription("Generated whenever a PU activation failure is detected. The following information is returned: dspuPuOperName -> PU name dspuPuOperState -> Current operational state of the PU dspuPuStatsLastActivationFailureReason -> Reason for PU activation failure")

newdspuLuStateChangeTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 3, 0, 1)
)
newdspuLuStateChangeTrap.setObjects(
      *(("CISCO-DSPU-MIB", "dspuPuOperName"),
        ("CISCO-DSPU-MIB", "dspuLuOperState"))
)
if mibBuilder.loadTexts:
    newdspuLuStateChangeTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    newdspuLuStateChangeTrap.setDescription("Generated when the operational state of the LU changes between active<-->inactive. The following information is returned: dspuPuOperName -> PU name dspuLuOperState -> Current operational state of the LU")

dspuLuActivationFailureTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 3, 0, 2)
)
dspuLuActivationFailureTrap.setObjects(
      *(("CISCO-DSPU-MIB", "dspuPuOperName"),
        ("CISCO-DSPU-MIB", "dspuLuOperState"),
        ("CISCO-DSPU-MIB", "dspuLuOperLastActivationFailureReason"))
)
if mibBuilder.loadTexts:
    dspuLuActivationFailureTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    dspuLuActivationFailureTrap.setDescription("Generated whenever an LU activation failure is detected. The following information is returned: dspuPuOperName -> PU name dspuLuOperState -> Current operational state of the LU dspuLuOperLastActivationFailureReason -> Reason for LU activation failure")

dspuLuStateChangeTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 5, 3, 1)
)
dspuLuStateChangeTrap.setObjects(
      *(("CISCO-DSPU-MIB", "dspuPuOperName"),
        ("CISCO-DSPU-MIB", "dspuLuOperLuLocalAddress"),
        ("CISCO-DSPU-MIB", "dspuLuOperState"))
)
if mibBuilder.loadTexts:
    dspuLuStateChangeTrap.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    dspuLuStateChangeTrap.setDescription("Generated when the operational state of the PU changes between active<-->inactive. The following information is returned: dspuPuOperName -> PU name dspuLuOperLuLocalAddress -> NAU address of LU dspuLuOperState -> Current operational state of the LU")

dspuSapStateChangeTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 1, 6, 2, 1)
)
dspuSapStateChangeTrap.setObjects(
      *(("CISCO-DSPU-MIB", "dspuSapDlcType"),
        ("CISCO-DSPU-MIB", "dspuSapDlcUnit"),
        ("CISCO-DSPU-MIB", "dspuSapDlcPort"),
        ("CISCO-DSPU-MIB", "dspuSapAddress"),
        ("CISCO-DSPU-MIB", "dspuSapOperState"))
)
if mibBuilder.loadTexts:
    dspuSapStateChangeTrap.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    dspuSapStateChangeTrap.setDescription("Generated when the operational state of the SAP changes between 'open' or 'closed'. The following information is returned: dspuSapOperDlcType -> DLC type of the adapter on which SAP is located dspuSapOperDlcUnit -> Unit ID of the adapter on which SAP is located dspuSapOperDlcPort -> Port ID of the adapter on which SAP is located dspuSapOperAddress -> SAP address dspuSapOperState -> Current operational state of the SAP")


# Notifications groups


# Agent capabilities


# Module compliance

ciscoDspuMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 2, 1, 1)
)
ciscoDspuMIBCompliance.setObjects(
      *(("CISCO-DSPU-MIB", "dspuNodeGroup"),
        ("CISCO-DSPU-MIB", "dspuPoolClassGroup"),
        ("CISCO-DSPU-MIB", "dspuPooledLuGroup"),
        ("CISCO-DSPU-MIB", "dspuPuGroup"),
        ("CISCO-DSPU-MIB", "dspuLuGroup"),
        ("CISCO-DSPU-MIB", "dspuSapGroup"))
)
if mibBuilder.loadTexts:
    ciscoDspuMIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoDspuMIBCompliance.setDescription("The compliance statement for the SNMPv2 entities which implement the Cisco DSPU MIB.")

ciscoDspuMIBComplianceV11R01 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 24, 2, 1, 2)
)
ciscoDspuMIBComplianceV11R01.setObjects(
      *(("CISCO-DSPU-MIB", "dspuNodeGroup"),
        ("CISCO-DSPU-MIB", "dspuPoolClassGroup"),
        ("CISCO-DSPU-MIB", "dspuPooledLuGroup"),
        ("CISCO-DSPU-MIB", "dspuPuGroupV11R01"),
        ("CISCO-DSPU-MIB", "dspuLuGroupV11R01"),
        ("CISCO-DSPU-MIB", "dspuSapGroup"))
)
if mibBuilder.loadTexts:
    ciscoDspuMIBComplianceV11R01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDspuMIBComplianceV11R01.setDescription("The compliance statement for the SNMPv2 entities which implement the Cisco DSPU MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DSPU-MIB",
    **{"ciscoDspuMIB": ciscoDspuMIB,
       "dspuObjects": dspuObjects,
       "dspuNode": dspuNode,
       "dspuNodeRsrb": dspuNodeRsrb,
       "dspuNodeRsrbLocalVirtualRing": dspuNodeRsrbLocalVirtualRing,
       "dspuNodeRsrbBridgeNumber": dspuNodeRsrbBridgeNumber,
       "dspuNodeRsrbTargetVirtualRing": dspuNodeRsrbTargetVirtualRing,
       "dspuNodeRsrbVirtualMacAddress": dspuNodeRsrbVirtualMacAddress,
       "dspuNodeDefaultPu": dspuNodeDefaultPu,
       "dspuNodeDefaultPuWindowSize": dspuNodeDefaultPuWindowSize,
       "dspuNodeDefaultPuMaxIframe": dspuNodeDefaultPuMaxIframe,
       "dspuNodeActivationWindow": dspuNodeActivationWindow,
       "dspuNodeLastConfigChgTime": dspuNodeLastConfigChgTime,
       "dspuPoolClass": dspuPoolClass,
       "dspuPoolClassTable": dspuPoolClassTable,
       "dspuPoolClassEntry": dspuPoolClassEntry,
       "dspuPoolClassIndex": dspuPoolClassIndex,
       "dspuPoolClassName": dspuPoolClassName,
       "dspuPoolClassInactivityTimeout": dspuPoolClassInactivityTimeout,
       "dspuPoolClassOperUpStreamLuDefs": dspuPoolClassOperUpStreamLuDefs,
       "dspuPoolClassOperDnStreamLuDefs": dspuPoolClassOperDnStreamLuDefs,
       "dspuPooledLu": dspuPooledLu,
       "dspuPooledLuTable": dspuPooledLuTable,
       "dspuPooledLuEntry": dspuPooledLuEntry,
       "dspuPooledLuPeerPuIndex": dspuPooledLuPeerPuIndex,
       "dspuPooledLuPeerLuLocalAddress": dspuPooledLuPeerLuLocalAddress,
       "dspuPu": dspuPu,
       "dspuPuAdminTable": dspuPuAdminTable,
       "dspuPuAdminEntry": dspuPuAdminEntry,
       "dspuPuAdminIndex": dspuPuAdminIndex,
       "dspuPuAdminName": dspuPuAdminName,
       "dspuPuAdminType": dspuPuAdminType,
       "dspuPuAdminRemoteMacAddress": dspuPuAdminRemoteMacAddress,
       "dspuPuAdminRemoteSapAddress": dspuPuAdminRemoteSapAddress,
       "dspuPuAdminLocalSapAddress": dspuPuAdminLocalSapAddress,
       "dspuPuAdminXid": dspuPuAdminXid,
       "dspuPuAdminXidFmt": dspuPuAdminXidFmt,
       "dspuPuAdminWindowSize": dspuPuAdminWindowSize,
       "dspuPuAdminMaxIframe": dspuPuAdminMaxIframe,
       "dspuPuAdminLinkRetryCount": dspuPuAdminLinkRetryCount,
       "dspuPuAdminLinkRetryTimeout": dspuPuAdminLinkRetryTimeout,
       "dspuPuAdminStartPu": dspuPuAdminStartPu,
       "dspuPuAdminDlcType": dspuPuAdminDlcType,
       "dspuPuAdminDlcUnit": dspuPuAdminDlcUnit,
       "dspuPuAdminDlcPort": dspuPuAdminDlcPort,
       "dspuPuAdminFocalPoint": dspuPuAdminFocalPoint,
       "dspuPuAdminRowStatus": dspuPuAdminRowStatus,
       "dspuPuAdminRemoteAddress": dspuPuAdminRemoteAddress,
       "dspuPuOperTable": dspuPuOperTable,
       "dspuPuOperEntry": dspuPuOperEntry,
       "dspuPuOperIndex": dspuPuOperIndex,
       "dspuPuOperName": dspuPuOperName,
       "dspuPuOperType": dspuPuOperType,
       "dspuPuOperRemoteMacAddress": dspuPuOperRemoteMacAddress,
       "dspuPuOperRemoteSapAddress": dspuPuOperRemoteSapAddress,
       "dspuPuOperLocalSapAddress": dspuPuOperLocalSapAddress,
       "dspuPuOperXid": dspuPuOperXid,
       "dspuPuOperXidFmt": dspuPuOperXidFmt,
       "dspuPuOperWindowSize": dspuPuOperWindowSize,
       "dspuPuOperMaxIframe": dspuPuOperMaxIframe,
       "dspuPuOperLinkRetryCount": dspuPuOperLinkRetryCount,
       "dspuPuOperLinkRetryTimeout": dspuPuOperLinkRetryTimeout,
       "dspuPuOperStartPu": dspuPuOperStartPu,
       "dspuPuOperDlcType": dspuPuOperDlcType,
       "dspuPuOperDlcUnit": dspuPuOperDlcUnit,
       "dspuPuOperDlcPort": dspuPuOperDlcPort,
       "dspuPuOperFocalPoint": dspuPuOperFocalPoint,
       "dspuPuOperState": dspuPuOperState,
       "dspuPuOperFsmState": dspuPuOperFsmState,
       "dspuPuOperStartTime": dspuPuOperStartTime,
       "dspuPuOperLastStateChgTime": dspuPuOperLastStateChgTime,
       "dspuPuOperRemoteAddress": dspuPuOperRemoteAddress,
       "dspuPuStatsTable": dspuPuStatsTable,
       "dspuPuStatsEntry": dspuPuStatsEntry,
       "dspuPuStatsSentBytes": dspuPuStatsSentBytes,
       "dspuPuStatsRcvdBytes": dspuPuStatsRcvdBytes,
       "dspuPuStatsSentFrames": dspuPuStatsSentFrames,
       "dspuPuStatsRcvdFrames": dspuPuStatsRcvdFrames,
       "dspuPuStatsSentNegativeRsps": dspuPuStatsSentNegativeRsps,
       "dspuPuStatsRcvdNegativeRsps": dspuPuStatsRcvdNegativeRsps,
       "dspuPuStatsActiveLus": dspuPuStatsActiveLus,
       "dspuPuStatsInactiveLus": dspuPuStatsInactiveLus,
       "dspuPuStatsBindLus": dspuPuStatsBindLus,
       "dspuPuStatsActivationFailures": dspuPuStatsActivationFailures,
       "dspuPuStatsLastActivationFailureReason": dspuPuStatsLastActivationFailureReason,
       "dspuPuTraps": dspuPuTraps,
       "dspuPuTrapsPrefix": dspuPuTrapsPrefix,
       "newdspuPuStateChangeTrap": newdspuPuStateChangeTrap,
       "newdspuPuActivationFailureTrap": newdspuPuActivationFailureTrap,
       "dspuPuStateChangeTrap": dspuPuStateChangeTrap,
       "dspuPuActivationFailureTrap": dspuPuActivationFailureTrap,
       "dspuLu": dspuLu,
       "dspuLuAdminTable": dspuLuAdminTable,
       "dspuLuAdminEntry": dspuLuAdminEntry,
       "dspuLuAdminLuLocalAddress": dspuLuAdminLuLocalAddress,
       "dspuLuAdminType": dspuLuAdminType,
       "dspuLuAdminPoolClassName": dspuLuAdminPoolClassName,
       "dspuLuAdminPeerPuIndex": dspuLuAdminPeerPuIndex,
       "dspuLuAdminPeerLuLocalAddress": dspuLuAdminPeerLuLocalAddress,
       "dspuLuAdminRowStatus": dspuLuAdminRowStatus,
       "dspuLuOperTable": dspuLuOperTable,
       "dspuLuOperEntry": dspuLuOperEntry,
       "dspuLuOperLuLocalAddress": dspuLuOperLuLocalAddress,
       "dspuLuOperType": dspuLuOperType,
       "dspuLuOperPoolClassName": dspuLuOperPoolClassName,
       "dspuLuOperPeerPuIndex": dspuLuOperPeerPuIndex,
       "dspuLuOperPeerLuLocalAddress": dspuLuOperPeerLuLocalAddress,
       "dspuLuOperState": dspuLuOperState,
       "dspuLuOperFsmState": dspuLuOperFsmState,
       "dspuLuOperSessionState": dspuLuOperSessionState,
       "dspuLuOperLastActivationFailureReason": dspuLuOperLastActivationFailureReason,
       "dspuLuTraps": dspuLuTraps,
       "dspuLuTrapsPrefix": dspuLuTrapsPrefix,
       "newdspuLuStateChangeTrap": newdspuLuStateChangeTrap,
       "dspuLuActivationFailureTrap": dspuLuActivationFailureTrap,
       "dspuLuStateChangeTrap": dspuLuStateChangeTrap,
       "dspuSap": dspuSap,
       "dspuSapTable": dspuSapTable,
       "dspuSapEntry": dspuSapEntry,
       "dspuSapAddress": dspuSapAddress,
       "dspuSapType": dspuSapType,
       "dspuSapDlcType": dspuSapDlcType,
       "dspuSapDlcUnit": dspuSapDlcUnit,
       "dspuSapDlcPort": dspuSapDlcPort,
       "dspuSapOperState": dspuSapOperState,
       "dspuSapRowStatus": dspuSapRowStatus,
       "dspuSapTraps": dspuSapTraps,
       "dspuSapStateChangeTrap": dspuSapStateChangeTrap,
       "ciscoDspuMIBConformance": ciscoDspuMIBConformance,
       "ciscoDspuMIBCompliances": ciscoDspuMIBCompliances,
       "ciscoDspuMIBCompliance": ciscoDspuMIBCompliance,
       "ciscoDspuMIBComplianceV11R01": ciscoDspuMIBComplianceV11R01,
       "ciscoDspuMIBGroups": ciscoDspuMIBGroups,
       "dspuNodeGroup": dspuNodeGroup,
       "dspuPoolClassGroup": dspuPoolClassGroup,
       "dspuPooledLuGroup": dspuPooledLuGroup,
       "dspuPuGroup": dspuPuGroup,
       "dspuLuGroup": dspuLuGroup,
       "dspuSapGroup": dspuSapGroup,
       "dspuPuGroupV11R01": dspuPuGroupV11R01,
       "dspuLuGroupV11R01": dspuLuGroupV11R01}
)
