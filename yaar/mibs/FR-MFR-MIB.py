# SNMP MIB module (FR-MFR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\FR-MFR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:30:00 2026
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
 iso,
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
    "transmission")

(DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TestAndIncr) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TestAndIncr")


# MODULE-IDENTITY

mfrMib = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 47)
)
if mibBuilder.loadTexts:
    mfrMib.setRevisions(
        ("2000-11-30 00:00",)
    )
if mibBuilder.loadTexts:
    mfrMib.setLastUpdated("200011300000Z")
if mibBuilder.loadTexts:
    mfrMib.setOrganization("IETF Frame Relay Service MIB (frnetmib) Working Group")
if mibBuilder.loadTexts:
    mfrMib.setContactInfo("WG Charter: http://www.ietf.org/html.charters/frnetmib-charter.html WG-email: frnetmib@sunroof.eng.sun.com Subscribe: frnetmib-request@sunroof.eng.sun.com Email Archive: ftp://ftp.ietf.org/ietf-mail-archive/frnetmib Chair: Andy Malis Vivace Networks Email: Andy.Malis@vivacenetworks.com WG editor: Prayson Pate Overture Networks Email: prayson.pate@overturenetworks.com Co-author: Bob Lynch Overture Networks EMail: bob.lynch@overturenetworks.com Co-author: Kenneth Rehbehn Megisto Systems, Inc. EMail: krehbehn@megisto.com")
if mibBuilder.loadTexts:
    mfrMib.setDescription("This is the MIB used to control and monitor the multilink frame relay (MFR) function described in FRF.16.")


# Types definitions


# TEXTUAL-CONVENTIONS



class MfrBundleLinkState(TextualConvention, Integer32):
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("mfrBundleLinkStateAddSent", 1),
          ("mfrBundleLinkStateAddRx", 2),
          ("mfrBundleLinkStateAddAckRx", 3),
          ("mfrBundleLinkStateUp", 4),
          ("mfrBundleLinkStateIdlePending", 5),
          ("mfrBundleLinkStateIdle", 6),
          ("mfrBundleLinkStateDown", 7),
          ("mfrBundleLinkStateDownIdle", 8))
    )

    if mibBuilder.loadTexts:
        description = "The possible states for a bundle link, as defined in Annex A of FRF.16."
    if mibBuilder.loadTexts:
        reference = "FRF.16 Annex A"


# MIB Managed Objects in the order of their OIDs

_MfrMibScalarObjects_ObjectIdentity = ObjectIdentity
mfrMibScalarObjects = _MfrMibScalarObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 47, 1)
)
_MfrBundleMaxNumBundles_Type = Integer32
_MfrBundleMaxNumBundles_Object = MibScalar
mfrBundleMaxNumBundles = _MfrBundleMaxNumBundles_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 1, 1),
    _MfrBundleMaxNumBundles_Type()
)
mfrBundleMaxNumBundles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleMaxNumBundles.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleMaxNumBundles.setDescription("This object is used to inform the manager of the maximum number of bundles supported by this device.")
_MfrBundleNextIndex_Type = TestAndIncr
_MfrBundleNextIndex_Object = MibScalar
mfrBundleNextIndex = _MfrBundleNextIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 1, 2),
    _MfrBundleNextIndex_Type()
)
mfrBundleNextIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    mfrBundleNextIndex.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleNextIndex.setReference("RFC 2494")
if mibBuilder.loadTexts:
    mfrBundleNextIndex.setDescription("This object is used to assist the manager in selecting a value for mfrBundleIndex during row creation in the mfrBundleTable. It can also be used to avoid race conditions with multiple managers trying to create rows in the table (see RFC 2494 [RFC2494] for one such alogrithm).")
_MfrMibBundleObjects_ObjectIdentity = ObjectIdentity
mfrMibBundleObjects = _MfrMibBundleObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 47, 2)
)
_MfrBundleTable_Object = MibTable
mfrBundleTable = _MfrBundleTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3)
)
if mibBuilder.loadTexts:
    mfrBundleTable.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleTable.setDescription("The bundle configuration and status table. There is a one-to-one correspondence between a bundle and an interface represented in the ifTable. The following objects of the ifTable have specific meaning for an MFR bundle: ifAdminStatus - the bundle admin status ifOperStatus - the bundle operational status ifSpeed - the current bandwidth of the bundle ifInUcastPkts - the number of frames received on the bundle ifOutUcastPkts - the number of frames transmitted on the bundle ifInErrors - frame (not fragment) errors ifOutErrors - frame (not fragment) errors ")
_MfrBundleEntry_Object = MibTableRow
mfrBundleEntry = _MfrBundleEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1)
)
mfrBundleEntry.setIndexNames(
    (0, "FR-MFR-MIB", "mfrBundleIndex"),
)
if mibBuilder.loadTexts:
    mfrBundleEntry.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleEntry.setDescription("An entry in the bundle table.")


