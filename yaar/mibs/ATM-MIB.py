# SNMP MIB module (ATM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ATM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:04:29 2026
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

(AtmAddr,
 AtmConnCastType,
 AtmConnKind,
 AtmServiceCategory,
 AtmTrafficDescrParamIndex,
 AtmVcIdentifier,
 AtmVorXAdminStatus,
 AtmVorXLastChange,
 AtmVorXOperStatus,
 AtmVpIdentifier,
 atmNoClpNoScr) = mibBuilder.importSymbols(
    "ATM-TC-MIB",
    "AtmAddr",
    "AtmConnCastType",
    "AtmConnKind",
    "AtmServiceCategory",
    "AtmTrafficDescrParamIndex",
    "AtmVcIdentifier",
    "AtmVorXAdminStatus",
    "AtmVorXLastChange",
    "AtmVorXOperStatus",
    "AtmVpIdentifier",
    "atmNoClpNoScr")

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
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

atmMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 37)
)
if mibBuilder.loadTexts:
    atmMIB.setRevisions(
        ("1998-10-19 12:00",
         "1994-06-07 22:45")
    )
if mibBuilder.loadTexts:
    atmMIB.setLastUpdated("9810191200Z")
if mibBuilder.loadTexts:
    atmMIB.setOrganization("IETF AToM MIB Working Group")
if mibBuilder.loadTexts:
    atmMIB.setContactInfo(" Kaj Tesink Postal: Bellcore 331 Newman Springs Road Red Bank, NJ 07701 Tel: 732-758-5254 Fax: 732-758-2269 E-mail: kaj@bellcore.com")
if mibBuilder.loadTexts:
    atmMIB.setDescription("This is the MIB Module for ATM and AAL5-related objects for managing ATM interfaces, ATM virtual links, ATM cross-connects, AAL5 entities, and and AAL5 connections.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_AtmMIBObjects_ObjectIdentity = ObjectIdentity
atmMIBObjects = _AtmMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 1)
)
_AtmInterfaceConfTable_Object = MibTable
atmInterfaceConfTable = _AtmInterfaceConfTable_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 2)
)
if mibBuilder.loadTexts:
    atmInterfaceConfTable.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceConfTable.setDescription("This table contains ATM local interface configuration parameters, one entry per ATM interface port.")
_AtmInterfaceConfEntry_Object = MibTableRow
atmInterfaceConfEntry = _AtmInterfaceConfEntry_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 2, 1)
)
atmInterfaceConfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    atmInterfaceConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceConfEntry.setDescription("This list contains ATM interface configuration parameters and state variables and is indexed by ifIndex values of ATM interfaces.")


class _AtmInterfaceMaxVpcs_Type(Integer32):
    """Custom type atmInterfaceMaxVpcs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4096),
    )


_AtmInterfaceMaxVpcs_Type.__name__ = "Integer32"
_AtmInterfaceMaxVpcs_Object = MibTableColumn
atmInterfaceMaxVpcs = _AtmInterfaceMaxVpcs_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 2, 1, 1),
    _AtmInterfaceMaxVpcs_Type()
)
atmInterfaceMaxVpcs.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    atmInterfaceMaxVpcs.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceMaxVpcs.setDescription("The maximum number of VPCs (PVPCs and SVPCs) supported at this ATM interface. At the ATM UNI, the maximum number of VPCs (PVPCs and SVPCs) ranges from 0 to 256 only.")


class _AtmInterfaceMaxVccs_Type(Integer32):
    """Custom type atmInterfaceMaxVccs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_AtmInterfaceMaxVccs_Type.__name__ = "Integer32"
_AtmInterfaceMaxVccs_Object = MibTableColumn
atmInterfaceMaxVccs = _AtmInterfaceMaxVccs_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 2, 1, 2),
    _AtmInterfaceMaxVccs_Type()
)
atmInterfaceMaxVccs.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    atmInterfaceMaxVccs.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceMaxVccs.setDescription("The maximum number of VCCs (PVCCs and SVCCs) supported at this ATM interface.")


class _AtmInterfaceConfVpcs_Type(Integer32):
    """Custom type atmInterfaceConfVpcs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4096),
    )


_AtmInterfaceConfVpcs_Type.__name__ = "Integer32"
_AtmInterfaceConfVpcs_Object = MibTableColumn
atmInterfaceConfVpcs = _AtmInterfaceConfVpcs_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 2, 1, 3),
    _AtmInterfaceConfVpcs_Type()
)
atmInterfaceConfVpcs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmInterfaceConfVpcs.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceConfVpcs.setDescription("The number of VPCs (PVPC, Soft PVPC and SVPC) currently in use at this ATM interface. It includes the number of PVPCs and Soft PVPCs that are configured at the interface, plus the number of SVPCs that are currently established at the interface. At the ATM UNI, the configured number of VPCs (PVPCs and SVPCs) can range from 0 to 256 only.")


class _AtmInterfaceConfVccs_Type(Integer32):
    """Custom type atmInterfaceConfVccs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_AtmInterfaceConfVccs_Type.__name__ = "Integer32"
_AtmInterfaceConfVccs_Object = MibTableColumn
atmInterfaceConfVccs = _AtmInterfaceConfVccs_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 2, 1, 4),
    _AtmInterfaceConfVccs_Type()
)
atmInterfaceConfVccs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmInterfaceConfVccs.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceConfVccs.setDescription("The number of VCCs (PVCC, Soft PVCC and SVCC) currently in use at this ATM interface. It includes the number of PVCCs and Soft PVCCs that are configured at the interface, plus the number of SVCCs that are currently established at the interface.")


class _AtmInterfaceMaxActiveVpiBits_Type(Integer32):
    """Custom type atmInterfaceMaxActiveVpiBits based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 12),
    )


_AtmInterfaceMaxActiveVpiBits_Type.__name__ = "Integer32"
_AtmInterfaceMaxActiveVpiBits_Object = MibTableColumn
atmInterfaceMaxActiveVpiBits = _AtmInterfaceMaxActiveVpiBits_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 2, 1, 5),
    _AtmInterfaceMaxActiveVpiBits_Type()
)
atmInterfaceMaxActiveVpiBits.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    atmInterfaceMaxActiveVpiBits.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceMaxActiveVpiBits.setDescription("The maximum number of active VPI bits configured for use at the ATM interface. At the ATM UNI, the maximum number of active VPI bits configured for use ranges from 0 to 8 only.")


class _AtmInterfaceMaxActiveVciBits_Type(Integer32):
    """Custom type atmInterfaceMaxActiveVciBits based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16),
    )


_AtmInterfaceMaxActiveVciBits_Type.__name__ = "Integer32"
_AtmInterfaceMaxActiveVciBits_Object = MibTableColumn
atmInterfaceMaxActiveVciBits = _AtmInterfaceMaxActiveVciBits_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 2, 1, 6),
    _AtmInterfaceMaxActiveVciBits_Type()
)
atmInterfaceMaxActiveVciBits.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    atmInterfaceMaxActiveVciBits.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceMaxActiveVciBits.setDescription("The maximum number of active VCI bits configured for use at this ATM interface.")


class _AtmInterfaceIlmiVpi_Type(AtmVpIdentifier):
    """Custom type atmInterfaceIlmiVpi based on AtmVpIdentifier"""
    defaultValue = 0


_AtmInterfaceIlmiVpi_Type.__name__ = "AtmVpIdentifier"
_AtmInterfaceIlmiVpi_Object = MibTableColumn
atmInterfaceIlmiVpi = _AtmInterfaceIlmiVpi_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 2, 1, 7),
    _AtmInterfaceIlmiVpi_Type()
)
atmInterfaceIlmiVpi.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    atmInterfaceIlmiVpi.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceIlmiVpi.setDescription("The VPI value of the VCC supporting the ILMI at this ATM interface. If the values of atmInterfaceIlmiVpi and atmInterfaceIlmiVci are both equal to zero then the ILMI is not supported at this ATM interface.")


class _AtmInterfaceIlmiVci_Type(AtmVcIdentifier):
    """Custom type atmInterfaceIlmiVci based on AtmVcIdentifier"""
    defaultValue = 16


_AtmInterfaceIlmiVci_Type.__name__ = "AtmVcIdentifier"
_AtmInterfaceIlmiVci_Object = MibTableColumn
atmInterfaceIlmiVci = _AtmInterfaceIlmiVci_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 2, 1, 8),
    _AtmInterfaceIlmiVci_Type()
)
atmInterfaceIlmiVci.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    atmInterfaceIlmiVci.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceIlmiVci.setDescription("The VCI value of the VCC supporting the ILMI at this ATM interface. If the values of atmInterfaceIlmiVpi and atmInterfaceIlmiVci are both equal to zero then the ILMI is not supported at this ATM interface.")


class _AtmInterfaceAddressType_Type(Integer32):
    """Custom type atmInterfaceAddressType based on Integer32"""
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
        *(("private", 1),
          ("nsapE164", 2),
          ("nativeE164", 3),
          ("other", 4))
    )


_AtmInterfaceAddressType_Type.__name__ = "Integer32"
_AtmInterfaceAddressType_Object = MibTableColumn
atmInterfaceAddressType = _AtmInterfaceAddressType_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 2, 1, 9),
    _AtmInterfaceAddressType_Type()
)
atmInterfaceAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmInterfaceAddressType.setStatus("deprecated")
if mibBuilder.loadTexts:
    atmInterfaceAddressType.setDescription("The type of primary ATM address configured for use at this ATM interface.")
_AtmInterfaceAdminAddress_Type = AtmAddr
_AtmInterfaceAdminAddress_Object = MibTableColumn
atmInterfaceAdminAddress = _AtmInterfaceAdminAddress_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 2, 1, 10),
    _AtmInterfaceAdminAddress_Type()
)
atmInterfaceAdminAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmInterfaceAdminAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    atmInterfaceAdminAddress.setDescription("The primary address assigned for administrative purposes, for example, an address associated with the service provider side of a public network UNI (thus, the value of this address corresponds with the value of ifPhysAddress at the host side). If this interface has no assigned administrative address, or when the address used for administrative purposes is the same as that used for ifPhysAddress, then this is an octet string of zero length.")
_AtmInterfaceMyNeighborIpAddress_Type = IpAddress
_AtmInterfaceMyNeighborIpAddress_Object = MibTableColumn
atmInterfaceMyNeighborIpAddress = _AtmInterfaceMyNeighborIpAddress_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 2, 1, 11),
    _AtmInterfaceMyNeighborIpAddress_Type()
)
atmInterfaceMyNeighborIpAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    atmInterfaceMyNeighborIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceMyNeighborIpAddress.setDescription("The IP address of the neighbor system connected to the far end of this interface, to which a Network Management Station can send SNMP messages, as IP datagrams sent to UDP port 161, in order to access network management information concerning the operation of that system. Note that the value of this object may be obtained in different ways, e.g., by manual configuration, or through ILMI interaction with the neighbor system.")
_AtmInterfaceMyNeighborIfName_Type = DisplayString
_AtmInterfaceMyNeighborIfName_Object = MibTableColumn
atmInterfaceMyNeighborIfName = _AtmInterfaceMyNeighborIfName_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 2, 1, 12),
    _AtmInterfaceMyNeighborIfName_Type()
)
atmInterfaceMyNeighborIfName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    atmInterfaceMyNeighborIfName.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceMyNeighborIfName.setDescription("The textual name of the interface on the neighbor system on the far end of this interface, and to which this interface connects. If the neighbor system is manageable through SNMP and supports the object ifName, the value of this object must be identical with that of ifName for the ifEntry of the lowest level physical interface for this port. If this interface does not have a textual name, the value of this object is a zero length string. Note that the value of this object may be obtained in different ways, e.g., by manual configuration, or through ILMI interaction with the neighbor system.")


class _AtmInterfaceCurrentMaxVpiBits_Type(Integer32):
    """Custom type atmInterfaceCurrentMaxVpiBits based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 12),
    )


_AtmInterfaceCurrentMaxVpiBits_Type.__name__ = "Integer32"
_AtmInterfaceCurrentMaxVpiBits_Object = MibTableColumn
atmInterfaceCurrentMaxVpiBits = _AtmInterfaceCurrentMaxVpiBits_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 2, 1, 13),
    _AtmInterfaceCurrentMaxVpiBits_Type()
)
atmInterfaceCurrentMaxVpiBits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmInterfaceCurrentMaxVpiBits.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceCurrentMaxVpiBits.setDescription("The maximum number of VPI Bits that may currently be used at this ATM interface. The value is the minimum of atmInterfaceMaxActiveVpiBits, and the atmInterfaceMaxActiveVpiBits of the interface's UNI/NNI peer. If the interface does not negotiate with its peer to determine the number of VPI Bits that can be used on the interface, then the value of this object must equal atmInterfaceMaxActiveVpiBits.")


class _AtmInterfaceCurrentMaxVciBits_Type(Integer32):
    """Custom type atmInterfaceCurrentMaxVciBits based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16),
    )


_AtmInterfaceCurrentMaxVciBits_Type.__name__ = "Integer32"
_AtmInterfaceCurrentMaxVciBits_Object = MibTableColumn
atmInterfaceCurrentMaxVciBits = _AtmInterfaceCurrentMaxVciBits_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 2, 1, 14),
    _AtmInterfaceCurrentMaxVciBits_Type()
)
atmInterfaceCurrentMaxVciBits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmInterfaceCurrentMaxVciBits.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceCurrentMaxVciBits.setDescription("The maximum number of VCI Bits that may currently be used at this ATM interface. The value is the minimum of atmInterfaceMaxActiveVciBits, and the atmInterfaceMaxActiveVciBits of the interface's UNI/NNI peer. If the interface does not negotiate with its peer to determine the number of VCI Bits that can be used on the interface, then the value of this object must equal atmInterfaceMaxActiveVciBits.")
_AtmInterfaceSubscrAddress_Type = AtmAddr
_AtmInterfaceSubscrAddress_Object = MibTableColumn
atmInterfaceSubscrAddress = _AtmInterfaceSubscrAddress_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 2, 1, 15),
    _AtmInterfaceSubscrAddress_Type()
)
atmInterfaceSubscrAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    atmInterfaceSubscrAddress.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceSubscrAddress.setDescription("The identifier assigned by a service provider to the network side of a public network UNI. If this interface has no assigned service provider address, or for other interfaces this is an octet string of zero length.")
_AtmInterfaceDs3PlcpTable_Object = MibTable
atmInterfaceDs3PlcpTable = _AtmInterfaceDs3PlcpTable_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 3)
)
if mibBuilder.loadTexts:
    atmInterfaceDs3PlcpTable.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceDs3PlcpTable.setDescription("This table contains ATM interface DS3 PLCP parameters and state variables, one entry per ATM interface port.")
