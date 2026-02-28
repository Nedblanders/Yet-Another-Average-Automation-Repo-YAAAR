# SNMP MIB module (CISCO-VISM-CAS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VISM-CAS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:12:03 2026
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

ciscoVismCasMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 88)
)
if mibBuilder.loadTexts:
    ciscoVismCasMIB.setRevisions(
        ("2003-07-16 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoVismCasMIB.setLastUpdated("200307160000Z")
if mibBuilder.loadTexts:
    ciscoVismCasMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVismCasMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoVismCasMIB.setDescription("The MIB module contain the CAS backhaul feature in VISM")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_VismCasGrp_ObjectIdentity = ObjectIdentity
vismCasGrp = _VismCasGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8)
)
_VismCasVariantTable_Object = MibTable
vismCasVariantTable = _VismCasVariantTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 1)
)
if mibBuilder.loadTexts:
    vismCasVariantTable.setStatus("current")
if mibBuilder.loadTexts:
    vismCasVariantTable.setDescription("This table contains configuration information about different CAS variants. ")
_VismCasVariantEntry_Object = MibTableRow
vismCasVariantEntry = _VismCasVariantEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 1, 1)
)
vismCasVariantEntry.setIndexNames(
    (0, "CISCO-VISM-CAS-MIB", "vismCasVariantName"),
)
if mibBuilder.loadTexts:
    vismCasVariantEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismCasVariantEntry.setDescription("An entry in the vismCasVariantTable. Each entry consists of configuration information for a specific CAS variant. An entry may be created by specifying vismCasVariantName, and vismCasFileName. Upon the creation of the table entry, the file specified by vismCasFileName will be downloaded and the CAS finite state machine will be initialized based on the information contained in this file. ")
_VismCasVariantName_Type = DisplayString
_VismCasVariantName_Object = MibTableColumn
vismCasVariantName = _VismCasVariantName_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 1, 1, 1),
    _VismCasVariantName_Type()
)
vismCasVariantName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismCasVariantName.setStatus("current")
if mibBuilder.loadTexts:
    vismCasVariantName.setDescription("This object is a string identifier for the CAS variant. It is used as index to the table. The maximum length allowed is 64 bytes. ")


class _VismCasFileName_Type(DisplayString):
    """Custom type vismCasFileName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 64),
    )


_VismCasFileName_Type.__name__ = "DisplayString"
_VismCasFileName_Object = MibTableColumn
vismCasFileName = _VismCasFileName_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 1, 1, 2),
    _VismCasFileName_Type()
)
vismCasFileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismCasFileName.setStatus("current")
if mibBuilder.loadTexts:
    vismCasFileName.setDescription("This object gives the name of the file which contains the signal definition and the Finite State Machine definition for the CAS variant. The name is supplied during the creation of the table entry. Modifying the value of this object is not allowed. Upon the creation of the table entry, the file will be downloaded from a tftp server configured in the vismTftpServerDn object and the CAS finite state machine will be initialized based on the information contained in this file. This object must be provided in order to create en entry in this table. ")


class _VismCasTRinging_Type(Integer32):
    """Custom type vismCasTRinging based on Integer32"""
    defaultValue = 180

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 600),
    )


_VismCasTRinging_Type.__name__ = "Integer32"
_VismCasTRinging_Object = MibTableColumn
vismCasTRinging = _VismCasTRinging_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 1, 1, 3),
    _VismCasTRinging_Type()
)
vismCasTRinging.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismCasTRinging.setStatus("deprecated")
if mibBuilder.loadTexts:
    vismCasTRinging.setDescription(" This object gives the ringing time in seconds for the Cas Variant. The ringing will be on until this timer expires or until an off hook is received. ")


class _VismCasDigitMethod_Type(Integer32):
    """Custom type vismCasDigitMethod based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("mf", 1),
          ("dtmf", 2))
    )