class _MfrBundleIndex_Type(Integer32):
    """Custom type mfrBundleIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MfrBundleIndex_Type.__name__ = "Integer32"
_MfrBundleIndex_Object = MibTableColumn
mfrBundleIndex = _MfrBundleIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 1),
    _MfrBundleIndex_Type()
)
mfrBundleIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mfrBundleIndex.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleIndex.setDescription("The index into the table. While this corresponds to an entry in the ifTable, the value of mfrBundleIndex need not match that of the ifIndex in the ifTable. A manager can use mfrBundleNextIndex to select a unique mfrBundleIndex for creating a new row.")
_MfrBundleIfIndex_Type = InterfaceIndex
_MfrBundleIfIndex_Object = MibTableColumn
mfrBundleIfIndex = _MfrBundleIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 2),
    _MfrBundleIfIndex_Type()
)
mfrBundleIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleIfIndex.setDescription("The value must match an entry in the interface table whose ifType must be set to frf16MfrBundle(163). For example: if the value of mfrBundleIfIndex is 10, then a corresponding entry should be present in the ifTable with an index of 10 and an ifType of 163.")
_MfrBundleRowStatus_Type = RowStatus
_MfrBundleRowStatus_Object = MibTableColumn
mfrBundleRowStatus = _MfrBundleRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 3),
    _MfrBundleRowStatus_Type()
)
mfrBundleRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mfrBundleRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleRowStatus.setReference("RFC 1903")
if mibBuilder.loadTexts:
    mfrBundleRowStatus.setDescription("The mfrBundleRowStatus object allows create, change, and delete operations on bundle entries.")
_MfrBundleNearEndName_Type = SnmpAdminString
_MfrBundleNearEndName_Object = MibTableColumn
mfrBundleNearEndName = _MfrBundleNearEndName_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 4),
    _MfrBundleNearEndName_Type()
)
mfrBundleNearEndName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mfrBundleNearEndName.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleNearEndName.setReference("FRF.16 section 3.4.1")
if mibBuilder.loadTexts:
    mfrBundleNearEndName.setDescription("The configured name of the bundle.")


class _MfrBundleFragmentation_Type(Integer32):
    """Custom type mfrBundleFragmentation based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_MfrBundleFragmentation_Type.__name__ = "Integer32"
_MfrBundleFragmentation_Object = MibTableColumn
mfrBundleFragmentation = _MfrBundleFragmentation_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 5),
    _MfrBundleFragmentation_Type()
)
mfrBundleFragmentation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mfrBundleFragmentation.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleFragmentation.setDescription("Controls whether the bundle performs/accepts fragmentation and re-assembly. The possible values are: enable(1) - Bundle links will fragment frames disable(2) - Bundle links will not fragment frames.")


class _MfrBundleMaxFragSize_Type(Integer32):
    """Custom type mfrBundleMaxFragSize based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 8184),
    )


_MfrBundleMaxFragSize_Type.__name__ = "Integer32"
_MfrBundleMaxFragSize_Object = MibTableColumn
mfrBundleMaxFragSize = _MfrBundleMaxFragSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 6),
    _MfrBundleMaxFragSize_Type()
)
mfrBundleMaxFragSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mfrBundleMaxFragSize.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleMaxFragSize.setUnits("Octets")
if mibBuilder.loadTexts:
    mfrBundleMaxFragSize.setDescription("The maximum fragment size supported. Note that this is only valid if mfrBundleFragmentation is set to enable(1). Zero is not a valid fragment size. A bundle that does not support fragmentation must return this object with a value of -1.")


class _MfrBundleTimerHello_Type(Integer32):
    """Custom type mfrBundleTimerHello based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 180),
    )


_MfrBundleTimerHello_Type.__name__ = "Integer32"
_MfrBundleTimerHello_Object = MibTableColumn
mfrBundleTimerHello = _MfrBundleTimerHello_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 7),
    _MfrBundleTimerHello_Type()
)
mfrBundleTimerHello.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mfrBundleTimerHello.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleTimerHello.setUnits("Seconds")
if mibBuilder.loadTexts:
    mfrBundleTimerHello.setReference("FRF.16 section 4.3.8.1")
if mibBuilder.loadTexts:
    mfrBundleTimerHello.setDescription("The configured MFR Hello Timer value.")


class _MfrBundleTimerAck_Type(Integer32):
    """Custom type mfrBundleTimerAck based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_MfrBundleTimerAck_Type.__name__ = "Integer32"
_MfrBundleTimerAck_Object = MibTableColumn
mfrBundleTimerAck = _MfrBundleTimerAck_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 8),
    _MfrBundleTimerAck_Type()
)
mfrBundleTimerAck.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mfrBundleTimerAck.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleTimerAck.setUnits("Seconds")
if mibBuilder.loadTexts:
    mfrBundleTimerAck.setReference("FRF.16 section 4.3.8.2")
if mibBuilder.loadTexts:
    mfrBundleTimerAck.setDescription("The configured MFR T_ACK value.")


class _MfrBundleCountMaxRetry_Type(Integer32):
    """Custom type mfrBundleCountMaxRetry based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 5),
    )


_MfrBundleCountMaxRetry_Type.__name__ = "Integer32"
_MfrBundleCountMaxRetry_Object = MibTableColumn
mfrBundleCountMaxRetry = _MfrBundleCountMaxRetry_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 9),
    _MfrBundleCountMaxRetry_Type()
)
mfrBundleCountMaxRetry.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mfrBundleCountMaxRetry.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleCountMaxRetry.setReference("FRF.16 section 4.3.8.3")
if mibBuilder.loadTexts:
    mfrBundleCountMaxRetry.setDescription("The MFR N_MAX_RETRY value.")