_AtmInterfaceDs3PlcpEntry_Object = MibTableRow
atmInterfaceDs3PlcpEntry = _AtmInterfaceDs3PlcpEntry_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 3, 1)
)
atmInterfaceDs3PlcpEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    atmInterfaceDs3PlcpEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceDs3PlcpEntry.setDescription("This list contains DS3 PLCP parameters and state variables at the ATM interface and is indexed by the ifIndex value of the ATM interface.")
_AtmInterfaceDs3PlcpSEFSs_Type = Counter32
_AtmInterfaceDs3PlcpSEFSs_Object = MibTableColumn
atmInterfaceDs3PlcpSEFSs = _AtmInterfaceDs3PlcpSEFSs_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 3, 1, 1),
    _AtmInterfaceDs3PlcpSEFSs_Type()
)
atmInterfaceDs3PlcpSEFSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmInterfaceDs3PlcpSEFSs.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceDs3PlcpSEFSs.setDescription("The number of DS3 PLCP Severely Errored Framing Seconds (SEFS). Each SEFS represents a one-second interval which contains one or more SEF events.")


class _AtmInterfaceDs3PlcpAlarmState_Type(Integer32):
    """Custom type atmInterfaceDs3PlcpAlarmState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noAlarm", 1),
          ("receivedFarEndAlarm", 2),
          ("incomingLOF", 3))
    )


_AtmInterfaceDs3PlcpAlarmState_Type.__name__ = "Integer32"
_AtmInterfaceDs3PlcpAlarmState_Object = MibTableColumn
atmInterfaceDs3PlcpAlarmState = _AtmInterfaceDs3PlcpAlarmState_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 3, 1, 2),
    _AtmInterfaceDs3PlcpAlarmState_Type()
)
atmInterfaceDs3PlcpAlarmState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmInterfaceDs3PlcpAlarmState.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceDs3PlcpAlarmState.setDescription("This variable indicates if there is an alarm present for the DS3 PLCP. The value receivedFarEndAlarm means that the DS3 PLCP has received an incoming Yellow Signal, the value incomingLOF means that the DS3 PLCP has declared a loss of frame (LOF) failure condition, and the value noAlarm means that there are no alarms present. Transition from the failure to the no alarm state occurs when no defects (e.g., LOF) are received for more than 10 seconds.")
_AtmInterfaceDs3PlcpUASs_Type = Counter32
_AtmInterfaceDs3PlcpUASs_Object = MibTableColumn
atmInterfaceDs3PlcpUASs = _AtmInterfaceDs3PlcpUASs_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 3, 1, 3),
    _AtmInterfaceDs3PlcpUASs_Type()
)
atmInterfaceDs3PlcpUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmInterfaceDs3PlcpUASs.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceDs3PlcpUASs.setDescription("The counter associated with the number of Unavailable Seconds encountered by the PLCP.")
_AtmInterfaceTCTable_Object = MibTable
atmInterfaceTCTable = _AtmInterfaceTCTable_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 4)
)
if mibBuilder.loadTexts:
    atmInterfaceTCTable.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceTCTable.setDescription("This table contains ATM interface TC Sublayer parameters and state variables, one entry per ATM interface port.")
_AtmInterfaceTCEntry_Object = MibTableRow
atmInterfaceTCEntry = _AtmInterfaceTCEntry_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 4, 1)
)
atmInterfaceTCEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    atmInterfaceTCEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceTCEntry.setDescription("This list contains TC Sublayer parameters and state variables at the ATM interface and is indexed by the ifIndex value of the ATM interface.")
_AtmInterfaceOCDEvents_Type = Counter32
_AtmInterfaceOCDEvents_Object = MibTableColumn
atmInterfaceOCDEvents = _AtmInterfaceOCDEvents_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 4, 1, 1),
    _AtmInterfaceOCDEvents_Type()
)
atmInterfaceOCDEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmInterfaceOCDEvents.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceOCDEvents.setDescription("The number of times the Out of Cell Delineation (OCD) events occur. If seven consecutive ATM cells have Header Error Control (HEC) violations, an OCD event occurs. A high number of OCD events may indicate a problem with the TC Sublayer.")


class _AtmInterfaceTCAlarmState_Type(Integer32):
    """Custom type atmInterfaceTCAlarmState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("noAlarm", 1),
          ("lcdFailure", 2))
    )


_AtmInterfaceTCAlarmState_Type.__name__ = "Integer32"
_AtmInterfaceTCAlarmState_Object = MibTableColumn
atmInterfaceTCAlarmState = _AtmInterfaceTCAlarmState_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 4, 1, 2),
    _AtmInterfaceTCAlarmState_Type()
)
atmInterfaceTCAlarmState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmInterfaceTCAlarmState.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceTCAlarmState.setDescription("This variable indicates if there is an alarm present for the TC Sublayer. The value lcdFailure(2) indicates that the TC Sublayer is currently in the Loss of Cell Delineation (LCD) defect maintenance state. The value noAlarm(1) indicates that the TC Sublayer is currently not in the LCD defect maintenance state.")
_AtmTrafficDescrParamTable_Object = MibTable
atmTrafficDescrParamTable = _AtmTrafficDescrParamTable_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 5)
)
if mibBuilder.loadTexts:
    atmTrafficDescrParamTable.setStatus("current")
if mibBuilder.loadTexts:
    atmTrafficDescrParamTable.setDescription("This table contains information on ATM traffic descriptor type and the associated parameters.")
_AtmTrafficDescrParamEntry_Object = MibTableRow
atmTrafficDescrParamEntry = _AtmTrafficDescrParamEntry_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 5, 1)
)
atmTrafficDescrParamEntry.setIndexNames(
    (0, "ATM-MIB", "atmTrafficDescrParamIndex"),
)
if mibBuilder.loadTexts:
    atmTrafficDescrParamEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmTrafficDescrParamEntry.setDescription("This list contains ATM traffic descriptor type and the associated parameters.")


class _AtmTrafficDescrParamIndex_Type(AtmTrafficDescrParamIndex):
    """Custom type atmTrafficDescrParamIndex based on AtmTrafficDescrParamIndex"""
    subtypeSpec = AtmTrafficDescrParamIndex.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_AtmTrafficDescrParamIndex_Type.__name__ = "AtmTrafficDescrParamIndex"
_AtmTrafficDescrParamIndex_Object = MibTableColumn
atmTrafficDescrParamIndex = _AtmTrafficDescrParamIndex_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 5, 1, 1),
    _AtmTrafficDescrParamIndex_Type()
)
atmTrafficDescrParamIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmTrafficDescrParamIndex.setStatus("current")
if mibBuilder.loadTexts:
    atmTrafficDescrParamIndex.setDescription("This object is used by the virtual link table (i.e., VPL or VCL table) to identify the row of this table. When creating a new row in the table the value of this index may be obtained by retrieving the value of atmTrafficDescrParamIndexNext.")


class _AtmTrafficDescrType_Type(ObjectIdentifier):
    """Custom type atmTrafficDescrType based on ObjectIdentifier"""
    defaultValue = (1, 3, 6, 1, 2, 1, 37, 1, 1, 2)


_AtmTrafficDescrType_Type.__name__ = "ObjectIdentifier"
_AtmTrafficDescrType_Object = MibTableColumn
atmTrafficDescrType = _AtmTrafficDescrType_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 5, 1, 2),
    _AtmTrafficDescrType_Type()
)
atmTrafficDescrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmTrafficDescrType.setStatus("current")
if mibBuilder.loadTexts:
    atmTrafficDescrType.setDescription("The value of this object identifies the type of ATM traffic descriptor. The type may indicate no traffic descriptor or traffic descriptor with one or more parameters. These parameters are specified as a parameter vector, in the corresponding instances of the objects: atmTrafficDescrParam1 atmTrafficDescrParam2 atmTrafficDescrParam3 atmTrafficDescrParam4 atmTrafficDescrParam5.")


class _AtmTrafficDescrParam1_Type(Integer32):
    """Custom type atmTrafficDescrParam1 based on Integer32"""
    defaultValue = 0


_AtmTrafficDescrParam1_Type.__name__ = "Integer32"
_AtmTrafficDescrParam1_Object = MibTableColumn
atmTrafficDescrParam1 = _AtmTrafficDescrParam1_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 5, 1, 3),
    _AtmTrafficDescrParam1_Type()
)
atmTrafficDescrParam1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmTrafficDescrParam1.setStatus("current")
if mibBuilder.loadTexts:
    atmTrafficDescrParam1.setDescription("The first parameter of the ATM traffic descriptor used according to the value of atmTrafficDescrType.")


class _AtmTrafficDescrParam2_Type(Integer32):
    """Custom type atmTrafficDescrParam2 based on Integer32"""
    defaultValue = 0


_AtmTrafficDescrParam2_Type.__name__ = "Integer32"
_AtmTrafficDescrParam2_Object = MibTableColumn
atmTrafficDescrParam2 = _AtmTrafficDescrParam2_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 5, 1, 4),
    _AtmTrafficDescrParam2_Type()
)
atmTrafficDescrParam2.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmTrafficDescrParam2.setStatus("current")
if mibBuilder.loadTexts:
    atmTrafficDescrParam2.setDescription("The second parameter of the ATM traffic descriptor used according to the value of atmTrafficDescrType.")


class _AtmTrafficDescrParam3_Type(Integer32):
    """Custom type atmTrafficDescrParam3 based on Integer32"""
    defaultValue = 0


_AtmTrafficDescrParam3_Type.__name__ = "Integer32"
_AtmTrafficDescrParam3_Object = MibTableColumn
atmTrafficDescrParam3 = _AtmTrafficDescrParam3_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 5, 1, 5),
    _AtmTrafficDescrParam3_Type()
)
atmTrafficDescrParam3.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmTrafficDescrParam3.setStatus("current")
if mibBuilder.loadTexts:
    atmTrafficDescrParam3.setDescription("The third parameter of the ATM traffic descriptor used according to the value of atmTrafficDescrType.")


class _AtmTrafficDescrParam4_Type(Integer32):
    """Custom type atmTrafficDescrParam4 based on Integer32"""
    defaultValue = 0


_AtmTrafficDescrParam4_Type.__name__ = "Integer32"
_AtmTrafficDescrParam4_Object = MibTableColumn
atmTrafficDescrParam4 = _AtmTrafficDescrParam4_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 5, 1, 6),
    _AtmTrafficDescrParam4_Type()
)
atmTrafficDescrParam4.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmTrafficDescrParam4.setStatus("current")
if mibBuilder.loadTexts:
    atmTrafficDescrParam4.setDescription("The fourth parameter of the ATM traffic descriptor used according to the value of atmTrafficDescrType.")


class _AtmTrafficDescrParam5_Type(Integer32):
    """Custom type atmTrafficDescrParam5 based on Integer32"""
    defaultValue = 0


_AtmTrafficDescrParam5_Type.__name__ = "Integer32"
_AtmTrafficDescrParam5_Object = MibTableColumn
atmTrafficDescrParam5 = _AtmTrafficDescrParam5_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 5, 1, 7),
    _AtmTrafficDescrParam5_Type()
)
atmTrafficDescrParam5.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmTrafficDescrParam5.setStatus("current")
if mibBuilder.loadTexts:
    atmTrafficDescrParam5.setDescription("The fifth parameter of the ATM traffic descriptor used according to the value of atmTrafficDescrType.")