_VismCasDigitMethod_Type.__name__ = "Integer32"
_VismCasDigitMethod_Object = MibTableColumn
vismCasDigitMethod = _VismCasDigitMethod_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 1, 1, 4),
    _VismCasDigitMethod_Type()
)
vismCasDigitMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismCasDigitMethod.setStatus("current")
if mibBuilder.loadTexts:
    vismCasDigitMethod.setDescription(" The default digit method to be used for digit collection. If the digit method can not be derived from the digit map specified by the call agent in the XGCP message, this digit method will be used. ")


class _VismCasInterdigitTpart_Type(Integer32):
    """Custom type vismCasInterdigitTpart based on Integer32"""
    defaultValue = 16

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 10000),
    )


_VismCasInterdigitTpart_Type.__name__ = "Integer32"
_VismCasInterdigitTpart_Object = MibTableColumn
vismCasInterdigitTpart = _VismCasInterdigitTpart_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 1, 1, 5),
    _VismCasInterdigitTpart_Type()
)
vismCasInterdigitTpart.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismCasInterdigitTpart.setStatus("current")
if mibBuilder.loadTexts:
    vismCasInterdigitTpart.setDescription(" This object represents the partial dial timing in seconds and is used along with a digit map as the inter-digit timer. The timer is not started untill the first digit is entered, and the timer is restarted after each new digit is entered untill either a digit map match or mismatch occurs. ")


class _VismCasInterdigitTcrit_Type(Integer32):
    """Custom type vismCasInterdigitTcrit based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10000),
    )


_VismCasInterdigitTcrit_Type.__name__ = "Integer32"
_VismCasInterdigitTcrit_Object = MibTableColumn
vismCasInterdigitTcrit = _VismCasInterdigitTcrit_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 1, 1, 6),
    _VismCasInterdigitTcrit_Type()
)
vismCasInterdigitTcrit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismCasInterdigitTcrit.setStatus("current")
if mibBuilder.loadTexts:
    vismCasInterdigitTcrit.setDescription(" This object represents the critical timing in seconds. If used along with a digit map, the timer is started when the last digit is received. i.e and when no more digits are required for a digit map match. After this timer expires, the digit map match is assumed to be complete. If used without a digit map, the timer is started immediately and cancelled (but not restarted) as soon as a digit is entered. ")


class _VismCasInterdigitTMF_Type(Integer32):
    """Custom type vismCasInterdigitTMF based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_VismCasInterdigitTMF_Type.__name__ = "Integer32"
_VismCasInterdigitTMF_Object = MibTableColumn
vismCasInterdigitTMF = _VismCasInterdigitTMF_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 1, 1, 7),
    _VismCasInterdigitTMF_Type()
)
vismCasInterdigitTMF.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismCasInterdigitTMF.setStatus("current")
if mibBuilder.loadTexts:
    vismCasInterdigitTMF.setDescription("This object represents the interdigit timeout value for MF digits. The timeout value is in seconds. ")


class _VismCasVariantState_Type(Integer32):
    """Custom type vismCasVariantState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notConfigured", 1),
          ("configInProgress", 2),
          ("configured", 3))
    )


_VismCasVariantState_Type.__name__ = "Integer32"
_VismCasVariantState_Object = MibTableColumn
vismCasVariantState = _VismCasVariantState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 1, 1, 8),
    _VismCasVariantState_Type()
)
vismCasVariantState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismCasVariantState.setStatus("current")
if mibBuilder.loadTexts:
    vismCasVariantState.setDescription("This variable indicates the configuration status of the CAS variant. When the table entry is created, downloading of the file will be initiated and the state will be set to configInProgress. Once the file is successfully downloaded and the CAS finite state machine successfully initialized, the state will be set to configured. If the initialization fails, the state will be set to notConfigured. ")


class _VismCasRowStatus_Type(Integer32):
    """Custom type vismCasRowStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              4,
              6)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("createAndGo", 4),
          ("destroy", 6))
    )