class _MfrBundleActivationClass_Type(Integer32):
    """Custom type mfrBundleActivationClass based on Integer32"""
    defaultValue = 1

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
        *(("mfrBundleActivationClassA", 1),
          ("mfrBundleActivationClassB", 2),
          ("mfrBundleActivationClassC", 3),
          ("mfrBundleActivationClassD", 4))
    )


_MfrBundleActivationClass_Type.__name__ = "Integer32"
_MfrBundleActivationClass_Object = MibTableColumn
mfrBundleActivationClass = _MfrBundleActivationClass_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 10),
    _MfrBundleActivationClass_Type()
)
mfrBundleActivationClass.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mfrBundleActivationClass.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleActivationClass.setReference("FRF.16 section 4.2.2.1")
if mibBuilder.loadTexts:
    mfrBundleActivationClass.setDescription("Controls the conditions under which the bundle is activated. The following settings are available: mfrBundleActivationClassA(1) - at least one must link up mfrBundleActivationClassB(2) - all links must be up mfrBundleActivationClassC(3) - a certain number must be up. Refer to mfrBundleThreshold for the required number. mfrBundleActivationClassD(4) - custom (implementation specific).")


class _MfrBundleThreshold_Type(Integer32):
    """Custom type mfrBundleThreshold based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_MfrBundleThreshold_Type.__name__ = "Integer32"
_MfrBundleThreshold_Object = MibTableColumn
mfrBundleThreshold = _MfrBundleThreshold_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 11),
    _MfrBundleThreshold_Type()
)
mfrBundleThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mfrBundleThreshold.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleThreshold.setUnits("Bundle Links")
if mibBuilder.loadTexts:
    mfrBundleThreshold.setReference("FRF.16 section 4.2.2.1")
if mibBuilder.loadTexts:
    mfrBundleThreshold.setDescription("Specifies the number of links that must be in operational 'up' state before the bundle will transition to an operational up/active state. If the number of operational 'up' links falls below this value, then the bundle will transition to an inactive state. Note - this is only valid when mfrBundleActivationClass is set to mfrBundleActivationClassC or, depending upon the implementation, to mfrBundleActivationClassD. A bundle that is not set to one of these must return this object with a value of -1.")


class _MfrBundleMaxDiffDelay_Type(Integer32):
    """Custom type mfrBundleMaxDiffDelay based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_MfrBundleMaxDiffDelay_Type.__name__ = "Integer32"
_MfrBundleMaxDiffDelay_Object = MibTableColumn
mfrBundleMaxDiffDelay = _MfrBundleMaxDiffDelay_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 12),
    _MfrBundleMaxDiffDelay_Type()
)
mfrBundleMaxDiffDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mfrBundleMaxDiffDelay.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleMaxDiffDelay.setUnits("Milliseconds")
if mibBuilder.loadTexts:
    mfrBundleMaxDiffDelay.setDescription("The maximum delay difference between the bundle links. A value of -1 indicates that this object does not contain a valid value")


class _MfrBundleSeqNumSize_Type(Integer32):
    """Custom type mfrBundleSeqNumSize based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("seqNumSize12bit", 1),
          ("seqNumSize24bit", 2))
    )


_MfrBundleSeqNumSize_Type.__name__ = "Integer32"
_MfrBundleSeqNumSize_Object = MibTableColumn
mfrBundleSeqNumSize = _MfrBundleSeqNumSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 13),
    _MfrBundleSeqNumSize_Type()
)
mfrBundleSeqNumSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mfrBundleSeqNumSize.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleSeqNumSize.setReference("FRFTC/99-194")
if mibBuilder.loadTexts:
    mfrBundleSeqNumSize.setDescription("Controls whether the standard FRF.12 12-bit sequence number is used or the optional 24-bit sequence number.")


class _MfrBundleMaxBundleLinks_Type(Integer32):
    """Custom type mfrBundleMaxBundleLinks based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MfrBundleMaxBundleLinks_Type.__name__ = "Integer32"
_MfrBundleMaxBundleLinks_Object = MibTableColumn
mfrBundleMaxBundleLinks = _MfrBundleMaxBundleLinks_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 14),
    _MfrBundleMaxBundleLinks_Type()
)
mfrBundleMaxBundleLinks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleMaxBundleLinks.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleMaxBundleLinks.setUnits("Bundle Links")
if mibBuilder.loadTexts:
    mfrBundleMaxBundleLinks.setDescription("The maximum number of bundle links supported for this bundle.")


class _MfrBundleLinksConfigured_Type(Integer32):
    """Custom type mfrBundleLinksConfigured based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MfrBundleLinksConfigured_Type.__name__ = "Integer32"
_MfrBundleLinksConfigured_Object = MibTableColumn
mfrBundleLinksConfigured = _MfrBundleLinksConfigured_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 15),
    _MfrBundleLinksConfigured_Type()
)
mfrBundleLinksConfigured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleLinksConfigured.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleLinksConfigured.setUnits("Bundle Links")
if mibBuilder.loadTexts:
    mfrBundleLinksConfigured.setDescription("The number of links configured for the bundle.")


class _MfrBundleLinksActive_Type(Integer32):
    """Custom type mfrBundleLinksActive based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_MfrBundleLinksActive_Type.__name__ = "Integer32"