class _AtmTrafficQoSClass_Type(Integer32):
    """Custom type atmTrafficQoSClass based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_AtmTrafficQoSClass_Type.__name__ = "Integer32"
_AtmTrafficQoSClass_Object = MibTableColumn
atmTrafficQoSClass = _AtmTrafficQoSClass_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 5, 1, 8),
    _AtmTrafficQoSClass_Type()
)
atmTrafficQoSClass.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmTrafficQoSClass.setStatus("deprecated")
if mibBuilder.loadTexts:
    atmTrafficQoSClass.setDescription("The value of this object identifies the QoS Class. Four Service classes have been specified in the ATM Forum UNI Specification: Service Class A: Constant bit rate video and Circuit emulation Service Class B: Variable bit rate video/audio Service Class C: Connection-oriented data Service Class D: Connectionless data Four QoS classes numbered 1, 2, 3, and 4 have been specified with the aim to support service classes A, B, C, and D respectively. An unspecified QoS Class numbered `0' is used for best effort traffic.")


class _AtmTrafficDescrRowStatus_Type(RowStatus):
    """Custom type atmTrafficDescrRowStatus based on RowStatus"""
    defaultValue = 1


_AtmTrafficDescrRowStatus_Type.__name__ = "RowStatus"
_AtmTrafficDescrRowStatus_Object = MibTableColumn
atmTrafficDescrRowStatus = _AtmTrafficDescrRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 5, 1, 9),
    _AtmTrafficDescrRowStatus_Type()
)
atmTrafficDescrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmTrafficDescrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmTrafficDescrRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table.")


class _AtmServiceCategory_Type(AtmServiceCategory):
    """Custom type atmServiceCategory based on AtmServiceCategory"""
    defaultValue = 6


_AtmServiceCategory_Type.__name__ = "AtmServiceCategory"
_AtmServiceCategory_Object = MibTableColumn
atmServiceCategory = _AtmServiceCategory_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 5, 1, 10),
    _AtmServiceCategory_Type()
)
atmServiceCategory.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmServiceCategory.setStatus("current")
if mibBuilder.loadTexts:
    atmServiceCategory.setDescription("The ATM service category.")


class _AtmTrafficFrameDiscard_Type(TruthValue):
    """Custom type atmTrafficFrameDiscard based on TruthValue"""
    defaultValue = 1


_AtmTrafficFrameDiscard_Type.__name__ = "TruthValue"
_AtmTrafficFrameDiscard_Object = MibTableColumn
atmTrafficFrameDiscard = _AtmTrafficFrameDiscard_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 5, 1, 11),
    _AtmTrafficFrameDiscard_Type()
)
atmTrafficFrameDiscard.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmTrafficFrameDiscard.setStatus("current")
if mibBuilder.loadTexts:
    atmTrafficFrameDiscard.setDescription("If set to 'true', this object indicates that the network is requested to treat data for this connection, in the given direction, as frames (e.g. AAL5 CPCS_PDU's) rather than as individual cells. While the precise implementation is network-specific, this treatment may for example involve discarding entire frames during congestion, rather than a few cells from many frames.")
_AtmVplTable_Object = MibTable
atmVplTable = _AtmVplTable_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 6)
)
if mibBuilder.loadTexts:
    atmVplTable.setStatus("current")
if mibBuilder.loadTexts:
    atmVplTable.setDescription("The Virtual Path Link (VPL) table. A bi-directional VPL is modeled as one entry in this table. This table can be used for PVCs, SVCs and Soft PVCs. Entries are not present in this table for the VPIs used by entries in the atmVclTable.")
_AtmVplEntry_Object = MibTableRow
atmVplEntry = _AtmVplEntry_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 6, 1)
)
atmVplEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVplVpi"),
)
if mibBuilder.loadTexts:
    atmVplEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmVplEntry.setDescription("An entry in the VPL table. This entry is used to model a bi-directional VPL. To create a VPL at an ATM interface, either of the following procedures are used: Negotiated VPL establishment (1) The management application creates a VPL entry in the atmVplTable by setting atmVplRowStatus to createAndWait(5). This may fail for the following reasons: - The selected VPI value is unavailable, - The selected VPI value is in use. Otherwise, the agent creates a row and reserves the VPI value on that port. (2) The manager selects an existing row(s) in the atmTrafficDescrParamTable, thereby, selecting a set of self-consistent ATM traffic parameters and the service category for receive and transmit directions of the VPL. (2a) If no suitable row(s) in the atmTrafficDescrParamTable exists, the manager must create a new row(s) in that table. (2b) The manager characterizes the VPL's traffic parameters through setting the atmVplReceiveTrafficDescrIndex and the atmVplTransmitTrafficDescrIndex values in the VPL table, which point to the rows containing desired ATM traffic parameter values in the atmTrafficDescrParamTable. The agent will check the availability of resources and may refuse the request. If the transmit and receive service categories are inconsistent, the agent should refuse the request. (3) The manager activates the VPL by setting the the atmVplRowStatus to active(1). If this set is successful, the agent has reserved the resources to satisfy the requested traffic parameter values and the service category for that VPL. (4) If the VPL terminates a VPC in the ATM host or switch, the manager turns on the atmVplAdminStatus to up(1) to turn the VPL traffic flow on. Otherwise, the atmVpCrossConnectTable must be used to cross-connect the VPL to another VPL(s) in an ATM switch or network. One-Shot VPL Establishment A VPL may also be established in one step by a set-request with all necessary VPL parameter values and atmVplRowStatus set to createAndGo(4). In contrast to the negotiated VPL establishment which allows for detailed error checking (i.e., set errors are explicitly linked to particular resource acquisition failures), the one-shot VPL establishment performs the setup on one operation but does not have the advantage of step-wise error checking. VPL Retirement A VPL is released by setting atmVplRowStatus to destroy(6), and the agent may release all associated resources.")
_AtmVplVpi_Type = AtmVpIdentifier
_AtmVplVpi_Object = MibTableColumn
atmVplVpi = _AtmVplVpi_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 6, 1, 1),
    _AtmVplVpi_Type()
)
atmVplVpi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmVplVpi.setStatus("current")
if mibBuilder.loadTexts:
    atmVplVpi.setDescription("The VPI value of the VPL.")


class _AtmVplAdminStatus_Type(AtmVorXAdminStatus):
    """Custom type atmVplAdminStatus based on AtmVorXAdminStatus"""
    defaultValue = 2


_AtmVplAdminStatus_Type.__name__ = "AtmVorXAdminStatus"
_AtmVplAdminStatus_Object = MibTableColumn
atmVplAdminStatus = _AtmVplAdminStatus_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 6, 1, 2),
    _AtmVplAdminStatus_Type()
)
atmVplAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVplAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmVplAdminStatus.setDescription("This object is instanciated only for a VPL which terminates a VPC (i.e., one which is NOT cross-connected to other VPLs). Its value specifies the desired administrative state of the VPL.")
_AtmVplOperStatus_Type = AtmVorXOperStatus
_AtmVplOperStatus_Object = MibTableColumn
atmVplOperStatus = _AtmVplOperStatus_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 6, 1, 3),
    _AtmVplOperStatus_Type()
)
atmVplOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmVplOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmVplOperStatus.setDescription("The current operational status of the VPL.")
_AtmVplLastChange_Type = AtmVorXLastChange
_AtmVplLastChange_Object = MibTableColumn
atmVplLastChange = _AtmVplLastChange_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 6, 1, 4),
    _AtmVplLastChange_Type()
)
atmVplLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmVplLastChange.setStatus("current")
if mibBuilder.loadTexts:
    atmVplLastChange.setDescription("The value of sysUpTime at the time this VPL entered its current operational state.")


class _AtmVplReceiveTrafficDescrIndex_Type(AtmTrafficDescrParamIndex):
    """Custom type atmVplReceiveTrafficDescrIndex based on AtmTrafficDescrParamIndex"""
    defaultValue = 0


_AtmVplReceiveTrafficDescrIndex_Type.__name__ = "AtmTrafficDescrParamIndex"
_AtmVplReceiveTrafficDescrIndex_Object = MibTableColumn
atmVplReceiveTrafficDescrIndex = _AtmVplReceiveTrafficDescrIndex_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 6, 1, 5),
    _AtmVplReceiveTrafficDescrIndex_Type()
)
atmVplReceiveTrafficDescrIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVplReceiveTrafficDescrIndex.setStatus("current")
if mibBuilder.loadTexts:
    atmVplReceiveTrafficDescrIndex.setDescription("The value of this object identifies the row in the atmTrafficDescrParamTable which applies to the receive direction of the VPL.")


class _AtmVplTransmitTrafficDescrIndex_Type(AtmTrafficDescrParamIndex):
    """Custom type atmVplTransmitTrafficDescrIndex based on AtmTrafficDescrParamIndex"""
    defaultValue = 0


_AtmVplTransmitTrafficDescrIndex_Type.__name__ = "AtmTrafficDescrParamIndex"
_AtmVplTransmitTrafficDescrIndex_Object = MibTableColumn
atmVplTransmitTrafficDescrIndex = _AtmVplTransmitTrafficDescrIndex_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 6, 1, 6),
    _AtmVplTransmitTrafficDescrIndex_Type()
)
atmVplTransmitTrafficDescrIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVplTransmitTrafficDescrIndex.setStatus("current")
if mibBuilder.loadTexts:
    atmVplTransmitTrafficDescrIndex.setDescription("The value of this object identifies the row in the atmTrafficDescrParamTable which applies to the transmit direction of the VPL.")


class _AtmVplCrossConnectIdentifier_Type(Integer32):
    """Custom type atmVplCrossConnectIdentifier based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AtmVplCrossConnectIdentifier_Type.__name__ = "Integer32"
_AtmVplCrossConnectIdentifier_Object = MibTableColumn
atmVplCrossConnectIdentifier = _AtmVplCrossConnectIdentifier_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 6, 1, 7),
    _AtmVplCrossConnectIdentifier_Type()
)
atmVplCrossConnectIdentifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmVplCrossConnectIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    atmVplCrossConnectIdentifier.setDescription("This object is instantiated only for a VPL which is cross-connected to other VPLs that belong to the same VPC. All such associated VPLs have the same value of this object, and all their cross-connections are identified either by entries that are indexed by the same value of atmVpCrossConnectIndex in the atmVpCrossConnectTable of this MIB module or by the same value of the cross-connect index in the cross-connect table for SVCs and Soft PVCs (defined in a separate MIB module). At no time should entries in these respective cross-connect tables exist simultaneously with the same cross-connect index value. The value of this object is initialized by the agent after the associated entries in the atmVpCrossConnectTable have been created.")


class _AtmVplRowStatus_Type(RowStatus):
    """Custom type atmVplRowStatus based on RowStatus"""
    defaultValue = 5


_AtmVplRowStatus_Type.__name__ = "RowStatus"
_AtmVplRowStatus_Object = MibTableColumn
atmVplRowStatus = _AtmVplRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 6, 1, 8),
    _AtmVplRowStatus_Type()
)
atmVplRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVplRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmVplRowStatus.setDescription("This object is used to create, delete or modify a row in this table. To create a new VCL, this object is initially set to 'createAndWait' or 'createAndGo'. This object should not be set to 'active' unless the following columnar objects have been set to their desired value in this row: atmVplReceiveTrafficDescrIndex and atmVplTransmitTrafficDescrIndex. The DESCRIPTION of atmVplEntry provides further guidance to row treatment in this table.")


class _AtmVplCastType_Type(AtmConnCastType):
    """Custom type atmVplCastType based on AtmConnCastType"""
    defaultValue = 1


_AtmVplCastType_Type.__name__ = "AtmConnCastType"
_AtmVplCastType_Object = MibTableColumn
atmVplCastType = _AtmVplCastType_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 6, 1, 9),
    _AtmVplCastType_Type()
)
atmVplCastType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVplCastType.setStatus("current")
if mibBuilder.loadTexts:
    atmVplCastType.setDescription("The connection topology type.")


class _AtmVplConnKind_Type(AtmConnKind):
    """Custom type atmVplConnKind based on AtmConnKind"""
    defaultValue = 1


_AtmVplConnKind_Type.__name__ = "AtmConnKind"
_AtmVplConnKind_Object = MibTableColumn
atmVplConnKind = _AtmVplConnKind_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 6, 1, 10),
    _AtmVplConnKind_Type()
)
atmVplConnKind.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVplConnKind.setStatus("current")
if mibBuilder.loadTexts:
    atmVplConnKind.setDescription("The use of call control.")
_AtmVclTable_Object = MibTable
atmVclTable = _AtmVclTable_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 7)
)
if mibBuilder.loadTexts:
    atmVclTable.setStatus("current")
if mibBuilder.loadTexts:
    atmVclTable.setDescription("The Virtual Channel Link (VCL) table. A bi-directional VCL is modeled as one entry in this table. This table can be used for PVCs, SVCs and Soft PVCs.")
_AtmVclEntry_Object = MibTableRow
atmVclEntry = _AtmVclEntry_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 7, 1)
)
atmVclEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVclVpi"),
    (0, "ATM-MIB", "atmVclVci"),
)
if mibBuilder.loadTexts:
    atmVclEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmVclEntry.setDescription("An entry in the VCL table. This entry is used to model a bi-directional VCL. To create a VCL at an ATM interface, either of the following procedures are used: Negotiated VCL establishment (1) The management application creates a VCL entry in the atmVclTable by setting atmVclRowStatus to createAndWait(5). This may fail for the following reasons: - The selected VPI/VCI values are unavailable, - The selected VPI/VCI values are in use. Otherwise, the agent creates a row and reserves the VPI/VCI values on that port. (2) The manager selects an existing row(s) in the atmTrafficDescrParamTable, thereby, selecting a set of self-consistent ATM traffic parameters and the service category for receive and transmit directions of the VCL. (2a) If no suitable row(s) in the atmTrafficDescrParamTable exists, the manager must create a new row(s) in that table. (2b) The manager characterizes the VCL's traffic parameters through setting the atmVclReceiveTrafficDescrIndex and the atmVclTransmitTrafficDescrIndex values in the VCL table, which point to the rows containing desired ATM traffic parameter values in the atmTrafficDescrParamTable. The agent will check the availability of resources and may refuse the request. If the transmit and receive service categories are inconsistent, the agent should refuse the request. (3) The manager activates the VCL by setting the the atmVclRowStatus to active(1) (for requirements on this activation see the description of atmVclRowStatus). If this set is successful, the agent has reserved the resources to satisfy the requested traffic parameter values and the service category for that VCL. (4) If the VCL terminates a VCC in the ATM host or switch, the manager turns on the atmVclAdminStatus to up(1) to turn the VCL traffic flow on. Otherwise, the atmVcCrossConnectTable must be used to cross-connect the VCL to another VCL(s) in an ATM switch or network. One-Shot VCL Establishment A VCL may also be established in one step by a set-request with all necessary VCL parameter values and atmVclRowStatus set to createAndGo(4). In contrast to the negotiated VCL establishment which allows for detailed error checking (i.e., set errors are explicitly linked to particular resource acquisition failures), the one-shot VCL establishment performs the setup on one operation but does not have the advantage of step-wise error checking. VCL Retirement A VCL is released by setting atmVclRowStatus to destroy(6), and the agent may release all associated resources.")
_AtmVclVpi_Type = AtmVpIdentifier
_AtmVclVpi_Object = MibTableColumn
atmVclVpi = _AtmVclVpi_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 7, 1, 1),
    _AtmVclVpi_Type()
)
atmVclVpi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmVclVpi.setStatus("current")
if mibBuilder.loadTexts:
    atmVclVpi.setDescription("The VPI value of the VCL.")