_VismCasRowStatus_Type.__name__ = "Integer32"
_VismCasRowStatus_Object = MibTableColumn
vismCasRowStatus = _VismCasRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 1, 1, 9),
    _VismCasRowStatus_Type()
)
vismCasRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismCasRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vismCasRowStatus.setDescription("This variable allows to add, delete or modify the entry for a CAS variant. createAndGo: Use this to add an entry in this table, provided the vismCasVariantName and vismCasFileName MIB objects are available to be set. active: This values is returned, once the row is created destroy: Use this to delete an entry from this table. ")


class _VismCasCountryCode_Type(DisplayString):
    """Custom type vismCasCountryCode based on DisplayString"""
    defaultValue = OctetString("US")

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 2),
    )


_VismCasCountryCode_Type.__name__ = "DisplayString"
_VismCasCountryCode_Object = MibTableColumn
vismCasCountryCode = _VismCasCountryCode_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 1, 1, 10),
    _VismCasCountryCode_Type()
)
vismCasCountryCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismCasCountryCode.setStatus("deprecated")
if mibBuilder.loadTexts:
    vismCasCountryCode.setDescription(" Represents a case-insensitive 2-letter country code taken from ISO-3166. ")


class _VismCasVariantSource_Type(Integer32):
    """Custom type vismCasVariantSource based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unspecified", 1),
          ("internal", 2),
          ("external", 3))
    )


_VismCasVariantSource_Type.__name__ = "Integer32"
_VismCasVariantSource_Object = MibTableColumn
vismCasVariantSource = _VismCasVariantSource_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 1, 1, 11),
    _VismCasVariantSource_Type()
)
vismCasVariantSource.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismCasVariantSource.setStatus("current")
if mibBuilder.loadTexts:
    vismCasVariantSource.setDescription("This object specifies where the file defining this CAS variant resides. 1. Unspecified. This value indicates that the location of the file is not specified here. In this case, the location is determined based on whether the TFTP server domain is defined on VISM. The file is built into the firmware if no tftp domain is defined on VISM and resides on the TFTP server if a TFTP domain is defined on VISM. 2. Internal. Indicates that the file is built into the firmware. 3. External. Indicates that the file resides on the TFTP server configured on VISM. ")
_VismCasXgcpVariantTable_Object = MibTable
vismCasXgcpVariantTable = _VismCasXgcpVariantTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 2)
)
if mibBuilder.loadTexts:
    vismCasXgcpVariantTable.setStatus("current")
if mibBuilder.loadTexts:
    vismCasXgcpVariantTable.setDescription(" An entry in this table is implicitly created/deleted when an entry in vismCasVariantTable is created/deleted in switching mode .")
_VismCasXgcpVariantEntry_Object = MibTableRow
vismCasXgcpVariantEntry = _VismCasXgcpVariantEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 2, 1)
)
vismCasXgcpVariantEntry.setIndexNames(
    (0, "CISCO-VISM-CAS-MIB", "vismCasXgcpVariantName"),
)
if mibBuilder.loadTexts:
    vismCasXgcpVariantEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismCasXgcpVariantEntry.setDescription("An entry in the vismCasXgcpVariantTable. ")
_VismCasXgcpVariantName_Type = DisplayString
_VismCasXgcpVariantName_Object = MibTableColumn
vismCasXgcpVariantName = _VismCasXgcpVariantName_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 2, 1, 1),
    _VismCasXgcpVariantName_Type()
)
vismCasXgcpVariantName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismCasXgcpVariantName.setStatus("current")
if mibBuilder.loadTexts:
    vismCasXgcpVariantName.setDescription(" This object is a string identifier for the CAS variant. It is used as index to the table. ")
_VismCasXgcpFileName_Type = DisplayString
_VismCasXgcpFileName_Object = MibTableColumn
vismCasXgcpFileName = _VismCasXgcpFileName_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 2, 1, 2),
    _VismCasXgcpFileName_Type()
)
vismCasXgcpFileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismCasXgcpFileName.setStatus("current")
if mibBuilder.loadTexts:
    vismCasXgcpFileName.setDescription(" This object gives the name of the file which contains the signal definition and the Finite State Machine definition for the CAS variant. ")


class _VismCasXgcpMaxReXmitTime_Type(Integer32):
    """Custom type vismCasXgcpMaxReXmitTime based on Integer32"""
    defaultValue = 500

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 10000),
    )


_VismCasXgcpMaxReXmitTime_Type.__name__ = "Integer32"
_VismCasXgcpMaxReXmitTime_Object = MibTableColumn
vismCasXgcpMaxReXmitTime = _VismCasXgcpMaxReXmitTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 2, 1, 3),
    _VismCasXgcpMaxReXmitTime_Type()
)
vismCasXgcpMaxReXmitTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismCasXgcpMaxReXmitTime.setStatus("current")
if mibBuilder.loadTexts:
    vismCasXgcpMaxReXmitTime.setDescription(" This object represents the maximum timeout value in milli seconds, used for retransmitting unacknowledged XGCP messages at the Call Agent - CAS/PBX interface. The value of this object is settable in 10 ms increments. ")


class _VismCasXgcpInitialReXmitTime_Type(Integer32):
    """Custom type vismCasXgcpInitialReXmitTime based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 10000),
    )