_MfrBundleLinksActive_Object = MibTableColumn
mfrBundleLinksActive = _MfrBundleLinksActive_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 16),
    _MfrBundleLinksActive_Type()
)
mfrBundleLinksActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleLinksActive.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleLinksActive.setUnits("Bundle Links")
if mibBuilder.loadTexts:
    mfrBundleLinksActive.setDescription("The number of links that are active.")
_MfrBundleBandwidth_Type = Integer32
_MfrBundleBandwidth_Object = MibTableColumn
mfrBundleBandwidth = _MfrBundleBandwidth_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 17),
    _MfrBundleBandwidth_Type()
)
mfrBundleBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleBandwidth.setUnits("Bits/Sec")
if mibBuilder.loadTexts:
    mfrBundleBandwidth.setDescription("The amount of available bandwidth on the bundle")
_MfrBundleFarEndName_Type = SnmpAdminString
_MfrBundleFarEndName_Object = MibTableColumn
mfrBundleFarEndName = _MfrBundleFarEndName_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 18),
    _MfrBundleFarEndName_Type()
)
mfrBundleFarEndName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleFarEndName.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleFarEndName.setReference("FRF.16 section 3.4.1")
if mibBuilder.loadTexts:
    mfrBundleFarEndName.setDescription("Name of the bundle received from the far end.")
_MfrBundleResequencingErrors_Type = Counter32
_MfrBundleResequencingErrors_Object = MibTableColumn
mfrBundleResequencingErrors = _MfrBundleResequencingErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 3, 1, 19),
    _MfrBundleResequencingErrors_Type()
)
mfrBundleResequencingErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleResequencingErrors.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleResequencingErrors.setUnits("Error Events")
if mibBuilder.loadTexts:
    mfrBundleResequencingErrors.setDescription("A count of the number of resequencing errors. Each event may correspond to multiple lost frames. Example: Say sequence number 56, 59 and 60 is received for DLCI 100. It is decided by some means that sequence 57 and 58 is lost. This counter should then be incremented by ONE, even though two frames were lost.")
_MfrBundleIfIndexMappingTable_Object = MibTable
mfrBundleIfIndexMappingTable = _MfrBundleIfIndexMappingTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 4)
)
if mibBuilder.loadTexts:
    mfrBundleIfIndexMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleIfIndexMappingTable.setDescription("A table mapping the values of ifIndex to the mfrBundleIndex. This is required in order to find the mfrBundleIndex given an ifIndex. The mapping of mfrBundleIndex to ifIndex is provided by the mfrBundleIfIndex entry in the mfrBundleTable.")
_MfrBundleIfIndexMappingEntry_Object = MibTableRow
mfrBundleIfIndexMappingEntry = _MfrBundleIfIndexMappingEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 4, 1)
)
mfrBundleIfIndexMappingEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    mfrBundleIfIndexMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleIfIndexMappingEntry.setDescription("Each row describes one ifIndex to mfrBundleIndex mapping.")


class _MfrBundleIfIndexMappingIndex_Type(Integer32):
    """Custom type mfrBundleIfIndexMappingIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MfrBundleIfIndexMappingIndex_Type.__name__ = "Integer32"
_MfrBundleIfIndexMappingIndex_Object = MibTableColumn
mfrBundleIfIndexMappingIndex = _MfrBundleIfIndexMappingIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 2, 4, 1, 2),
    _MfrBundleIfIndexMappingIndex_Type()
)
mfrBundleIfIndexMappingIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleIfIndexMappingIndex.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleIfIndexMappingIndex.setDescription("The mfrBundleIndex of the given ifIndex.")
_MfrMibBundleLinkObjects_ObjectIdentity = ObjectIdentity
mfrMibBundleLinkObjects = _MfrMibBundleLinkObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 47, 3)
)
_MfrBundleLinkTable_Object = MibTable
mfrBundleLinkTable = _MfrBundleLinkTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 3, 1)
)
if mibBuilder.loadTexts:
    mfrBundleLinkTable.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleLinkTable.setDescription("The bundle link configuration and status table. There is a one-to-one correspondence between a bundle link and a physical interface represented in the ifTable. The ifIndex of the physical interface is used to index the bundle link table, and to create rows. The following objects of the ifTable have specific meaning for an MFR bundle link: ifAdminStatus - the bundle link admin status ifOperStatus - the bundle link operational status ifSpeed - the bandwidth of the bundle link interface ifInUcastPkts - the number of frames received on the bundle link ifOutUcastPkts - the number of frames transmitted on the bundle link ifInErrors - frame and fragment errors ifOutErrors - frame and fragment errors")
_MfrBundleLinkEntry_Object = MibTableRow
mfrBundleLinkEntry = _MfrBundleLinkEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 3, 1, 1)
)
mfrBundleLinkEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    mfrBundleLinkEntry.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleLinkEntry.setDescription("An entry in the bundle link table.")
_MfrBundleLinkRowStatus_Type = RowStatus
_MfrBundleLinkRowStatus_Object = MibTableColumn
mfrBundleLinkRowStatus = _MfrBundleLinkRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 3, 1, 1, 1),
    _MfrBundleLinkRowStatus_Type()
)
mfrBundleLinkRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mfrBundleLinkRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleLinkRowStatus.setDescription("The mfrBundleLinkRowStatus object allows create, change, and delete operations on mfrBundleLink entries. The create operation must fail if no physical interface is associated with the bundle link.")


class _MfrBundleLinkConfigBundleIndex_Type(Integer32):
    """Custom type mfrBundleLinkConfigBundleIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MfrBundleLinkConfigBundleIndex_Type.__name__ = "Integer32"