_AtmVclVci_Type = AtmVcIdentifier
_AtmVclVci_Object = MibTableColumn
atmVclVci = _AtmVclVci_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 7, 1, 2),
    _AtmVclVci_Type()
)
atmVclVci.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmVclVci.setStatus("current")
if mibBuilder.loadTexts:
    atmVclVci.setDescription("The VCI value of the VCL.")


class _AtmVclAdminStatus_Type(AtmVorXAdminStatus):
    """Custom type atmVclAdminStatus based on AtmVorXAdminStatus"""
    defaultValue = 2


_AtmVclAdminStatus_Type.__name__ = "AtmVorXAdminStatus"
_AtmVclAdminStatus_Object = MibTableColumn
atmVclAdminStatus = _AtmVclAdminStatus_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 7, 1, 3),
    _AtmVclAdminStatus_Type()
)
atmVclAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVclAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmVclAdminStatus.setDescription("This object is instanciated only for a VCL which terminates a VCC (i.e., one which is NOT cross-connected to other VCLs). Its value specifies the desired administrative state of the VCL.")
_AtmVclOperStatus_Type = AtmVorXOperStatus
_AtmVclOperStatus_Object = MibTableColumn
atmVclOperStatus = _AtmVclOperStatus_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 7, 1, 4),
    _AtmVclOperStatus_Type()
)
atmVclOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmVclOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmVclOperStatus.setDescription("The current operational status of the VCL.")
_AtmVclLastChange_Type = AtmVorXLastChange
_AtmVclLastChange_Object = MibTableColumn
atmVclLastChange = _AtmVclLastChange_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 7, 1, 5),
    _AtmVclLastChange_Type()
)
atmVclLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmVclLastChange.setStatus("current")
if mibBuilder.loadTexts:
    atmVclLastChange.setDescription("The value of sysUpTime at the time this VCL entered its current operational state.")


class _AtmVclReceiveTrafficDescrIndex_Type(AtmTrafficDescrParamIndex):
    """Custom type atmVclReceiveTrafficDescrIndex based on AtmTrafficDescrParamIndex"""
    defaultValue = 0


_AtmVclReceiveTrafficDescrIndex_Type.__name__ = "AtmTrafficDescrParamIndex"
_AtmVclReceiveTrafficDescrIndex_Object = MibTableColumn
atmVclReceiveTrafficDescrIndex = _AtmVclReceiveTrafficDescrIndex_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 7, 1, 6),
    _AtmVclReceiveTrafficDescrIndex_Type()
)
atmVclReceiveTrafficDescrIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVclReceiveTrafficDescrIndex.setStatus("current")
if mibBuilder.loadTexts:
    atmVclReceiveTrafficDescrIndex.setDescription("The value of this object identifies the row in the ATM Traffic Descriptor Table which applies to the receive direction of this VCL.")


class _AtmVclTransmitTrafficDescrIndex_Type(AtmTrafficDescrParamIndex):
    """Custom type atmVclTransmitTrafficDescrIndex based on AtmTrafficDescrParamIndex"""
    defaultValue = 0


_AtmVclTransmitTrafficDescrIndex_Type.__name__ = "AtmTrafficDescrParamIndex"
_AtmVclTransmitTrafficDescrIndex_Object = MibTableColumn
atmVclTransmitTrafficDescrIndex = _AtmVclTransmitTrafficDescrIndex_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 7, 1, 7),
    _AtmVclTransmitTrafficDescrIndex_Type()
)
atmVclTransmitTrafficDescrIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVclTransmitTrafficDescrIndex.setStatus("current")
if mibBuilder.loadTexts:
    atmVclTransmitTrafficDescrIndex.setDescription("The value of this object identifies the row of the ATM Traffic Descriptor Table which applies to the transmit direction of this VCL.")


class _AtmVccAalType_Type(Integer32):
    """Custom type atmVccAalType based on Integer32"""
    defaultValue = 3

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
        *(("aal1", 1),
          ("aal34", 2),
          ("aal5", 3),
          ("other", 4),
          ("unknown", 5),
          ("aal2", 6))
    )


_AtmVccAalType_Type.__name__ = "Integer32"
_AtmVccAalType_Object = MibTableColumn
atmVccAalType = _AtmVccAalType_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 7, 1, 8),
    _AtmVccAalType_Type()
)
atmVccAalType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVccAalType.setStatus("current")
if mibBuilder.loadTexts:
    atmVccAalType.setDescription("An instance of this object only exists when the local VCL end-point is also the VCC end-point, and AAL is in use. The type of AAL used on this VCC. The AAL type includes AAL1, AAL2, AAL3/4, and AAL5. The other(4) may be user-defined AAL type. The unknown type indicates that the AAL type cannot be determined.")


class _AtmVccAal5CpcsTransmitSduSize_Type(Integer32):
    """Custom type atmVccAal5CpcsTransmitSduSize based on Integer32"""
    defaultValue = 9188

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_AtmVccAal5CpcsTransmitSduSize_Type.__name__ = "Integer32"
_AtmVccAal5CpcsTransmitSduSize_Object = MibTableColumn
atmVccAal5CpcsTransmitSduSize = _AtmVccAal5CpcsTransmitSduSize_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 7, 1, 9),
    _AtmVccAal5CpcsTransmitSduSize_Type()
)
atmVccAal5CpcsTransmitSduSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVccAal5CpcsTransmitSduSize.setStatus("current")
if mibBuilder.loadTexts:
    atmVccAal5CpcsTransmitSduSize.setDescription("An instance of this object only exists when the local VCL end-point is also the VCC end-point, and AAL5 is in use. The maximum AAL5 CPCS SDU size in octets that is supported on the transmit direction of this VCC.")


class _AtmVccAal5CpcsReceiveSduSize_Type(Integer32):
    """Custom type atmVccAal5CpcsReceiveSduSize based on Integer32"""
    defaultValue = 9188

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_AtmVccAal5CpcsReceiveSduSize_Type.__name__ = "Integer32"
_AtmVccAal5CpcsReceiveSduSize_Object = MibTableColumn
atmVccAal5CpcsReceiveSduSize = _AtmVccAal5CpcsReceiveSduSize_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 7, 1, 10),
    _AtmVccAal5CpcsReceiveSduSize_Type()
)
atmVccAal5CpcsReceiveSduSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVccAal5CpcsReceiveSduSize.setStatus("current")
if mibBuilder.loadTexts:
    atmVccAal5CpcsReceiveSduSize.setDescription("An instance of this object only exists when the local VCL end-point is also the VCC end-point, and AAL5 is in use. The maximum AAL5 CPCS SDU size in octets that is supported on the receive direction of this VCC.")


class _AtmVccAal5EncapsType_Type(Integer32):
    """Custom type atmVccAal5EncapsType based on Integer32"""
    defaultValue = 7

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
              10)
        )
    )
    namedValues = NamedValues(
        *(("vcMultiplexRoutedProtocol", 1),
          ("vcMultiplexBridgedProtocol8023", 2),
          ("vcMultiplexBridgedProtocol8025", 3),
          ("vcMultiplexBridgedProtocol8026", 4),
          ("vcMultiplexLANemulation8023", 5),
          ("vcMultiplexLANemulation8025", 6),
          ("llcEncapsulation", 7),
          ("multiprotocolFrameRelaySscs", 8),
          ("other", 9),
          ("unknown", 10))
    )


_AtmVccAal5EncapsType_Type.__name__ = "Integer32"
_AtmVccAal5EncapsType_Object = MibTableColumn
atmVccAal5EncapsType = _AtmVccAal5EncapsType_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 7, 1, 11),
    _AtmVccAal5EncapsType_Type()
)
atmVccAal5EncapsType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVccAal5EncapsType.setStatus("current")
if mibBuilder.loadTexts:
    atmVccAal5EncapsType.setDescription("An instance of this object only exists when the local VCL end-point is also the VCC end-point, and AAL5 is in use. The type of data encapsulation used over the AAL5 SSCS layer. The definitions reference RFC 1483 Multiprotocol Encapsulation over ATM AAL5 and to the ATM Forum LAN Emulation specification.")


class _AtmVclCrossConnectIdentifier_Type(Integer32):
    """Custom type atmVclCrossConnectIdentifier based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AtmVclCrossConnectIdentifier_Type.__name__ = "Integer32"
_AtmVclCrossConnectIdentifier_Object = MibTableColumn
atmVclCrossConnectIdentifier = _AtmVclCrossConnectIdentifier_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 7, 1, 12),
    _AtmVclCrossConnectIdentifier_Type()
)
atmVclCrossConnectIdentifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmVclCrossConnectIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    atmVclCrossConnectIdentifier.setDescription("This object is instantiated only for a VCL which is cross-connected to other VCLs that belong to the same VCC. All such associated VCLs have the same value of this object, and all their cross-connections are identified either by entries that are indexed by the same value of atmVcCrossConnectIndex in the atmVcCrossConnectTable of this MIB module or by the same value of the cross-connect index in the cross-connect table for SVCs and Soft PVCs (defined in a separate MIB module). At no time should entries in these respective cross-connect tables exist simultaneously with the same cross-connect index value. The value of this object is initialized by the agent after the associated entries in the atmVcCrossConnectTable have been created.")


class _AtmVclRowStatus_Type(RowStatus):
    """Custom type atmVclRowStatus based on RowStatus"""
    defaultValue = 5


_AtmVclRowStatus_Type.__name__ = "RowStatus"
_AtmVclRowStatus_Object = MibTableColumn
atmVclRowStatus = _AtmVclRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 7, 1, 13),
    _AtmVclRowStatus_Type()
)
atmVclRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVclRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmVclRowStatus.setDescription("This object is used to create, delete or modify a row in this table. To create a new VCL, this object is initially set to 'createAndWait' or 'createAndGo'. This object should not be set to 'active' unless the following columnar objects have been set to their desired value in this row: atmVclReceiveTrafficDescrIndex, atmVclTransmitTrafficDescrIndex. In addition, if the local VCL end-point is also the VCC end-point: atmVccAalType. In addition, for AAL5 connections only: atmVccAal5CpcsTransmitSduSize, atmVccAal5CpcsReceiveSduSize, and atmVccAal5EncapsType. (The existence of these objects imply the AAL connection type.). The DESCRIPTION of atmVclEntry provides further guidance to row treatment in this table.")


class _AtmVclCastType_Type(AtmConnCastType):
    """Custom type atmVclCastType based on AtmConnCastType"""
    defaultValue = 1


_AtmVclCastType_Type.__name__ = "AtmConnCastType"
_AtmVclCastType_Object = MibTableColumn
atmVclCastType = _AtmVclCastType_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 7, 1, 14),
    _AtmVclCastType_Type()
)
atmVclCastType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVclCastType.setStatus("current")
if mibBuilder.loadTexts:
    atmVclCastType.setDescription("The connection topology type.")


class _AtmVclConnKind_Type(AtmConnKind):
    """Custom type atmVclConnKind based on AtmConnKind"""
    defaultValue = 1


_AtmVclConnKind_Type.__name__ = "AtmConnKind"
_AtmVclConnKind_Object = MibTableColumn
atmVclConnKind = _AtmVclConnKind_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 7, 1, 15),
    _AtmVclConnKind_Type()
)
atmVclConnKind.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVclConnKind.setStatus("current")
if mibBuilder.loadTexts:
    atmVclConnKind.setDescription("The use of call control.")


class _AtmVpCrossConnectIndexNext_Type(Integer32):
    """Custom type atmVpCrossConnectIndexNext based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AtmVpCrossConnectIndexNext_Type.__name__ = "Integer32"
_AtmVpCrossConnectIndexNext_Object = MibScalar
atmVpCrossConnectIndexNext = _AtmVpCrossConnectIndexNext_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 8),
    _AtmVpCrossConnectIndexNext_Type()
)
atmVpCrossConnectIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmVpCrossConnectIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    atmVpCrossConnectIndexNext.setDescription("This object contains an appropriate value to be used for atmVpCrossConnectIndex when creating entries in the atmVpCrossConnectTable. The value 0 indicates that no unassigned entries are available. To obtain the atmVpCrossConnectIndex value for a new entry, the manager issues a management protocol retrieval operation to obtain the current value of this object. After each retrieval, the agent should modify the value to the next unassigned index. After a manager retrieves a value the agent will determine through its local policy when this index value will be made available for reuse.")
_AtmVpCrossConnectTable_Object = MibTable
atmVpCrossConnectTable = _AtmVpCrossConnectTable_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 9)
)
if mibBuilder.loadTexts:
    atmVpCrossConnectTable.setStatus("current")
if mibBuilder.loadTexts:
    atmVpCrossConnectTable.setDescription("The ATM VP Cross Connect table for PVCs. An entry in this table models two cross-connected VPLs. Each VPL must have its atmConnKind set to pvc(1).")