_VismCasXgcpInitialReXmitTime_Type.__name__ = "Integer32"
_VismCasXgcpInitialReXmitTime_Object = MibTableColumn
vismCasXgcpInitialReXmitTime = _VismCasXgcpInitialReXmitTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 2, 1, 4),
    _VismCasXgcpInitialReXmitTime_Type()
)
vismCasXgcpInitialReXmitTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismCasXgcpInitialReXmitTime.setStatus("current")
if mibBuilder.loadTexts:
    vismCasXgcpInitialReXmitTime.setDescription(" This object represents the initial timeout value in milli seconds, used for retransmitting unacknowledged XGCP messages at the Call Agent - CAS/PBX interface. The value of this object is settable in 10 ms increments. ")


class _VismCasXgcpMaxRetries_Type(Integer32):
    """Custom type vismCasXgcpMaxRetries based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_VismCasXgcpMaxRetries_Type.__name__ = "Integer32"
_VismCasXgcpMaxRetries_Object = MibTableColumn
vismCasXgcpMaxRetries = _VismCasXgcpMaxRetries_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 8, 2, 1, 5),
    _VismCasXgcpMaxRetries_Type()
)
vismCasXgcpMaxRetries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismCasXgcpMaxRetries.setStatus("current")
if mibBuilder.loadTexts:
    vismCasXgcpMaxRetries.setDescription(" This object specifies the number of retries for a message that exceeds vismCasXgcpMaxReXmitTime or vismCasXgcpInitialReXmitTime. ")
_CiscoVismCasMIBConformance_ObjectIdentity = ObjectIdentity
ciscoVismCasMIBConformance = _CiscoVismCasMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 88, 2)
)
_CiscoVismCasMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVismCasMIBGroups = _CiscoVismCasMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 88, 2, 1)
)
_CiscoVismCasMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVismCasMIBCompliances = _CiscoVismCasMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 88, 2, 2)
)

# Managed Objects groups

ciscoVismCasVariantGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 88, 2, 1, 1)
)
ciscoVismCasVariantGroup.setObjects(
      *(("CISCO-VISM-CAS-MIB", "vismCasVariantName"),
        ("CISCO-VISM-CAS-MIB", "vismCasFileName"),
        ("CISCO-VISM-CAS-MIB", "vismCasDigitMethod"),
        ("CISCO-VISM-CAS-MIB", "vismCasInterdigitTpart"),
        ("CISCO-VISM-CAS-MIB", "vismCasInterdigitTcrit"),
        ("CISCO-VISM-CAS-MIB", "vismCasInterdigitTMF"),
        ("CISCO-VISM-CAS-MIB", "vismCasVariantState"),
        ("CISCO-VISM-CAS-MIB", "vismCasRowStatus"),
        ("CISCO-VISM-CAS-MIB", "vismCasVariantSource"))
)
if mibBuilder.loadTexts:
    ciscoVismCasVariantGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismCasVariantGroup.setDescription("The collection of objects which are used to represent VISM CAS varient.")

ciscoVismCasXgcpVariantGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 88, 2, 1, 2)
)
ciscoVismCasXgcpVariantGroup.setObjects(
      *(("CISCO-VISM-CAS-MIB", "vismCasXgcpVariantName"),
        ("CISCO-VISM-CAS-MIB", "vismCasXgcpFileName"),
        ("CISCO-VISM-CAS-MIB", "vismCasXgcpMaxReXmitTime"),
        ("CISCO-VISM-CAS-MIB", "vismCasXgcpInitialReXmitTime"),
        ("CISCO-VISM-CAS-MIB", "vismCasXgcpMaxRetries"))
)
if mibBuilder.loadTexts:
    ciscoVismCasXgcpVariantGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismCasXgcpVariantGroup.setDescription("The collection of objects that is implicitly created/deleted when an entry in vismCasVariantTable is created/deleted in switching mode.")

cvcVariantDeprecatedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 88, 2, 1, 3)
)
cvcVariantDeprecatedGroup.setObjects(
      *(("CISCO-VISM-CAS-MIB", "vismCasTRinging"),
        ("CISCO-VISM-CAS-MIB", "vismCasCountryCode"))
)
if mibBuilder.loadTexts:
    cvcVariantDeprecatedGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvcVariantDeprecatedGroup.setDescription("The collection of objects that were supported earlier but deprecated now.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVismCasCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 88, 2, 2, 1)
)
ciscoVismCasCompliance.setObjects(
      *(("CISCO-VISM-CAS-MIB", "ciscoVismCasVariantGroup"),
        ("CISCO-VISM-CAS-MIB", "ciscoVismCasXgcpVariantGroup"))
)
if mibBuilder.loadTexts:
    ciscoVismCasCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVismCasCompliance.setDescription("The compliance statement for objects related to VISM-CAS-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VISM-CAS-MIB",
    **{"vismCasGrp": vismCasGrp,
       "vismCasVariantTable": vismCasVariantTable,
       "vismCasVariantEntry": vismCasVariantEntry,
       "vismCasVariantName": vismCasVariantName,
       "vismCasFileName": vismCasFileName,
       "vismCasTRinging": vismCasTRinging,
       "vismCasDigitMethod": vismCasDigitMethod,
       "vismCasInterdigitTpart": vismCasInterdigitTpart,
       "vismCasInterdigitTcrit": vismCasInterdigitTcrit,
       "vismCasInterdigitTMF": vismCasInterdigitTMF,
       "vismCasVariantState": vismCasVariantState,
       "vismCasRowStatus": vismCasRowStatus,
       "vismCasCountryCode": vismCasCountryCode,
       "vismCasVariantSource": vismCasVariantSource,
       "vismCasXgcpVariantTable": vismCasXgcpVariantTable,
       "vismCasXgcpVariantEntry": vismCasXgcpVariantEntry,
       "vismCasXgcpVariantName": vismCasXgcpVariantName,
       "vismCasXgcpFileName": vismCasXgcpFileName,
       "vismCasXgcpMaxReXmitTime": vismCasXgcpMaxReXmitTime,
       "vismCasXgcpInitialReXmitTime": vismCasXgcpInitialReXmitTime,
       "vismCasXgcpMaxRetries": vismCasXgcpMaxRetries,
       "ciscoVismCasMIB": ciscoVismCasMIB,
       "ciscoVismCasMIBConformance": ciscoVismCasMIBConformance,
       "ciscoVismCasMIBGroups": ciscoVismCasMIBGroups,
       "ciscoVismCasVariantGroup": ciscoVismCasVariantGroup,
       "ciscoVismCasXgcpVariantGroup": ciscoVismCasXgcpVariantGroup,
       "cvcVariantDeprecatedGroup": cvcVariantDeprecatedGroup,
       "ciscoVismCasMIBCompliances": ciscoVismCasMIBCompliances,
       "ciscoVismCasCompliance": ciscoVismCasCompliance}
)