_MfrBundleLinkConfigBundleIndex_Object = MibTableColumn
mfrBundleLinkConfigBundleIndex = _MfrBundleLinkConfigBundleIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 3, 1, 1, 2),
    _MfrBundleLinkConfigBundleIndex_Type()
)
mfrBundleLinkConfigBundleIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mfrBundleLinkConfigBundleIndex.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleLinkConfigBundleIndex.setDescription("The mfrBundleLinkConfigBundleIndex object allows the manager to control the bundle to which the bundle link is assigned. If no value were in this field, then the bundle would remain in NOT_READY rowStatus and be unable to go to active. With an appropriate mfrBundleIndex in this field, then we could put the mfrBundleLink row in NOT_IN_SERVICE or ACTIVE rowStatus.")
_MfrBundleLinkNearEndName_Type = SnmpAdminString
_MfrBundleLinkNearEndName_Object = MibTableColumn
mfrBundleLinkNearEndName = _MfrBundleLinkNearEndName_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 3, 1, 1, 3),
    _MfrBundleLinkNearEndName_Type()
)
mfrBundleLinkNearEndName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mfrBundleLinkNearEndName.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleLinkNearEndName.setDescription("The configured bundle link name that is sent to the far end.")
_MfrBundleLinkState_Type = MfrBundleLinkState
_MfrBundleLinkState_Object = MibTableColumn
mfrBundleLinkState = _MfrBundleLinkState_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 3, 1, 1, 4),
    _MfrBundleLinkState_Type()
)
mfrBundleLinkState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleLinkState.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleLinkState.setReference("FRF.16 Annex A")
if mibBuilder.loadTexts:
    mfrBundleLinkState.setDescription("Current bundle link state as defined by the MFR protocol described in Annex A of FRF.16.")
_MfrBundleLinkFarEndName_Type = SnmpAdminString
_MfrBundleLinkFarEndName_Object = MibTableColumn
mfrBundleLinkFarEndName = _MfrBundleLinkFarEndName_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 3, 1, 1, 5),
    _MfrBundleLinkFarEndName_Type()
)
mfrBundleLinkFarEndName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleLinkFarEndName.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleLinkFarEndName.setReference("FRF.16 section 3.4.2")
if mibBuilder.loadTexts:
    mfrBundleLinkFarEndName.setDescription("Name of bundle link received from far end.")
_MfrBundleLinkFarEndBundleName_Type = SnmpAdminString
_MfrBundleLinkFarEndBundleName_Object = MibTableColumn
mfrBundleLinkFarEndBundleName = _MfrBundleLinkFarEndBundleName_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 3, 1, 1, 6),
    _MfrBundleLinkFarEndBundleName_Type()
)
mfrBundleLinkFarEndBundleName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleLinkFarEndBundleName.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleLinkFarEndBundleName.setReference("FRF.16 section 3.4.1")
if mibBuilder.loadTexts:
    mfrBundleLinkFarEndBundleName.setDescription("Name of far end bundle for this link received from far end.")