_AtmVpCrossConnectEntry_Object = MibTableRow
atmVpCrossConnectEntry = _AtmVpCrossConnectEntry_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 9, 1)
)
atmVpCrossConnectEntry.setIndexNames(
    (0, "ATM-MIB", "atmVpCrossConnectIndex"),
    (0, "ATM-MIB", "atmVpCrossConnectLowIfIndex"),
    (0, "ATM-MIB", "atmVpCrossConnectLowVpi"),
    (0, "ATM-MIB", "atmVpCrossConnectHighIfIndex"),
    (0, "ATM-MIB", "atmVpCrossConnectHighVpi"),
)
if mibBuilder.loadTexts:
    atmVpCrossConnectEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmVpCrossConnectEntry.setDescription("An entry in the ATM VP Cross Connect table. This entry is used to model a bi-directional ATM VP cross-connect which cross-connects two VPLs. Step-wise Procedures to set up a VP Cross-connect Once the entries in the atmVplTable are created, the following procedures are used to cross-connect the VPLs together. (1) The manager obtains a unique atmVpCrossConnectIndex by reading the atmVpCrossConnectIndexNext object. (2) Next, the manager creates a set of one or more rows in the ATM VP Cross Connect Table, one for each cross-connection between two VPLs. Each row is indexed by the ATM interface port numbers and VPI values of the two ends of that cross-connection. This set of rows specifies the topology of the VPC cross-connect and is identified by a single value of atmVpCrossConnectIndex. Negotiated VP Cross-Connect Establishment (2a) The manager creates a row in this table by setting atmVpCrossConnectRowStatus to createAndWait(5). The agent checks the requested topology and the mutual sanity of the ATM traffic parameters and service categories, i.e., the row creation fails if: - the requested topology is incompatible with associated values of atmVplCastType, - the requested topology is not supported by the agent, - the traffic/service category parameter values associated with the requested row are incompatible with those of already existing rows for this VP cross-connect. [For example, for setting up a point-to-point VP cross-connect, the ATM traffic parameters in the receive direction of a VPL at the low end of the cross-connect must equal to the traffic parameters in the transmit direction of the other VPL at the high end of the cross-connect, otherwise, the row creation fails.] The agent also checks for internal errors in building the cross-connect. The atmVpCrossConnectIndex values in the corresponding atmVplTable rows are filled in by the agent at this point. (2b) The manager promotes the row in the atmVpCrossConnectTable by setting atmVpCrossConnectRowStatus to active(1). If this set is successful, the agent has reserved the resources specified by the ATM traffic parameter and Service category values for each direction of the VP cross-connect in an ATM switch or network. (3) The manager sets the atmVpCrossConnectAdminStatus to up(1) in all rows of this VP cross-connect to turn the traffic flow on. One-Shot VP Cross-Connect Establishment A VP cross-connect may also be established in one step by a set-request with all necessary parameter values and atmVpCrossConnectRowStatus set to createAndGo(4). In contrast to the negotiated VP cross-connect establishment which allows for detailed error checking (i.e., set errors are explicitly linked to particular resource acquisition failures), the one-shot VP cross-connect establishment performs the setup on one operation but does not have the advantage of step-wise error checking. VP Cross-Connect Retirement A VP cross-connect identified by a particular value of atmVpCrossConnectIndex is released by: (1) Setting atmVpCrossConnectRowStatus of all rows identified by this value of atmVpCrossConnectIndex to destroy(6). The agent may release all associated resources, and the atmVpCrossConnectIndex values in the corresponding atmVplTable row are removed. Note that a situation when only a subset of the associated rows are deleted corresponds to a VP topology change. (2) After deletion of the appropriate atmVpCrossConnectEntries, the manager may set atmVplRowStatus to destroy(6) the associated VPLs. The agent releases the resources and removes the associated rows in the atmVplTable. VP Cross-connect Reconfiguration At the discretion of the agent, a VP cross-connect may be reconfigured by adding and/or deleting leafs to/from the VP topology as per the VP cross-connect establishment/retirement procedures. Reconfiguration of traffic/service category parameter values requires release of the VP cross-connect before those parameter values may by changed for individual VPLs.")


class _AtmVpCrossConnectIndex_Type(Integer32):
    """Custom type atmVpCrossConnectIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_AtmVpCrossConnectIndex_Type.__name__ = "Integer32"
_AtmVpCrossConnectIndex_Object = MibTableColumn
atmVpCrossConnectIndex = _AtmVpCrossConnectIndex_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 9, 1, 1),
    _AtmVpCrossConnectIndex_Type()
)
atmVpCrossConnectIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmVpCrossConnectIndex.setStatus("current")
if mibBuilder.loadTexts:
    atmVpCrossConnectIndex.setDescription("A unique value to identify this VP cross-connect. For each VPL associated with this cross-connect, the agent reports this cross-connect index value in the atmVplCrossConnectIdentifier attribute of the corresponding atmVplTable entries.")
_AtmVpCrossConnectLowIfIndex_Type = InterfaceIndex
_AtmVpCrossConnectLowIfIndex_Object = MibTableColumn
atmVpCrossConnectLowIfIndex = _AtmVpCrossConnectLowIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 9, 1, 2),
    _AtmVpCrossConnectLowIfIndex_Type()
)
atmVpCrossConnectLowIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmVpCrossConnectLowIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    atmVpCrossConnectLowIfIndex.setDescription("The ifIndex value of the ATM interface for this VP cross-connect. The term low implies that this ATM interface has the numerically lower ifIndex value than the other ATM interface identified in the same atmVpCrossConnectEntry.")
_AtmVpCrossConnectLowVpi_Type = AtmVpIdentifier
_AtmVpCrossConnectLowVpi_Object = MibTableColumn
atmVpCrossConnectLowVpi = _AtmVpCrossConnectLowVpi_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 9, 1, 3),
    _AtmVpCrossConnectLowVpi_Type()
)
atmVpCrossConnectLowVpi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmVpCrossConnectLowVpi.setStatus("current")
if mibBuilder.loadTexts:
    atmVpCrossConnectLowVpi.setDescription("The VPI value at the ATM interface associated with the VP cross-connect that is identified by atmVpCrossConnectLowIfIndex.")
_AtmVpCrossConnectHighIfIndex_Type = InterfaceIndex
_AtmVpCrossConnectHighIfIndex_Object = MibTableColumn
atmVpCrossConnectHighIfIndex = _AtmVpCrossConnectHighIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 9, 1, 4),
    _AtmVpCrossConnectHighIfIndex_Type()
)
atmVpCrossConnectHighIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmVpCrossConnectHighIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    atmVpCrossConnectHighIfIndex.setDescription("The ifIndex value of the ATM interface for this VP cross-connect. The term high implies that this ATM interface has the numerically higher ifIndex value than the other ATM interface identified in the same atmVpCrossConnectEntry.")
_AtmVpCrossConnectHighVpi_Type = AtmVpIdentifier
_AtmVpCrossConnectHighVpi_Object = MibTableColumn
atmVpCrossConnectHighVpi = _AtmVpCrossConnectHighVpi_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 9, 1, 5),
    _AtmVpCrossConnectHighVpi_Type()
)
atmVpCrossConnectHighVpi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmVpCrossConnectHighVpi.setStatus("current")
if mibBuilder.loadTexts:
    atmVpCrossConnectHighVpi.setDescription("The VPI value at the ATM interface associated with the VP cross-connect that is identified by atmVpCrossConnectHighIfIndex.")


class _AtmVpCrossConnectAdminStatus_Type(AtmVorXAdminStatus):
    """Custom type atmVpCrossConnectAdminStatus based on AtmVorXAdminStatus"""
    defaultValue = 2


_AtmVpCrossConnectAdminStatus_Type.__name__ = "AtmVorXAdminStatus"
_AtmVpCrossConnectAdminStatus_Object = MibTableColumn
atmVpCrossConnectAdminStatus = _AtmVpCrossConnectAdminStatus_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 9, 1, 6),
    _AtmVpCrossConnectAdminStatus_Type()
)
atmVpCrossConnectAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVpCrossConnectAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmVpCrossConnectAdminStatus.setDescription("The desired administrative status of this bi-directional VP cross-connect.")
_AtmVpCrossConnectL2HOperStatus_Type = AtmVorXOperStatus
_AtmVpCrossConnectL2HOperStatus_Object = MibTableColumn
atmVpCrossConnectL2HOperStatus = _AtmVpCrossConnectL2HOperStatus_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 9, 1, 7),
    _AtmVpCrossConnectL2HOperStatus_Type()
)
atmVpCrossConnectL2HOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmVpCrossConnectL2HOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmVpCrossConnectL2HOperStatus.setDescription("The operational status of the VP cross-connect in one direction; (i.e., from the low to high direction).")
_AtmVpCrossConnectH2LOperStatus_Type = AtmVorXOperStatus
_AtmVpCrossConnectH2LOperStatus_Object = MibTableColumn
atmVpCrossConnectH2LOperStatus = _AtmVpCrossConnectH2LOperStatus_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 9, 1, 8),
    _AtmVpCrossConnectH2LOperStatus_Type()
)
atmVpCrossConnectH2LOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmVpCrossConnectH2LOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmVpCrossConnectH2LOperStatus.setDescription("The operational status of the VP cross-connect in one direction; (i.e., from the high to low direction).")
_AtmVpCrossConnectL2HLastChange_Type = AtmVorXLastChange
_AtmVpCrossConnectL2HLastChange_Object = MibTableColumn
atmVpCrossConnectL2HLastChange = _AtmVpCrossConnectL2HLastChange_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 9, 1, 9),
    _AtmVpCrossConnectL2HLastChange_Type()
)
atmVpCrossConnectL2HLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmVpCrossConnectL2HLastChange.setStatus("current")
if mibBuilder.loadTexts:
    atmVpCrossConnectL2HLastChange.setDescription("The value of sysUpTime at the time this VP cross-connect entered its current operational state in the low to high direction.")
_AtmVpCrossConnectH2LLastChange_Type = AtmVorXLastChange
_AtmVpCrossConnectH2LLastChange_Object = MibTableColumn
atmVpCrossConnectH2LLastChange = _AtmVpCrossConnectH2LLastChange_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 9, 1, 10),
    _AtmVpCrossConnectH2LLastChange_Type()
)
atmVpCrossConnectH2LLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmVpCrossConnectH2LLastChange.setStatus("current")
if mibBuilder.loadTexts:
    atmVpCrossConnectH2LLastChange.setDescription("The value of sysUpTime at the time this VP cross-connect entered its current operational in the high to low direction.")


class _AtmVpCrossConnectRowStatus_Type(RowStatus):
    """Custom type atmVpCrossConnectRowStatus based on RowStatus"""
    defaultValue = 5


_AtmVpCrossConnectRowStatus_Type.__name__ = "RowStatus"
_AtmVpCrossConnectRowStatus_Object = MibTableColumn
atmVpCrossConnectRowStatus = _AtmVpCrossConnectRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 9, 1, 11),
    _AtmVpCrossConnectRowStatus_Type()
)
atmVpCrossConnectRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVpCrossConnectRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmVpCrossConnectRowStatus.setDescription("The status of this entry in the atmVpCrossConnectTable. This object is used to create a cross-connect for cross-connecting VPLs which are created using the atmVplTable or to change or delete an existing cross-connect. This object must be initially set to `createAndWait' or 'createAndGo'. To turn on a VP cross-connect, the atmVpCrossConnectAdminStatus is set to `up'.")


class _AtmVcCrossConnectIndexNext_Type(Integer32):
    """Custom type atmVcCrossConnectIndexNext based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AtmVcCrossConnectIndexNext_Type.__name__ = "Integer32"
_AtmVcCrossConnectIndexNext_Object = MibScalar
atmVcCrossConnectIndexNext = _AtmVcCrossConnectIndexNext_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 10),
    _AtmVcCrossConnectIndexNext_Type()
)
atmVcCrossConnectIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmVcCrossConnectIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    atmVcCrossConnectIndexNext.setDescription("This object contains an appropriate value to be used for atmVcCrossConnectIndex when creating entries in the atmVcCrossConnectTable. The value 0 indicates that no unassigned entries are available. To obtain the atmVcCrossConnectIndex value for a new entry, the manager issues a management protocol retrieval operation to obtain the current value of this object. After each retrieval, the agent should modify the value to the next unassigned index. After a manager retrieves a value the agent will determine through its local policy when this index value will be made available for reuse.")
_AtmVcCrossConnectTable_Object = MibTable
atmVcCrossConnectTable = _AtmVcCrossConnectTable_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 11)
)
if mibBuilder.loadTexts:
    atmVcCrossConnectTable.setStatus("current")
if mibBuilder.loadTexts:
    atmVcCrossConnectTable.setDescription("The ATM VC Cross Connect table for PVCs. An entry in this table models two cross-connected VCLs. Each VCL must have its atmConnKind set to pvc(1).")
_AtmVcCrossConnectEntry_Object = MibTableRow
atmVcCrossConnectEntry = _AtmVcCrossConnectEntry_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 11, 1)
)
atmVcCrossConnectEntry.setIndexNames(
    (0, "ATM-MIB", "atmVcCrossConnectIndex"),
    (0, "ATM-MIB", "atmVcCrossConnectLowIfIndex"),
    (0, "ATM-MIB", "atmVcCrossConnectLowVpi"),
    (0, "ATM-MIB", "atmVcCrossConnectLowVci"),
    (0, "ATM-MIB", "atmVcCrossConnectHighIfIndex"),
    (0, "ATM-MIB", "atmVcCrossConnectHighVpi"),
    (0, "ATM-MIB", "atmVcCrossConnectHighVci"),
)
if mibBuilder.loadTexts:
    atmVcCrossConnectEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmVcCrossConnectEntry.setDescription("An entry in the ATM VC Cross Connect table. This entry is used to model a bi-directional ATM VC cross-connect cross-connecting two end points. Step-wise Procedures to set up a VC Cross-connect Once the entries in the atmVclTable are created, the following procedures are used to cross-connect the VCLs together to form a VCC segment. (1) The manager obtains a unique atmVcCrossConnectIndex by reading the atmVcCrossConnectIndexNext object. (2) Next, the manager creates a set of one or more rows in the ATM VC Cross Connect Table, one for each cross-connection between two VCLs. Each row is indexed by the ATM interface port numbers and VPI/VCI values of the two ends of that cross-connection. This set of rows specifies the topology of the VCC cross-connect and is identified by a single value of atmVcCrossConnectIndex. Negotiated VC Cross-Connect Establishment (2a) The manager creates a row in this table by setting atmVcCrossConnectRowStatus to createAndWait(5). The agent checks the requested topology and the mutual sanity of the ATM traffic parameters and service categories, i.e., the row creation fails if: - the requested topology is incompatible with associated values of atmVclCastType, - the requested topology is not supported by the agent, - the traffic/service category parameter values associated with the requested row are incompatible with those of already existing rows for this VC cross-connect. [For example, for setting up a point-to-point VC cross-connect, the ATM traffic parameters in the receive direction of a VCL at the low end of the cross-connect must equal to the traffic parameters in the transmit direction of the other VCL at the high end of the cross-connect, otherwise, the row creation fails.] The agent also checks for internal errors in building the cross-connect. The atmVcCrossConnectIndex values in the corresponding atmVclTable rows are filled in by the agent at this point. (2b) The manager promotes the row in the atmVcCrossConnectTable by setting atmVcCrossConnectRowStatus to active(1). If this set is successful, the agent has reserved the resources specified by the ATM traffic parameter and Service category values for each direction of the VC cross-connect in an ATM switch or network. (3) The manager sets the atmVcCrossConnectAdminStatus to up(1) in all rows of this VC cross-connect to turn the traffic flow on. One-Shot VC Cross-Connect Establishment A VC cross-connect may also be established in one step by a set-request with all necessary parameter values and atmVcCrossConnectRowStatus set to createAndGo(4). In contrast to the negotiated VC cross-connect establishment which allows for detailed error checking i.e., set errors are explicitly linked to particular resource acquisition failures), the one-shot VC cross-connect establishment performs the setup on one operation but does not have the advantage of step-wise error checking. VC Cross-Connect Retirement A VC cross-connect identified by a particular value of atmVcCrossConnectIndex is released by: (1) Setting atmVcCrossConnectRowStatus of all rows identified by this value of atmVcCrossConnectIndex to destroy(6). The agent may release all associated resources, and the atmVcCrossConnectIndex values in the corresponding atmVclTable row are removed. Note that a situation when only a subset of the associated rows are deleted corresponds to a VC topology change. (2) After deletion of the appropriate atmVcCrossConnectEntries, the manager may set atmVclRowStatus to destroy(6) the associated VCLs. The agent releases the resources and removes the associated rows in the atmVclTable. VC Cross-Connect Reconfiguration At the discretion of the agent, a VC cross-connect may be reconfigured by adding and/or deleting leafs to/from the VC topology as per the VC cross-connect establishment/retirement procedures. Reconfiguration of traffic/service category parameter values requires release of the VC cross-connect before those parameter values may by changed for individual VCLs.")


class _AtmVcCrossConnectIndex_Type(Integer32):
    """Custom type atmVcCrossConnectIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_AtmVcCrossConnectIndex_Type.__name__ = "Integer32"
_AtmVcCrossConnectIndex_Object = MibTableColumn
atmVcCrossConnectIndex = _AtmVcCrossConnectIndex_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 11, 1, 1),
    _AtmVcCrossConnectIndex_Type()
)
atmVcCrossConnectIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmVcCrossConnectIndex.setStatus("current")
if mibBuilder.loadTexts:
    atmVcCrossConnectIndex.setDescription("A unique value to identify this VC cross-connect. For each VCL associated with this cross-connect, the agent reports this cross-connect index value in the atmVclCrossConnectIdentifier attribute of the corresponding atmVclTable entries.")
_AtmVcCrossConnectLowIfIndex_Type = InterfaceIndex
_AtmVcCrossConnectLowIfIndex_Object = MibTableColumn
atmVcCrossConnectLowIfIndex = _AtmVcCrossConnectLowIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 11, 1, 2),
    _AtmVcCrossConnectLowIfIndex_Type()
)
atmVcCrossConnectLowIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmVcCrossConnectLowIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    atmVcCrossConnectLowIfIndex.setDescription("The ifIndex value of the ATM interface for this VC cross-connect. The term low implies that this ATM interface has the numerically lower ifIndex value than the other ATM interface identified in the same atmVcCrossConnectEntry.")
_AtmVcCrossConnectLowVpi_Type = AtmVpIdentifier
_AtmVcCrossConnectLowVpi_Object = MibTableColumn
atmVcCrossConnectLowVpi = _AtmVcCrossConnectLowVpi_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 11, 1, 3),
    _AtmVcCrossConnectLowVpi_Type()
)
atmVcCrossConnectLowVpi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmVcCrossConnectLowVpi.setStatus("current")
if mibBuilder.loadTexts:
    atmVcCrossConnectLowVpi.setDescription("The VPI value at the ATM interface associated with the VC cross-connect that is identified by atmVcCrossConnectLowIfIndex.")
_AtmVcCrossConnectLowVci_Type = AtmVcIdentifier
_AtmVcCrossConnectLowVci_Object = MibTableColumn
atmVcCrossConnectLowVci = _AtmVcCrossConnectLowVci_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 11, 1, 4),
    _AtmVcCrossConnectLowVci_Type()
)
atmVcCrossConnectLowVci.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmVcCrossConnectLowVci.setStatus("current")
if mibBuilder.loadTexts:
    atmVcCrossConnectLowVci.setDescription("The VCI value at the ATM interface associated with this VC cross-connect that is identified by atmVcCrossConnectLowIfIndex.")
_AtmVcCrossConnectHighIfIndex_Type = InterfaceIndex
_AtmVcCrossConnectHighIfIndex_Object = MibTableColumn
atmVcCrossConnectHighIfIndex = _AtmVcCrossConnectHighIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 11, 1, 5),
    _AtmVcCrossConnectHighIfIndex_Type()
)
atmVcCrossConnectHighIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmVcCrossConnectHighIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    atmVcCrossConnectHighIfIndex.setDescription("The ifIndex value for the ATM interface for this VC cross-connect. The term high implies that this ATM interface has the numerically higher ifIndex value than the other ATM interface identified in the same atmVcCrossConnectEntry.")
_AtmVcCrossConnectHighVpi_Type = AtmVpIdentifier
_AtmVcCrossConnectHighVpi_Object = MibTableColumn
atmVcCrossConnectHighVpi = _AtmVcCrossConnectHighVpi_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 11, 1, 6),
    _AtmVcCrossConnectHighVpi_Type()
)
atmVcCrossConnectHighVpi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmVcCrossConnectHighVpi.setStatus("current")
if mibBuilder.loadTexts:
    atmVcCrossConnectHighVpi.setDescription("The VPI value at the ATM interface associated with the VC cross-connect that is identified by atmVcCrossConnectHighIfIndex.")
_AtmVcCrossConnectHighVci_Type = AtmVcIdentifier
_AtmVcCrossConnectHighVci_Object = MibTableColumn
atmVcCrossConnectHighVci = _AtmVcCrossConnectHighVci_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 11, 1, 7),
    _AtmVcCrossConnectHighVci_Type()
)
atmVcCrossConnectHighVci.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmVcCrossConnectHighVci.setStatus("current")
if mibBuilder.loadTexts:
    atmVcCrossConnectHighVci.setDescription("The VCI value at the ATM interface associated with the VC cross-connect that is identified by atmVcCrossConnectHighIfIndex.")


class _AtmVcCrossConnectAdminStatus_Type(AtmVorXAdminStatus):
    """Custom type atmVcCrossConnectAdminStatus based on AtmVorXAdminStatus"""
    defaultValue = 2


_AtmVcCrossConnectAdminStatus_Type.__name__ = "AtmVorXAdminStatus"
_AtmVcCrossConnectAdminStatus_Object = MibTableColumn
atmVcCrossConnectAdminStatus = _AtmVcCrossConnectAdminStatus_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 11, 1, 8),
    _AtmVcCrossConnectAdminStatus_Type()
)
atmVcCrossConnectAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVcCrossConnectAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmVcCrossConnectAdminStatus.setDescription("The desired administrative status of this bi-directional VC cross-connect.")
_AtmVcCrossConnectL2HOperStatus_Type = AtmVorXOperStatus
_AtmVcCrossConnectL2HOperStatus_Object = MibTableColumn
atmVcCrossConnectL2HOperStatus = _AtmVcCrossConnectL2HOperStatus_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 11, 1, 9),
    _AtmVcCrossConnectL2HOperStatus_Type()
)
atmVcCrossConnectL2HOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmVcCrossConnectL2HOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmVcCrossConnectL2HOperStatus.setDescription("The current operational status of the VC cross-connect in one direction; (i.e., from the low to high direction).")
_AtmVcCrossConnectH2LOperStatus_Type = AtmVorXOperStatus
_AtmVcCrossConnectH2LOperStatus_Object = MibTableColumn
atmVcCrossConnectH2LOperStatus = _AtmVcCrossConnectH2LOperStatus_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 11, 1, 10),
    _AtmVcCrossConnectH2LOperStatus_Type()
)
atmVcCrossConnectH2LOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmVcCrossConnectH2LOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmVcCrossConnectH2LOperStatus.setDescription("The current operational status of the VC cross-connect in one direction; (i.e., from the high to low direction).")
_AtmVcCrossConnectL2HLastChange_Type = AtmVorXLastChange
_AtmVcCrossConnectL2HLastChange_Object = MibTableColumn
atmVcCrossConnectL2HLastChange = _AtmVcCrossConnectL2HLastChange_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 11, 1, 11),
    _AtmVcCrossConnectL2HLastChange_Type()
)
atmVcCrossConnectL2HLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmVcCrossConnectL2HLastChange.setStatus("current")
if mibBuilder.loadTexts:
    atmVcCrossConnectL2HLastChange.setDescription("The value of sysUpTime at the time this VC cross-connect entered its current operational state in low to high direction.")
_AtmVcCrossConnectH2LLastChange_Type = AtmVorXLastChange
_AtmVcCrossConnectH2LLastChange_Object = MibTableColumn
atmVcCrossConnectH2LLastChange = _AtmVcCrossConnectH2LLastChange_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 11, 1, 12),
    _AtmVcCrossConnectH2LLastChange_Type()
)
atmVcCrossConnectH2LLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmVcCrossConnectH2LLastChange.setStatus("current")
if mibBuilder.loadTexts:
    atmVcCrossConnectH2LLastChange.setDescription("The value of sysUpTime at the time this VC cross-connect entered its current operational state in high to low direction.")


class _AtmVcCrossConnectRowStatus_Type(RowStatus):
    """Custom type atmVcCrossConnectRowStatus based on RowStatus"""
    defaultValue = 5


_AtmVcCrossConnectRowStatus_Type.__name__ = "RowStatus"
_AtmVcCrossConnectRowStatus_Object = MibTableColumn
atmVcCrossConnectRowStatus = _AtmVcCrossConnectRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 11, 1, 13),
    _AtmVcCrossConnectRowStatus_Type()
)
atmVcCrossConnectRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmVcCrossConnectRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmVcCrossConnectRowStatus.setDescription("The status of this entry in the atmVcCrossConnectTable. This object is used to create a new cross-connect for cross-connecting VCLs which are created using the atmVclTable or to change or delete existing cross-connect. This object must be initially set to `createAndWait' or 'createAndGo'. To turn on a VC cross-connect, the atmVcCrossConnectAdminStatus is set to `up'.")
_Aal5VccTable_Object = MibTable
aal5VccTable = _Aal5VccTable_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 12)
)
if mibBuilder.loadTexts:
    aal5VccTable.setStatus("current")
if mibBuilder.loadTexts:
    aal5VccTable.setDescription("This table contains AAL5 VCC performance parameters.")
_Aal5VccEntry_Object = MibTableRow
aal5VccEntry = _Aal5VccEntry_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 12, 1)
)
aal5VccEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "aal5VccVpi"),
    (0, "ATM-MIB", "aal5VccVci"),
)
if mibBuilder.loadTexts:
    aal5VccEntry.setStatus("current")
if mibBuilder.loadTexts:
    aal5VccEntry.setDescription("This list contains the AAL5 VCC performance parameters and is indexed by ifIndex values of AAL5 interfaces and the associated VPI/VCI values.")
_Aal5VccVpi_Type = AtmVpIdentifier
_Aal5VccVpi_Object = MibTableColumn
aal5VccVpi = _Aal5VccVpi_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 12, 1, 1),
    _Aal5VccVpi_Type()
)
aal5VccVpi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    aal5VccVpi.setStatus("current")
if mibBuilder.loadTexts:
    aal5VccVpi.setDescription("The VPI value of the AAL5 VCC at the interface identified by the ifIndex.")
_Aal5VccVci_Type = AtmVcIdentifier
_Aal5VccVci_Object = MibTableColumn
aal5VccVci = _Aal5VccVci_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 12, 1, 2),
    _Aal5VccVci_Type()
)
aal5VccVci.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    aal5VccVci.setStatus("current")
if mibBuilder.loadTexts:
    aal5VccVci.setDescription("The VCI value of the AAL5 VCC at the interface identified by the ifIndex.")
_Aal5VccCrcErrors_Type = Counter32
_Aal5VccCrcErrors_Object = MibTableColumn
aal5VccCrcErrors = _Aal5VccCrcErrors_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 12, 1, 3),
    _Aal5VccCrcErrors_Type()
)
aal5VccCrcErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    aal5VccCrcErrors.setStatus("current")
if mibBuilder.loadTexts:
    aal5VccCrcErrors.setDescription("The number of AAL5 CPCS PDUs received with CRC-32 errors on this AAL5 VCC at the interface associated with an AAL5 entity.")
_Aal5VccSarTimeOuts_Type = Counter32
_Aal5VccSarTimeOuts_Object = MibTableColumn
aal5VccSarTimeOuts = _Aal5VccSarTimeOuts_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 12, 1, 4),
    _Aal5VccSarTimeOuts_Type()
)
aal5VccSarTimeOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    aal5VccSarTimeOuts.setStatus("current")
if mibBuilder.loadTexts:
    aal5VccSarTimeOuts.setDescription("The number of partially re-assembled AAL5 CPCS PDUs which were discarded on this AAL5 VCC at the interface associated with an AAL5 entity because they were not fully re-assembled within the required time period. If the re-assembly timer is not supported, then this object contains a zero value.")
_Aal5VccOverSizedSDUs_Type = Counter32
_Aal5VccOverSizedSDUs_Object = MibTableColumn
aal5VccOverSizedSDUs = _Aal5VccOverSizedSDUs_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 12, 1, 5),
    _Aal5VccOverSizedSDUs_Type()
)
aal5VccOverSizedSDUs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    aal5VccOverSizedSDUs.setStatus("current")
if mibBuilder.loadTexts:
    aal5VccOverSizedSDUs.setDescription("The number of AAL5 CPCS PDUs discarded on this AAL5 VCC at the interface associated with an AAL5 entity because the AAL5 SDUs were too large.")


class _AtmTrafficDescrParamIndexNext_Type(Integer32):
    """Custom type atmTrafficDescrParamIndexNext based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AtmTrafficDescrParamIndexNext_Type.__name__ = "Integer32"