class _MfrBundleLinkDelay_Type(Integer32):
    """Custom type mfrBundleLinkDelay based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_MfrBundleLinkDelay_Type.__name__ = "Integer32"
_MfrBundleLinkDelay_Object = MibTableColumn
mfrBundleLinkDelay = _MfrBundleLinkDelay_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 3, 1, 1, 7),
    _MfrBundleLinkDelay_Type()
)
mfrBundleLinkDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleLinkDelay.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleLinkDelay.setUnits("Milliseconds")
if mibBuilder.loadTexts:
    mfrBundleLinkDelay.setReference("FRF.16 section 3.4.4")
if mibBuilder.loadTexts:
    mfrBundleLinkDelay.setDescription("Current round-trip delay for this bundle link. The value -1 is returned when an implementation does not support measurement of the bundle link delay.")
_MfrBundleLinkFramesControlTx_Type = Counter32
_MfrBundleLinkFramesControlTx_Object = MibTableColumn
mfrBundleLinkFramesControlTx = _MfrBundleLinkFramesControlTx_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 3, 1, 1, 8),
    _MfrBundleLinkFramesControlTx_Type()
)
mfrBundleLinkFramesControlTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleLinkFramesControlTx.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleLinkFramesControlTx.setUnits("Frames")
if mibBuilder.loadTexts:
    mfrBundleLinkFramesControlTx.setReference("FRF.16 section 3.2")
if mibBuilder.loadTexts:
    mfrBundleLinkFramesControlTx.setDescription("Number of MFR control frames sent.")
_MfrBundleLinkFramesControlRx_Type = Counter32
_MfrBundleLinkFramesControlRx_Object = MibTableColumn
mfrBundleLinkFramesControlRx = _MfrBundleLinkFramesControlRx_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 3, 1, 1, 9),
    _MfrBundleLinkFramesControlRx_Type()
)
mfrBundleLinkFramesControlRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleLinkFramesControlRx.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleLinkFramesControlRx.setUnits("Frames")
if mibBuilder.loadTexts:
    mfrBundleLinkFramesControlRx.setReference("FRF.16 section 3.2")
if mibBuilder.loadTexts:
    mfrBundleLinkFramesControlRx.setDescription("Number of valid MFR control frames received.")
_MfrBundleLinkFramesControlInvalid_Type = Counter32
_MfrBundleLinkFramesControlInvalid_Object = MibTableColumn
mfrBundleLinkFramesControlInvalid = _MfrBundleLinkFramesControlInvalid_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 3, 1, 1, 10),
    _MfrBundleLinkFramesControlInvalid_Type()
)
mfrBundleLinkFramesControlInvalid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleLinkFramesControlInvalid.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleLinkFramesControlInvalid.setUnits("Frames")
if mibBuilder.loadTexts:
    mfrBundleLinkFramesControlInvalid.setReference("FRF.16 section 3.2")
if mibBuilder.loadTexts:
    mfrBundleLinkFramesControlInvalid.setDescription("The number of invalid MFR control frames received.")
_MfrBundleLinkTimerExpiredCount_Type = Counter32
_MfrBundleLinkTimerExpiredCount_Object = MibTableColumn
mfrBundleLinkTimerExpiredCount = _MfrBundleLinkTimerExpiredCount_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 3, 1, 1, 11),
    _MfrBundleLinkTimerExpiredCount_Type()
)
mfrBundleLinkTimerExpiredCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleLinkTimerExpiredCount.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleLinkTimerExpiredCount.setUnits("Timer Expiration Events")
if mibBuilder.loadTexts:
    mfrBundleLinkTimerExpiredCount.setReference("FRF.16 section 4.3.8.1 and 4.3.8.2")
if mibBuilder.loadTexts:
    mfrBundleLinkTimerExpiredCount.setDescription("Number of times the T_HELLO or T_ACK timers expired.")
_MfrBundleLinkLoopbackSuspected_Type = Counter32
_MfrBundleLinkLoopbackSuspected_Object = MibTableColumn
mfrBundleLinkLoopbackSuspected = _MfrBundleLinkLoopbackSuspected_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 3, 1, 1, 12),
    _MfrBundleLinkLoopbackSuspected_Type()
)
mfrBundleLinkLoopbackSuspected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleLinkLoopbackSuspected.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleLinkLoopbackSuspected.setUnits("Loopback Suspected Events")
if mibBuilder.loadTexts:
    mfrBundleLinkLoopbackSuspected.setReference("FRF.16 section 4.3.7")
if mibBuilder.loadTexts:
    mfrBundleLinkLoopbackSuspected.setDescription("The number of times a loopback has been suspected (based upon the use of magic numbers).")
_MfrBundleLinkUnexpectedSequence_Type = Counter32
_MfrBundleLinkUnexpectedSequence_Object = MibTableColumn
mfrBundleLinkUnexpectedSequence = _MfrBundleLinkUnexpectedSequence_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 3, 1, 1, 13),
    _MfrBundleLinkUnexpectedSequence_Type()
)
mfrBundleLinkUnexpectedSequence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleLinkUnexpectedSequence.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleLinkUnexpectedSequence.setUnits("Frames")
if mibBuilder.loadTexts:
    mfrBundleLinkUnexpectedSequence.setReference("FRF.16 section 4.2.3.2")
if mibBuilder.loadTexts:
    mfrBundleLinkUnexpectedSequence.setDescription("The number of data MFR frames discarded because the sequence number of the frame for a DLCI was less than (delayed frame) or equal to (duplicate frame) the one expected for that DLCI. Example: Say frames with sequence numbers 56, 58, 59 is received for DLCI 100. While waiting for sequence number 57 another frame with sequence number 58 arrives. Frame 58 is discarded and the counter is incremented.")
_MfrBundleLinkMismatch_Type = Counter32
_MfrBundleLinkMismatch_Object = MibTableColumn
mfrBundleLinkMismatch = _MfrBundleLinkMismatch_Object(
    (1, 3, 6, 1, 2, 1, 10, 47, 3, 1, 1, 14),
    _MfrBundleLinkMismatch_Type()
)
mfrBundleLinkMismatch.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mfrBundleLinkMismatch.setStatus("current")
if mibBuilder.loadTexts:
    mfrBundleLinkMismatch.setUnits("Bundle Name Mismatch Events")
if mibBuilder.loadTexts:
    mfrBundleLinkMismatch.setReference("FRF.16 section 4.3.2.4")
if mibBuilder.loadTexts:
    mfrBundleLinkMismatch.setDescription("The number of times that the unit has been notified by the remote peer that the bundle name is inconsistent with other bundle links attached to the far-end bundle.")
_MfrMibTraps_ObjectIdentity = ObjectIdentity
mfrMibTraps = _MfrMibTraps_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 47, 4)
)
_MfrMibTrapsPrefix_ObjectIdentity = ObjectIdentity
mfrMibTrapsPrefix = _MfrMibTrapsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 47, 4, 0)
)
_MfrMibConformance_ObjectIdentity = ObjectIdentity
mfrMibConformance = _MfrMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 47, 5)
)
_MfrMibGroups_ObjectIdentity = ObjectIdentity
mfrMibGroups = _MfrMibGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 47, 5, 1)
)
_MfrMibCompliances_ObjectIdentity = ObjectIdentity
mfrMibCompliances = _MfrMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 47, 5, 2)
)

# Managed Objects groups

mfrMibBundleGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 47, 5, 1, 1)
)
mfrMibBundleGroup.setObjects(
      *(("FR-MFR-MIB", "mfrBundleMaxNumBundles"),
        ("FR-MFR-MIB", "mfrBundleNextIndex"),
        ("FR-MFR-MIB", "mfrBundleIfIndex"),
        ("FR-MFR-MIB", "mfrBundleRowStatus"),
        ("FR-MFR-MIB", "mfrBundleNearEndName"),
        ("FR-MFR-MIB", "mfrBundleFragmentation"),
        ("FR-MFR-MIB", "mfrBundleMaxFragSize"),
        ("FR-MFR-MIB", "mfrBundleTimerHello"),
        ("FR-MFR-MIB", "mfrBundleTimerAck"),
        ("FR-MFR-MIB", "mfrBundleCountMaxRetry"),
        ("FR-MFR-MIB", "mfrBundleActivationClass"),
        ("FR-MFR-MIB", "mfrBundleThreshold"),
        ("FR-MFR-MIB", "mfrBundleMaxDiffDelay"),
        ("FR-MFR-MIB", "mfrBundleMaxBundleLinks"),
        ("FR-MFR-MIB", "mfrBundleLinksConfigured"),
        ("FR-MFR-MIB", "mfrBundleLinksActive"),
        ("FR-MFR-MIB", "mfrBundleBandwidth"),
        ("FR-MFR-MIB", "mfrBundleSeqNumSize"),
        ("FR-MFR-MIB", "mfrBundleFarEndName"),
        ("FR-MFR-MIB", "mfrBundleResequencingErrors"),
        ("FR-MFR-MIB", "mfrBundleIfIndexMappingIndex"))
)
if mibBuilder.loadTexts:
    mfrMibBundleGroup.setStatus("current")
if mibBuilder.loadTexts:
    mfrMibBundleGroup.setDescription("Group of objects describing bundles.")

mfrMibBundleLinkGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 47, 5, 1, 2)
)
mfrMibBundleLinkGroup.setObjects(
      *(("FR-MFR-MIB", "mfrBundleLinkRowStatus"),
        ("FR-MFR-MIB", "mfrBundleLinkConfigBundleIndex"),
        ("FR-MFR-MIB", "mfrBundleLinkNearEndName"),
        ("FR-MFR-MIB", "mfrBundleLinkState"),
        ("FR-MFR-MIB", "mfrBundleLinkFarEndName"),
        ("FR-MFR-MIB", "mfrBundleLinkFarEndBundleName"),
        ("FR-MFR-MIB", "mfrBundleLinkDelay"),
        ("FR-MFR-MIB", "mfrBundleLinkFramesControlTx"),
        ("FR-MFR-MIB", "mfrBundleLinkFramesControlRx"),
        ("FR-MFR-MIB", "mfrBundleLinkFramesControlInvalid"),
        ("FR-MFR-MIB", "mfrBundleLinkTimerExpiredCount"),
        ("FR-MFR-MIB", "mfrBundleLinkLoopbackSuspected"),
        ("FR-MFR-MIB", "mfrBundleLinkUnexpectedSequence"),
        ("FR-MFR-MIB", "mfrBundleLinkMismatch"))
)
if mibBuilder.loadTexts:
    mfrMibBundleLinkGroup.setStatus("current")
if mibBuilder.loadTexts:
    mfrMibBundleLinkGroup.setDescription("Group of objects describing bundle links.")


# Notification objects

mfrMibTrapBundleLinkMismatch = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 47, 4, 0, 1)
)
mfrMibTrapBundleLinkMismatch.setObjects(
      *(("FR-MFR-MIB", "mfrBundleNearEndName"),
        ("FR-MFR-MIB", "mfrBundleFarEndName"),
        ("FR-MFR-MIB", "mfrBundleLinkNearEndName"),
        ("FR-MFR-MIB", "mfrBundleLinkFarEndName"),
        ("FR-MFR-MIB", "mfrBundleLinkFarEndBundleName"))
)
if mibBuilder.loadTexts:
    mfrMibTrapBundleLinkMismatch.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mfrMibTrapBundleLinkMismatch.setDescription("This trap indicates that a bundle link mismatch has been detected. The following objects are reported: mfrBundleNearEndName: configured name of near end bundle mfrBundleFarEndName: previously reported name of far end bundle mfrBundleLinkNearEndName: configured name of near end bundle mfrBundleLinkFarEndName: reported name of far end bundle mfrBundleLinkFarEndBundleName: currently reported name of far end bundle Note: that the configured items may have been configured automatically. Note: The mfrBundleLinkMismatch counter is incremented when the trap is sent.")


# Notifications groups

mfrMibTrapGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 10, 47, 5, 1, 3)
)
mfrMibTrapGroup.setObjects(
    ("FR-MFR-MIB", "mfrMibTrapBundleLinkMismatch")
)
if mibBuilder.loadTexts:
    mfrMibTrapGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mfrMibTrapGroup.setDescription("Group of objects describing notifications (traps).")


# Agent capabilities


# Module compliance

mfrMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 47, 5, 2, 1)
)
mfrMibCompliance.setObjects(
      *(("FR-MFR-MIB", "mfrMibBundleGroup"),
        ("FR-MFR-MIB", "mfrMibBundleLinkGroup"),
        ("FR-MFR-MIB", "mfrMibTrapGroup"))
)
if mibBuilder.loadTexts:
    mfrMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mfrMibCompliance.setDescription("The compliance statement for equipment that implements the FRF16 MIB. All of the current groups are mandatory, but a number of objects may be read-only if the implementation does not allow configuration.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "FR-MFR-MIB",
    **{"MfrBundleLinkState": MfrBundleLinkState,
       "mfrMib": mfrMib,
       "mfrMibScalarObjects": mfrMibScalarObjects,
       "mfrBundleMaxNumBundles": mfrBundleMaxNumBundles,
       "mfrBundleNextIndex": mfrBundleNextIndex,
       "mfrMibBundleObjects": mfrMibBundleObjects,
       "mfrBundleTable": mfrBundleTable,
       "mfrBundleEntry": mfrBundleEntry,
       "mfrBundleIndex": mfrBundleIndex,
       "mfrBundleIfIndex": mfrBundleIfIndex,
       "mfrBundleRowStatus": mfrBundleRowStatus,
       "mfrBundleNearEndName": mfrBundleNearEndName,
       "mfrBundleFragmentation": mfrBundleFragmentation,
       "mfrBundleMaxFragSize": mfrBundleMaxFragSize,
       "mfrBundleTimerHello": mfrBundleTimerHello,
       "mfrBundleTimerAck": mfrBundleTimerAck,
       "mfrBundleCountMaxRetry": mfrBundleCountMaxRetry,
       "mfrBundleActivationClass": mfrBundleActivationClass,
       "mfrBundleThreshold": mfrBundleThreshold,
       "mfrBundleMaxDiffDelay": mfrBundleMaxDiffDelay,
       "mfrBundleSeqNumSize": mfrBundleSeqNumSize,
       "mfrBundleMaxBundleLinks": mfrBundleMaxBundleLinks,
       "mfrBundleLinksConfigured": mfrBundleLinksConfigured,
       "mfrBundleLinksActive": mfrBundleLinksActive,
       "mfrBundleBandwidth": mfrBundleBandwidth,
       "mfrBundleFarEndName": mfrBundleFarEndName,
       "mfrBundleResequencingErrors": mfrBundleResequencingErrors,
       "mfrBundleIfIndexMappingTable": mfrBundleIfIndexMappingTable,
       "mfrBundleIfIndexMappingEntry": mfrBundleIfIndexMappingEntry,
       "mfrBundleIfIndexMappingIndex": mfrBundleIfIndexMappingIndex,
       "mfrMibBundleLinkObjects": mfrMibBundleLinkObjects,
       "mfrBundleLinkTable": mfrBundleLinkTable,
       "mfrBundleLinkEntry": mfrBundleLinkEntry,
       "mfrBundleLinkRowStatus": mfrBundleLinkRowStatus,
       "mfrBundleLinkConfigBundleIndex": mfrBundleLinkConfigBundleIndex,
       "mfrBundleLinkNearEndName": mfrBundleLinkNearEndName,
       "mfrBundleLinkState": mfrBundleLinkState,
       "mfrBundleLinkFarEndName": mfrBundleLinkFarEndName,
       "mfrBundleLinkFarEndBundleName": mfrBundleLinkFarEndBundleName,
       "mfrBundleLinkDelay": mfrBundleLinkDelay,
       "mfrBundleLinkFramesControlTx": mfrBundleLinkFramesControlTx,
       "mfrBundleLinkFramesControlRx": mfrBundleLinkFramesControlRx,
       "mfrBundleLinkFramesControlInvalid": mfrBundleLinkFramesControlInvalid,
       "mfrBundleLinkTimerExpiredCount": mfrBundleLinkTimerExpiredCount,
       "mfrBundleLinkLoopbackSuspected": mfrBundleLinkLoopbackSuspected,
       "mfrBundleLinkUnexpectedSequence": mfrBundleLinkUnexpectedSequence,
       "mfrBundleLinkMismatch": mfrBundleLinkMismatch,
       "mfrMibTraps": mfrMibTraps,
       "mfrMibTrapsPrefix": mfrMibTrapsPrefix,
       "mfrMibTrapBundleLinkMismatch": mfrMibTrapBundleLinkMismatch,
       "mfrMibConformance": mfrMibConformance,
       "mfrMibGroups": mfrMibGroups,
       "mfrMibBundleGroup": mfrMibBundleGroup,
       "mfrMibBundleLinkGroup": mfrMibBundleLinkGroup,
       "mfrMibTrapGroup": mfrMibTrapGroup,
       "mfrMibCompliances": mfrMibCompliances,
       "mfrMibCompliance": mfrMibCompliance}
)