_AtmTrafficDescrParamIndexNext_Object = MibScalar
atmTrafficDescrParamIndexNext = _AtmTrafficDescrParamIndexNext_Object(
    (1, 3, 6, 1, 2, 1, 37, 1, 13),
    _AtmTrafficDescrParamIndexNext_Type()
)
atmTrafficDescrParamIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmTrafficDescrParamIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    atmTrafficDescrParamIndexNext.setDescription("This object contains an appropriate value to be used for atmTrafficDescrParamIndex when creating entries in the atmTrafficDescrParamTable. The value 0 indicates that no unassigned entries are available. To obtain the atmTrafficDescrParamIndex value for a new entry, the manager issues a management protocol retrieval operation to obtain the current value of this object. After each retrieval, the agent should modify the value to the next unassigned index. After a manager retrieves a value the agent will determine through its local policy when this index value will be made available for reuse.")
_AtmMIBConformance_ObjectIdentity = ObjectIdentity
atmMIBConformance = _AtmMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 2)
)
_AtmMIBGroups_ObjectIdentity = ObjectIdentity
atmMIBGroups = _AtmMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 2, 1)
)
_AtmMIBCompliances_ObjectIdentity = ObjectIdentity
atmMIBCompliances = _AtmMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 2, 2)
)

# Managed Objects groups

atmInterfaceConfGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 37, 2, 1, 1)
)
atmInterfaceConfGroup.setObjects(
      *(("ATM-MIB", "atmInterfaceMaxVpcs"),
        ("ATM-MIB", "atmInterfaceMaxVccs"),
        ("ATM-MIB", "atmInterfaceConfVpcs"),
        ("ATM-MIB", "atmInterfaceConfVccs"),
        ("ATM-MIB", "atmInterfaceMaxActiveVpiBits"),
        ("ATM-MIB", "atmInterfaceMaxActiveVciBits"),
        ("ATM-MIB", "atmInterfaceIlmiVpi"),
        ("ATM-MIB", "atmInterfaceIlmiVci"),
        ("ATM-MIB", "atmInterfaceAddressType"),
        ("ATM-MIB", "atmInterfaceAdminAddress"),
        ("ATM-MIB", "atmInterfaceMyNeighborIpAddress"),
        ("ATM-MIB", "atmInterfaceMyNeighborIfName"))
)
if mibBuilder.loadTexts:
    atmInterfaceConfGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    atmInterfaceConfGroup.setDescription("A collection of objects providing configuration information about an ATM interface.")

atmTrafficDescrGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 37, 2, 1, 2)
)
atmTrafficDescrGroup.setObjects(
      *(("ATM-MIB", "atmTrafficDescrType"),
        ("ATM-MIB", "atmTrafficDescrParam1"),
        ("ATM-MIB", "atmTrafficDescrParam2"),
        ("ATM-MIB", "atmTrafficDescrParam3"),
        ("ATM-MIB", "atmTrafficDescrParam4"),
        ("ATM-MIB", "atmTrafficDescrParam5"),
        ("ATM-MIB", "atmTrafficQoSClass"),
        ("ATM-MIB", "atmTrafficDescrRowStatus"))
)
if mibBuilder.loadTexts:
    atmTrafficDescrGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    atmTrafficDescrGroup.setDescription("A collection of objects providing information about ATM traffic descriptor type and the associated parameters.")

atmInterfaceDs3PlcpGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 37, 2, 1, 3)
)
atmInterfaceDs3PlcpGroup.setObjects(
      *(("ATM-MIB", "atmInterfaceDs3PlcpSEFSs"),
        ("ATM-MIB", "atmInterfaceDs3PlcpAlarmState"),
        ("ATM-MIB", "atmInterfaceDs3PlcpUASs"))
)
if mibBuilder.loadTexts:
    atmInterfaceDs3PlcpGroup.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceDs3PlcpGroup.setDescription("A collection of objects providing information about DS3 PLCP layer at an ATM interface.")

atmInterfaceTCGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 37, 2, 1, 4)
)
atmInterfaceTCGroup.setObjects(
      *(("ATM-MIB", "atmInterfaceOCDEvents"),
        ("ATM-MIB", "atmInterfaceTCAlarmState"))
)
if mibBuilder.loadTexts:
    atmInterfaceTCGroup.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceTCGroup.setDescription("A collection of objects providing information about TC sublayer at an ATM interface.")

atmVpcTerminationGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 37, 2, 1, 5)
)
atmVpcTerminationGroup.setObjects(
      *(("ATM-MIB", "atmVplOperStatus"),
        ("ATM-MIB", "atmVplAdminStatus"),
        ("ATM-MIB", "atmVplLastChange"),
        ("ATM-MIB", "atmVplReceiveTrafficDescrIndex"),
        ("ATM-MIB", "atmVplTransmitTrafficDescrIndex"),
        ("ATM-MIB", "atmVplRowStatus"))
)
if mibBuilder.loadTexts:
    atmVpcTerminationGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    atmVpcTerminationGroup.setDescription("A collection of objects providing information about a VPL at an ATM interface which terminates a VPC (i.e., one which is NOT cross-connected to other VPLs).")

atmVccTerminationGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 37, 2, 1, 6)
)
atmVccTerminationGroup.setObjects(
      *(("ATM-MIB", "atmVclOperStatus"),
        ("ATM-MIB", "atmVclAdminStatus"),
        ("ATM-MIB", "atmVclLastChange"),
        ("ATM-MIB", "atmVclReceiveTrafficDescrIndex"),
        ("ATM-MIB", "atmVclTransmitTrafficDescrIndex"),
        ("ATM-MIB", "atmVccAalType"),
        ("ATM-MIB", "atmVclRowStatus"))
)
if mibBuilder.loadTexts:
    atmVccTerminationGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    atmVccTerminationGroup.setDescription("A collection of objects providing information about a VCL at an ATM interface which terminates a VCC (i.e., one which is NOT cross-connected to other VCLs).")

atmVpCrossConnectGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 37, 2, 1, 7)
)
atmVpCrossConnectGroup.setObjects(
      *(("ATM-MIB", "atmVplReceiveTrafficDescrIndex"),
        ("ATM-MIB", "atmVplTransmitTrafficDescrIndex"),
        ("ATM-MIB", "atmVplOperStatus"),
        ("ATM-MIB", "atmVplRowStatus"),
        ("ATM-MIB", "atmVpCrossConnectAdminStatus"),
        ("ATM-MIB", "atmVpCrossConnectL2HOperStatus"),
        ("ATM-MIB", "atmVpCrossConnectH2LOperStatus"),
        ("ATM-MIB", "atmVpCrossConnectL2HLastChange"),
        ("ATM-MIB", "atmVpCrossConnectH2LLastChange"),
        ("ATM-MIB", "atmVpCrossConnectRowStatus"),
        ("ATM-MIB", "atmVplCrossConnectIdentifier"),
        ("ATM-MIB", "atmVpCrossConnectIndexNext"))
)
if mibBuilder.loadTexts:
    atmVpCrossConnectGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    atmVpCrossConnectGroup.setDescription("A collection of objects providing information about a VP cross-connect and the associated VPLs that are cross-connected together.")

atmVcCrossConnectGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 37, 2, 1, 8)
)
atmVcCrossConnectGroup.setObjects(
      *(("ATM-MIB", "atmVclReceiveTrafficDescrIndex"),
        ("ATM-MIB", "atmVclTransmitTrafficDescrIndex"),
        ("ATM-MIB", "atmVclOperStatus"),
        ("ATM-MIB", "atmVclRowStatus"),
        ("ATM-MIB", "atmVcCrossConnectAdminStatus"),
        ("ATM-MIB", "atmVcCrossConnectL2HOperStatus"),
        ("ATM-MIB", "atmVcCrossConnectH2LOperStatus"),
        ("ATM-MIB", "atmVcCrossConnectL2HLastChange"),
        ("ATM-MIB", "atmVcCrossConnectH2LLastChange"),
        ("ATM-MIB", "atmVcCrossConnectRowStatus"),
        ("ATM-MIB", "atmVclCrossConnectIdentifier"),
        ("ATM-MIB", "atmVcCrossConnectIndexNext"))
)
if mibBuilder.loadTexts:
    atmVcCrossConnectGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    atmVcCrossConnectGroup.setDescription("A collection of objects providing information about a VC cross-connect and the associated VCLs that are cross-connected together.")

aal5VccGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 37, 2, 1, 9)
)
aal5VccGroup.setObjects(
      *(("ATM-MIB", "atmVccAal5CpcsTransmitSduSize"),
        ("ATM-MIB", "atmVccAal5CpcsReceiveSduSize"),
        ("ATM-MIB", "atmVccAal5EncapsType"),
        ("ATM-MIB", "aal5VccCrcErrors"),
        ("ATM-MIB", "aal5VccSarTimeOuts"),
        ("ATM-MIB", "aal5VccOverSizedSDUs"))
)
if mibBuilder.loadTexts:
    aal5VccGroup.setStatus("current")
if mibBuilder.loadTexts:
    aal5VccGroup.setDescription("A collection of objects providing AAL5 configuration and performance statistics of a VCC.")

atmInterfaceConfGroup2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 37, 2, 1, 10)
)
atmInterfaceConfGroup2.setObjects(
      *(("ATM-MIB", "atmInterfaceMaxVpcs"),
        ("ATM-MIB", "atmInterfaceMaxVccs"),
        ("ATM-MIB", "atmInterfaceConfVpcs"),
        ("ATM-MIB", "atmInterfaceConfVccs"),
        ("ATM-MIB", "atmInterfaceMaxActiveVpiBits"),
        ("ATM-MIB", "atmInterfaceMaxActiveVciBits"),
        ("ATM-MIB", "atmInterfaceIlmiVpi"),
        ("ATM-MIB", "atmInterfaceIlmiVci"),
        ("ATM-MIB", "atmInterfaceMyNeighborIpAddress"),
        ("ATM-MIB", "atmInterfaceMyNeighborIfName"),
        ("ATM-MIB", "atmInterfaceCurrentMaxVpiBits"),
        ("ATM-MIB", "atmInterfaceCurrentMaxVciBits"),
        ("ATM-MIB", "atmInterfaceSubscrAddress"))
)
if mibBuilder.loadTexts:
    atmInterfaceConfGroup2.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceConfGroup2.setDescription("A collection of objects providing configuration information about an ATM interface.")

atmTrafficDescrGroup2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 37, 2, 1, 11)
)
atmTrafficDescrGroup2.setObjects(
      *(("ATM-MIB", "atmTrafficDescrType"),
        ("ATM-MIB", "atmTrafficDescrParam1"),
        ("ATM-MIB", "atmTrafficDescrParam2"),
        ("ATM-MIB", "atmTrafficDescrParam3"),
        ("ATM-MIB", "atmTrafficDescrParam4"),
        ("ATM-MIB", "atmTrafficDescrParam5"),
        ("ATM-MIB", "atmTrafficDescrRowStatus"),
        ("ATM-MIB", "atmServiceCategory"),
        ("ATM-MIB", "atmTrafficFrameDiscard"),
        ("ATM-MIB", "atmTrafficDescrParamIndexNext"))
)
if mibBuilder.loadTexts:
    atmTrafficDescrGroup2.setStatus("current")
if mibBuilder.loadTexts:
    atmTrafficDescrGroup2.setDescription("A collection of objects providing information about ATM traffic descriptor type and the associated parameters.")

atmVpcTerminationGroup2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 37, 2, 1, 12)
)
atmVpcTerminationGroup2.setObjects(
      *(("ATM-MIB", "atmVplOperStatus"),
        ("ATM-MIB", "atmVplAdminStatus"),
        ("ATM-MIB", "atmVplLastChange"),
        ("ATM-MIB", "atmVplReceiveTrafficDescrIndex"),
        ("ATM-MIB", "atmVplTransmitTrafficDescrIndex"),
        ("ATM-MIB", "atmVplRowStatus"),
        ("ATM-MIB", "atmVplCastType"),
        ("ATM-MIB", "atmVplConnKind"))
)
if mibBuilder.loadTexts:
    atmVpcTerminationGroup2.setStatus("current")
if mibBuilder.loadTexts:
    atmVpcTerminationGroup2.setDescription("A collection of objects providing information about a VPL at an ATM interface which terminates a VPC (i.e., one which is NOT cross-connected to other VPLs).")

atmVccTerminationGroup2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 37, 2, 1, 13)
)
atmVccTerminationGroup2.setObjects(
      *(("ATM-MIB", "atmVclOperStatus"),
        ("ATM-MIB", "atmVclAdminStatus"),
        ("ATM-MIB", "atmVclLastChange"),
        ("ATM-MIB", "atmVclReceiveTrafficDescrIndex"),
        ("ATM-MIB", "atmVclTransmitTrafficDescrIndex"),
        ("ATM-MIB", "atmVccAalType"),
        ("ATM-MIB", "atmVclRowStatus"),
        ("ATM-MIB", "atmVclCastType"),
        ("ATM-MIB", "atmVclConnKind"))
)
if mibBuilder.loadTexts:
    atmVccTerminationGroup2.setStatus("current")
if mibBuilder.loadTexts:
    atmVccTerminationGroup2.setDescription("A collection of objects providing information about a VCL at an ATM interface which terminates a VCC (i.e., one which is NOT cross-connected to other VCLs).")

atmVplCrossConnectGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 37, 2, 1, 14)
)
atmVplCrossConnectGroup.setObjects(
      *(("ATM-MIB", "atmVplReceiveTrafficDescrIndex"),
        ("ATM-MIB", "atmVplTransmitTrafficDescrIndex"),
        ("ATM-MIB", "atmVplOperStatus"),
        ("ATM-MIB", "atmVplLastChange"),
        ("ATM-MIB", "atmVplRowStatus"),
        ("ATM-MIB", "atmVplCastType"),
        ("ATM-MIB", "atmVplConnKind"))
)
if mibBuilder.loadTexts:
    atmVplCrossConnectGroup.setStatus("current")
if mibBuilder.loadTexts:
    atmVplCrossConnectGroup.setDescription("A collection of objects providing information about the VPLs that are cross-connected together.")

atmVpPvcCrossConnectGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 37, 2, 1, 15)
)
atmVpPvcCrossConnectGroup.setObjects(
      *(("ATM-MIB", "atmVpCrossConnectAdminStatus"),
        ("ATM-MIB", "atmVpCrossConnectL2HOperStatus"),
        ("ATM-MIB", "atmVpCrossConnectH2LOperStatus"),
        ("ATM-MIB", "atmVpCrossConnectL2HLastChange"),
        ("ATM-MIB", "atmVpCrossConnectH2LLastChange"),
        ("ATM-MIB", "atmVpCrossConnectRowStatus"),
        ("ATM-MIB", "atmVplCrossConnectIdentifier"),
        ("ATM-MIB", "atmVpCrossConnectIndexNext"))
)
if mibBuilder.loadTexts:
    atmVpPvcCrossConnectGroup.setStatus("current")
if mibBuilder.loadTexts:
    atmVpPvcCrossConnectGroup.setDescription("A collection of objects providing information about a VP cross-connect for PVCs. These objects are not used for Soft PVCs or SVCs.")

atmVclCrossConnectGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 37, 2, 1, 16)
)
atmVclCrossConnectGroup.setObjects(
      *(("ATM-MIB", "atmVclReceiveTrafficDescrIndex"),
        ("ATM-MIB", "atmVclTransmitTrafficDescrIndex"),
        ("ATM-MIB", "atmVclOperStatus"),
        ("ATM-MIB", "atmVclLastChange"),
        ("ATM-MIB", "atmVclRowStatus"),
        ("ATM-MIB", "atmVclCastType"),
        ("ATM-MIB", "atmVclConnKind"))
)
if mibBuilder.loadTexts:
    atmVclCrossConnectGroup.setStatus("current")
if mibBuilder.loadTexts:
    atmVclCrossConnectGroup.setDescription("A collection of objects providing information about the VCLs that are cross-connected together.")

atmVcPvcCrossConnectGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 37, 2, 1, 17)
)
atmVcPvcCrossConnectGroup.setObjects(
      *(("ATM-MIB", "atmVcCrossConnectAdminStatus"),
        ("ATM-MIB", "atmVcCrossConnectL2HOperStatus"),
        ("ATM-MIB", "atmVcCrossConnectH2LOperStatus"),
        ("ATM-MIB", "atmVcCrossConnectL2HLastChange"),
        ("ATM-MIB", "atmVcCrossConnectH2LLastChange"),
        ("ATM-MIB", "atmVcCrossConnectRowStatus"),
        ("ATM-MIB", "atmVclCrossConnectIdentifier"),
        ("ATM-MIB", "atmVcCrossConnectIndexNext"))
)
if mibBuilder.loadTexts:
    atmVcPvcCrossConnectGroup.setStatus("current")
if mibBuilder.loadTexts:
    atmVcPvcCrossConnectGroup.setDescription("A collection of objects providing information about a VC cross-connect for PVCs. These objects are not used for Soft PVCs or SVCs.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

atmMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 37, 2, 2, 1)
)
atmMIBCompliance.setObjects(
      *(("ATM-MIB", "atmInterfaceConfGroup"),
        ("ATM-MIB", "atmTrafficDescrGroup"))
)
if mibBuilder.loadTexts:
    atmMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    atmMIBCompliance.setDescription("The compliance statement for SNMP entities including networks which have ATM and AAL5 interfaces.")

atmMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 37, 2, 2, 2)
)
atmMIBCompliance2.setObjects(
      *(("ATM-MIB", "atmInterfaceConfGroup2"),
        ("ATM-MIB", "atmTrafficDescrGroup2"))
)
if mibBuilder.loadTexts:
    atmMIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    atmMIBCompliance2.setDescription("The compliance statement for SNMP entities including networks which have ATM and AAL5 interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ATM-MIB",
    **{"atmMIB": atmMIB,
       "atmMIBObjects": atmMIBObjects,
       "atmInterfaceConfTable": atmInterfaceConfTable,
       "atmInterfaceConfEntry": atmInterfaceConfEntry,
       "atmInterfaceMaxVpcs": atmInterfaceMaxVpcs,
       "atmInterfaceMaxVccs": atmInterfaceMaxVccs,
       "atmInterfaceConfVpcs": atmInterfaceConfVpcs,
       "atmInterfaceConfVccs": atmInterfaceConfVccs,
       "atmInterfaceMaxActiveVpiBits": atmInterfaceMaxActiveVpiBits,
       "atmInterfaceMaxActiveVciBits": atmInterfaceMaxActiveVciBits,
       "atmInterfaceIlmiVpi": atmInterfaceIlmiVpi,
       "atmInterfaceIlmiVci": atmInterfaceIlmiVci,
       "atmInterfaceAddressType": atmInterfaceAddressType,
       "atmInterfaceAdminAddress": atmInterfaceAdminAddress,
       "atmInterfaceMyNeighborIpAddress": atmInterfaceMyNeighborIpAddress,
       "atmInterfaceMyNeighborIfName": atmInterfaceMyNeighborIfName,
       "atmInterfaceCurrentMaxVpiBits": atmInterfaceCurrentMaxVpiBits,
       "atmInterfaceCurrentMaxVciBits": atmInterfaceCurrentMaxVciBits,
       "atmInterfaceSubscrAddress": atmInterfaceSubscrAddress,
       "atmInterfaceDs3PlcpTable": atmInterfaceDs3PlcpTable,
       "atmInterfaceDs3PlcpEntry": atmInterfaceDs3PlcpEntry,
       "atmInterfaceDs3PlcpSEFSs": atmInterfaceDs3PlcpSEFSs,
       "atmInterfaceDs3PlcpAlarmState": atmInterfaceDs3PlcpAlarmState,
       "atmInterfaceDs3PlcpUASs": atmInterfaceDs3PlcpUASs,
       "atmInterfaceTCTable": atmInterfaceTCTable,
       "atmInterfaceTCEntry": atmInterfaceTCEntry,
       "atmInterfaceOCDEvents": atmInterfaceOCDEvents,
       "atmInterfaceTCAlarmState": atmInterfaceTCAlarmState,
       "atmTrafficDescrParamTable": atmTrafficDescrParamTable,
       "atmTrafficDescrParamEntry": atmTrafficDescrParamEntry,
       "atmTrafficDescrParamIndex": atmTrafficDescrParamIndex,
       "atmTrafficDescrType": atmTrafficDescrType,
       "atmTrafficDescrParam1": atmTrafficDescrParam1,
       "atmTrafficDescrParam2": atmTrafficDescrParam2,
       "atmTrafficDescrParam3": atmTrafficDescrParam3,
       "atmTrafficDescrParam4": atmTrafficDescrParam4,
       "atmTrafficDescrParam5": atmTrafficDescrParam5,
       "atmTrafficQoSClass": atmTrafficQoSClass,
       "atmTrafficDescrRowStatus": atmTrafficDescrRowStatus,
       "atmServiceCategory": atmServiceCategory,
       "atmTrafficFrameDiscard": atmTrafficFrameDiscard,
       "atmVplTable": atmVplTable,
       "atmVplEntry": atmVplEntry,
       "atmVplVpi": atmVplVpi,
       "atmVplAdminStatus": atmVplAdminStatus,
       "atmVplOperStatus": atmVplOperStatus,
       "atmVplLastChange": atmVplLastChange,
       "atmVplReceiveTrafficDescrIndex": atmVplReceiveTrafficDescrIndex,
       "atmVplTransmitTrafficDescrIndex": atmVplTransmitTrafficDescrIndex,
       "atmVplCrossConnectIdentifier": atmVplCrossConnectIdentifier,
       "atmVplRowStatus": atmVplRowStatus,
       "atmVplCastType": atmVplCastType,
       "atmVplConnKind": atmVplConnKind,
       "atmVclTable": atmVclTable,
       "atmVclEntry": atmVclEntry,
       "atmVclVpi": atmVclVpi,
       "atmVclVci": atmVclVci,
       "atmVclAdminStatus": atmVclAdminStatus,
       "atmVclOperStatus": atmVclOperStatus,
       "atmVclLastChange": atmVclLastChange,
       "atmVclReceiveTrafficDescrIndex": atmVclReceiveTrafficDescrIndex,
       "atmVclTransmitTrafficDescrIndex": atmVclTransmitTrafficDescrIndex,
       "atmVccAalType": atmVccAalType,
       "atmVccAal5CpcsTransmitSduSize": atmVccAal5CpcsTransmitSduSize,
       "atmVccAal5CpcsReceiveSduSize": atmVccAal5CpcsReceiveSduSize,
       "atmVccAal5EncapsType": atmVccAal5EncapsType,
       "atmVclCrossConnectIdentifier": atmVclCrossConnectIdentifier,
       "atmVclRowStatus": atmVclRowStatus,
       "atmVclCastType": atmVclCastType,
       "atmVclConnKind": atmVclConnKind,
       "atmVpCrossConnectIndexNext": atmVpCrossConnectIndexNext,
       "atmVpCrossConnectTable": atmVpCrossConnectTable,
       "atmVpCrossConnectEntry": atmVpCrossConnectEntry,
       "atmVpCrossConnectIndex": atmVpCrossConnectIndex,
       "atmVpCrossConnectLowIfIndex": atmVpCrossConnectLowIfIndex,
       "atmVpCrossConnectLowVpi": atmVpCrossConnectLowVpi,
       "atmVpCrossConnectHighIfIndex": atmVpCrossConnectHighIfIndex,
       "atmVpCrossConnectHighVpi": atmVpCrossConnectHighVpi,
       "atmVpCrossConnectAdminStatus": atmVpCrossConnectAdminStatus,
       "atmVpCrossConnectL2HOperStatus": atmVpCrossConnectL2HOperStatus,
       "atmVpCrossConnectH2LOperStatus": atmVpCrossConnectH2LOperStatus,
       "atmVpCrossConnectL2HLastChange": atmVpCrossConnectL2HLastChange,
       "atmVpCrossConnectH2LLastChange": atmVpCrossConnectH2LLastChange,
       "atmVpCrossConnectRowStatus": atmVpCrossConnectRowStatus,
       "atmVcCrossConnectIndexNext": atmVcCrossConnectIndexNext,
       "atmVcCrossConnectTable": atmVcCrossConnectTable,
       "atmVcCrossConnectEntry": atmVcCrossConnectEntry,
       "atmVcCrossConnectIndex": atmVcCrossConnectIndex,
       "atmVcCrossConnectLowIfIndex": atmVcCrossConnectLowIfIndex,
       "atmVcCrossConnectLowVpi": atmVcCrossConnectLowVpi,
       "atmVcCrossConnectLowVci": atmVcCrossConnectLowVci,
       "atmVcCrossConnectHighIfIndex": atmVcCrossConnectHighIfIndex,
       "atmVcCrossConnectHighVpi": atmVcCrossConnectHighVpi,
       "atmVcCrossConnectHighVci": atmVcCrossConnectHighVci,
       "atmVcCrossConnectAdminStatus": atmVcCrossConnectAdminStatus,
       "atmVcCrossConnectL2HOperStatus": atmVcCrossConnectL2HOperStatus,
       "atmVcCrossConnectH2LOperStatus": atmVcCrossConnectH2LOperStatus,
       "atmVcCrossConnectL2HLastChange": atmVcCrossConnectL2HLastChange,
       "atmVcCrossConnectH2LLastChange": atmVcCrossConnectH2LLastChange,
       "atmVcCrossConnectRowStatus": atmVcCrossConnectRowStatus,
       "aal5VccTable": aal5VccTable,
       "aal5VccEntry": aal5VccEntry,
       "aal5VccVpi": aal5VccVpi,
       "aal5VccVci": aal5VccVci,
       "aal5VccCrcErrors": aal5VccCrcErrors,
       "aal5VccSarTimeOuts": aal5VccSarTimeOuts,
       "aal5VccOverSizedSDUs": aal5VccOverSizedSDUs,
       "atmTrafficDescrParamIndexNext": atmTrafficDescrParamIndexNext,
       "atmMIBConformance": atmMIBConformance,
       "atmMIBGroups": atmMIBGroups,
       "atmInterfaceConfGroup": atmInterfaceConfGroup,
       "atmTrafficDescrGroup": atmTrafficDescrGroup,
       "atmInterfaceDs3PlcpGroup": atmInterfaceDs3PlcpGroup,
       "atmInterfaceTCGroup": atmInterfaceTCGroup,
       "atmVpcTerminationGroup": atmVpcTerminationGroup,
       "atmVccTerminationGroup": atmVccTerminationGroup,
       "atmVpCrossConnectGroup": atmVpCrossConnectGroup,
       "atmVcCrossConnectGroup": atmVcCrossConnectGroup,
       "aal5VccGroup": aal5VccGroup,
       "atmInterfaceConfGroup2": atmInterfaceConfGroup2,
       "atmTrafficDescrGroup2": atmTrafficDescrGroup2,
       "atmVpcTerminationGroup2": atmVpcTerminationGroup2,
       "atmVccTerminationGroup2": atmVccTerminationGroup2,
       "atmVplCrossConnectGroup": atmVplCrossConnectGroup,
       "atmVpPvcCrossConnectGroup": atmVpPvcCrossConnectGroup,
       "atmVclCrossConnectGroup": atmVclCrossConnectGroup,
       "atmVcPvcCrossConnectGroup": atmVcPvcCrossConnectGroup,
       "atmMIBCompliances": atmMIBCompliances,
       "atmMIBCompliance": atmMIBCompliance,
       "atmMIBCompliance2": atmMIBCompliance2}
)
